from __future__ import annotations

import base64
import importlib.util
from pathlib import Path
import tempfile
import unittest
import urllib.error
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "sync_upstream_app_modules",
    ROOT / "scripts" / "sync_upstream_app_modules.py",
)
assert SPEC and SPEC.loader
sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)


class AppSourceConversionTests(unittest.TestCase):
    def test_loon_redirect_is_reordered_for_shadowrocket(self) -> None:
        section, line = sync.convert_loon_rewrite_line(r"^http://example\.com/(.*) 307 https://cdn.example.com/$1")
        self.assertEqual("URL Rewrite", section)
        self.assertEqual(r"^http://example\.com/(.*) https://cdn.example.com/$1 307", line)

    def test_header_replace_regex_uses_supported_shadowrocket_action(self) -> None:
        section, line = sync.convert_loon_rewrite_line(
            r"^https://api\.example\.com header-replace-regex methodname .*Banner null"
        )
        self.assertEqual("Header Rewrite", section)
        self.assertEqual(
            r"http-request ^https://api\.example\.com header-replace methodname .*Banner null",
            line,
        )

    def test_map_local_json_is_escaped_and_status_is_unique(self) -> None:
        line = sync.normalize_map_local_line(
            r'^https://api\.example\.com/ad data-type=json data="{"code":0}" status-code=200 status-code=200 header="content-type: application/json"'
        )
        self.assertIn(r'data="{\"code\":0}"', line)
        self.assertEqual(1, line.count("status-code="))

    def test_mixed_rule_section_routes_rewrite_and_bare_domain(self) -> None:
        sections = sync.convert_rule_section(
            [
                "ad.example.com",
                r"^http://1\.2\.3\.4/(.*) 307 https://cdn.testcdn.net/$1",
            ],
            "example",
        )
        self.assertEqual(["DOMAIN,ad.example.com,REJECT"], sections["Rule"])
        self.assertEqual(
            [r"^http://1\.2\.3\.4/(.*) https://cdn.testcdn.net/$1 307"],
            sections["URL Rewrite"],
        )

    def test_remote_map_local_data_is_embedded_as_base64(self) -> None:
        source = "\n".join(
            [
                "#!name=Example",
                "[Map Local]",
                'https://example.com/a.js data-type=text data-path="https://cdn.example.com/a.js" status-code=200',
            ]
        )
        with patch.object(sync, "fetch_text", return_value="const ok = true;"):
            converted = sync.inline_remote_map_local_data(source)
        expected = base64.b64encode(b"const ok = true;").decode("ascii")
        self.assertIn(f'data-type=base64 data="{expected}"', converted)
        self.assertNotIn("data-path=", converted)

    def test_duplicate_script_names_receive_stable_suffixes(self) -> None:
        lines = [
            "cleanup = type=http-response,pattern=one,script-path=https://example.com/a.js",
            "cleanup = type=http-response,pattern=two,script-path=https://example.com/a.js",
        ]
        converted = sync.dedupe_script_names(lines)
        self.assertTrue(converted[0].startswith("cleanup ="))
        self.assertTrue(converted[1].startswith("cleanup-2 ="))

    def test_fetch_failure_keeps_existing_source_without_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "Rewrite" / "Sources" / "Apps" / "example.conf"
            target.parent.mkdir(parents=True)
            target.write_text("#!name=Existing\n[Rule]\nDOMAIN,ad.example.com,REJECT\n", encoding="utf-8")
            record = {
                "id": "example",
                "name": "Example",
                "source_url": "https://example.com/example.sgmodule",
                "target": "Rewrite/Sources/Apps/example.conf",
                "enabled": True,
                "direct_commit": True,
                "risk": "medium",
                "backup": False,
                "upstream_project": "Example",
                "last_sync_mode": "configured",
            }
            with patch.object(sync, "ROOT", root), patch.object(sync, "fetch_text", side_effect=urllib.error.URLError("boom")):
                updated, skipped, blocked, errors = sync.sync_records([record], config_only=False)
        self.assertEqual([], updated)
        self.assertEqual([], blocked)
        self.assertEqual([], errors)
        self.assertEqual("fetch-failed", record["last_sync_mode"])
        self.assertTrue(record["enabled"])
        self.assertTrue(record["direct_commit"])
        self.assertIn("kept existing source", skipped[0]["reason"])

    def test_fetch_failure_before_first_import_is_non_blocking(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            record = {
                "id": "new-app",
                "name": "New App",
                "source_url": "https://example.com/new-app.sgmodule",
                "target": "Rewrite/Sources/Apps/new-app.conf",
                "enabled": True,
                "direct_commit": True,
                "risk": "medium",
                "backup": False,
                "upstream_project": "Example",
                "last_sync_mode": "configured",
            }
            with patch.object(sync, "ROOT", root), patch.object(sync, "fetch_text", side_effect=urllib.error.URLError("boom")):
                updated, skipped, blocked, errors = sync.sync_records([record], config_only=False)
        self.assertEqual([], updated)
        self.assertEqual([], blocked)
        self.assertEqual([], errors)
        self.assertEqual("fetch-failed", record["last_sync_mode"])
        self.assertFalse(record["enabled"])
        self.assertFalse(record["direct_commit"])
        self.assertIn("will retry before first import", skipped[0]["reason"])

    def test_kfc_postprocess_repairs_bad_cn_escape(self) -> None:
        source = r"^https?://res\.kfc\.com.\cn/advertisement/ - reject"
        converted = sync.postprocess_converted_source({"id": "kfc"}, source)
        self.assertEqual(r"^https?://res\.kfc\.com\.cn/advertisement/ - reject", converted.strip())


    def test_kelee_dsl_reject_and_json_delete(self) -> None:
        section, line = sync.convert_rewrite_line(
            r"request if ${url} ~= /^https:\/\/energy\.xiaojukeji\.com\/energy\/hummer\/api\/resource\/display($|\?)/i then reject_dict(200)",
            "xiaojukeji-charge",
            1,
        )
        self.assertEqual("URL Rewrite", section)
        self.assertEqual(
            r"^https://energy\.xiaojukeji\.com/energy/hummer/api/resource/display($|\?) - reject-dict",
            line,
        )
        section, line = sync.convert_rewrite_line(
            r'response if ${url} ~= /^https:\/\/ad\.12306\.cn\/ad\/ser\/getAdList$/i then response.json.delete(["materialsList", "advertParam"])',
            "12306",
            1,
        )
        self.assertEqual("Body Rewrite", section)
        self.assertEqual(
            r"http-response-jq ^https://ad\.12306\.cn/ad/ser/getAdList$ 'del(.materialsList,.advertParam)'",
            line,
        )

    def test_kelee_dsl_jq_replace_and_mock_file(self) -> None:
        section, line = sync.convert_rewrite_line(
            r'response if ${url} ~= /^https:\/\/36kr\.com\/global\/sensors\/config\/iOS\.conf\?/i then response.json.replace("configs.disableSDK", true)',
            "36kr",
            1,
        )
        self.assertEqual("Body Rewrite", section)
        self.assertIn("'.configs.disableSDK = true'", line)
        section, line = sync.convert_rewrite_line(
            r'response if ${url} ~= /^https:\/\/am\.didistatic\.com\/static\/am\/cf-terminal\/epower\/epower-thanos-app\/\d+\.\d+\.\d+\/pages\/people\/index\.js$/i then response.body.mock_file("text", "https://kelee.one/Resource/JavaScript/XiaojukejiCharge/XiaojukejiCharge_remove_ads.js", 200)',
            "xiaojukeji-charge",
            5,
        )
        self.assertEqual("Map Local", section)
        self.assertIn(
            'data-path="https://kelee.one/Resource/JavaScript/XiaojukejiCharge/XiaojukejiCharge_remove_ads.js"',
            line,
        )
        self.assertIn("status-code=200", line)

    def test_kelee_dsl_script_conversion(self) -> None:
        line = sync.convert_loon_script_line(
            r'response if ${url} ~= /^https:\/\/news\.app\.autohome\.com\.cn\/news_v\d+(?:\.\d+){2}\/news\/homenavigation/i then script("https://hub.kelee.one/js/AutoHome/AutoHome_remove_ads.js") with tag="精简我的页面", requires_body=true',
            "auto-home",
            1,
        )
        self.assertEqual(
            r"auto-home.response.1 = type=http-response,pattern=^https://news\.app\.autohome\.com\.cn/news_v\d+(?:\.\d+){2}/news/homenavigation,requires-body=1,script-path=https://hub.kelee.one/js/AutoHome/AutoHome_remove_ads.js",
            line,
        )
        line = sync.convert_loon_script_line(
            r'request if ${url} ~= /^https:\/\/mobile\.12306\.cn\/otsmobile\/app\/mgs\/mgw\.htm$/i then script("https://kelee.one/Resource/JavaScript/12306/12306_remove_ads.js") with tag="移除12306应用内广告"',
            "12306",
            1,
        )
        self.assertTrue(line.startswith("12306 = type=http-request,pattern="))
        self.assertNotIn("requires-body", line)

    def test_unknown_dsl_never_passes_through_verbatim(self) -> None:
        section, line = sync.convert_rewrite_line(
            r"request if ${url} ~= /^https:\/\/foo\.test\/ad/i then frobnicate(1)",
            "foo",
            1,
        )
        self.assertTrue(line.startswith("# unsupported-loon-dsl:"))
        # Argument-gated scripts must not become always-on scripts.
        line = sync.convert_loon_script_line(
            r'request if ${url} ~= /^https:\/\/moapi\.wps\.cn\/app\/ios\/v1\/app$/i then script("https://hub.kelee.one/js/WPS/WPS_checkin.js") with enable=${CaptureCookie}, tag="捕获Cookie", requires_body=true',
            "wps",
            1,
        )
        self.assertTrue(line.startswith("# unsupported-"))
        # Cron DSL lines are not Shadowrocket script lines.
        line = sync.convert_loon_script_line(
            r'cron ${TaskCron} then script("https://hub.kelee.one/js/TestFlight/AutoJoinTF.js") with tag="自动加入TF", timeout=600',
            "testflight",
            1,
        )
        self.assertTrue(line.startswith("# unsupported-"))

    def test_dedupe_script_names_ignores_dsl_lines(self) -> None:
        dsl = r'response if ${url} ~= /^https:\/\/foo\.test\/ad/i then script("https://hub.kelee.one/js/Foo/Foo.js") with tag="x", requires_body=true'
        self.assertEqual([dsl, dsl], sync.dedupe_script_names([dsl, dsl]))

    def test_remote_jq_file_is_inlined(self) -> None:
        source = (
            "[Body Rewrite]\n"
            "http-response-jq ^https://gql\\.reddit\\.com '__REMOTE_JQ__:https://hub.kelee.one/jq/Reddit/Reddit_remove_ads.jq'\n"
        )
        with patch.object(sync, "fetch_text", return_value="# comment\ndel(.data.ads)\n"):
            converted = sync.inline_remote_jq_file(source)
        self.assertIn("'del(.data.ads)'", converted)
        self.assertNotIn("__REMOTE_JQ__", converted)



class FalsePositiveFixTests(unittest.TestCase):
    """Regression guards for issues #255 (JD) and #256 (Bilibili)."""

    def test_bilibili_comment_preload_defaults_off(self) -> None:
        # The comment-preload script rewrites the gRPC View request and
        # breaks vertical video playback (#256); it must default to #.
        for relative in ("Rewrite/Sources/Meta.conf", "Rewrite/Sources/Apps/bilibili.conf"):
            text = (ROOT / relative).read_text(encoding="utf-8")
            self.assertIn("优化评论区加载:#", text, relative)
            self.assertNotIn("优化评论区加载:bilibili.request", text, relative)
        # Sync must not restore the upstream default on the next run.
        self.assertIn("优化评论区加载:#", sync.BILIBILI_ARGUMENT_LINES[0])

    def test_jd_main_api_not_in_generic_cleaner(self) -> None:
        # Generic key deletion on every JD main-API response caused
        # slowness/white screens (#255); JD keeps its dedicated scripts.
        cleaner = (ROOT / "Scripts/app-cleaner.js").read_text(encoding="utf-8")
        active = (ROOT / "Scripts/app-cleaner-active.conf").read_text(encoding="utf-8")
        self.assertNotIn('"api.m.jd.com"', cleaner)
        self.assertNotIn(r"api\.m\.jd\.com", active)
        jd = (ROOT / "Rewrite/Sources/Apps/jd.conf").read_text(encoding="utf-8")
        self.assertIn("JD_remove_ads.js", jd)

    def test_core_apis_not_in_generic_cleaner(self) -> None:
        # Commerce/food-order/map core APIs stay out of the generic
        # key-deletion batch (JD #255 precedent); coolapk has dedicated
        # scripts on the same endpoints, so generic would double-process.
        cleaner = (ROOT / "Scripts/app-cleaner.js").read_text(encoding="utf-8")
        active = (ROOT / "Scripts/app-cleaner-active.conf").read_text(encoding="utf-8")
        for token in ("api.pinduoduo.com", "acs.m.taobao.com", "ele.me",
                      "web.meituan.com", "p.meituan.net", "ddplus.meituan.net",
                      "m.amap.com", "api.coolapk.com"):
            self.assertNotIn(f'"{token}"', cleaner, token)
            self.assertNotIn(token.replace(".", r"\."), active, token)

    def test_zhihu_enhance_excludes_kelee_endpoints(self) -> None:
        # kelee Zhihu script already processes these; enhance must not
        # body-process the same responses a second time.
        conf = (ROOT / "Scripts/zhihu-enhance.conf").read_text(encoding="utf-8")
        self.assertIn(r"topstory(?!\/recommend|\/hot-lists)", conf)
        self.assertIn(r"moments(?!_v3)", conf)
        self.assertIn(r"feed(?!\/render)", conf)

class ModuleAuditCleanupTests(unittest.TestCase):
    """2026-12-31 module audit: dead scripts and MITM-only fragments."""

    def test_qx_response_body_replace_converts(self) -> None:
        section, line = sync.convert_rewrite_line(
            r'^https?:\/\/beta-api\.crunchyroll\.com\/cms url response-body offset_ms":\d+ response-body offset_ms":99999999999999',
            "crunchyroll", 1)
        self.assertEqual("Body Rewrite", section)
        self.assertIn("http-response", line)
        self.assertIn("offset_ms", line)

    def test_dead_script_url_is_dropped(self) -> None:
        line = sync.convert_loon_script_line(
            "x = type=http-response,pattern=^https://api\\.music\\.163\\.com/,requires-body=1,script-path=https://raw.githubusercontent.com/Keywos/rule/main/script/wy/js/wyres.js",
            "netease-music", 1)
        self.assertTrue(line.startswith("# unsupported-dead-script:"))

    def test_flightradar24_removed_and_crunchyroll_functional(self) -> None:
        self.assertFalse((ROOT / "Rewrite/Sources/Apps/flightradar24.conf").exists())
        manifest = (ROOT / "Rewrite/Remotes/app-modules.json").read_text(encoding="utf-8")
        self.assertNotIn('"flightradar24"', manifest)
        crunchy = (ROOT / "Rewrite/Sources/Apps/crunchyroll.conf").read_text(encoding="utf-8")
        self.assertIn("[Body Rewrite]", crunchy)
        netease = (ROOT / "Rewrite/Sources/Apps/netease-music.conf").read_text(encoding="utf-8")
        self.assertNotIn("wyres.js", netease)

    def test_dong_hua_feng_script_narrowed_to_http_only(self) -> None:
        # bahamut-anime already runs the same script on https endpoints;
        # the fmz200 copy must not run it a second time there.
        source = r"x = type=http-response,pattern=^https?://api\.gamer\.com\.tw/mobile_app/anime/v\d/(token|m3u8).php\?,requires-body=1,script-path=https://example.com/BahamutAnimeAds.js"
        converted = sync.postprocess_converted_source({"id": "dong-hua-feng"}, source)
        self.assertIn(r"pattern=^http://api\.gamer\.com\.tw/mobile_app/anime", converted)
        dong = (ROOT / "Rewrite/Sources/Apps/dong-hua-feng.conf").read_text(encoding="utf-8")
        self.assertIn(r"pattern=^http://api\.gamer\.com\.tw/mobile_app/anime", dong)

    def test_app_cleaner_pattern_is_host_anchored(self) -> None:
        active = (ROOT / "Scripts/app-cleaner-active.conf").read_text(encoding="utf-8")
        self.assertIn(r"pattern=^https?:\/\/[^\/]*(", active)
        self.assertNotIn(r"pattern=^https?:\/\/.*(", active)

    def test_spotify_module_removed(self) -> None:
        manifest = (ROOT / "Rewrite/Remotes/app-modules.json").read_text(encoding="utf-8")
        self.assertNotIn('"id": "spotify"', manifest)
        meta = (ROOT / "Rewrite/Sources/Meta.conf").read_text(encoding="utf-8")
        self.assertNotIn("歌词补全", meta)
        script = (ROOT / "Rewrite/Sources/Script.conf").read_text(encoding="utf-8")
        self.assertNotIn("spotify-", script)
        self.assertIn("Spotify_remove_ads.lpx", sync.KELEE_EXCLUDED_BASES)

    def test_atomic_groups_normalized_and_jd_httpdns_kept(self) -> None:
        converted = sync.postprocess_converted_source(
            {"id": "si-ji-xian-shang-ying-shi"},
            r"^https?://service\.4gtv\.tv/4gtv/Data/(?>GetAD|ADLog) - reject-200")
        self.assertNotIn("(?>", converted)
        self.assertIn("(?:GetAD|ADLog)", converted)
        jd = sync.postprocess_converted_source(
            {"id": "jd"},
            "http-response-jq x 'setpath([\"data\",\"JDHttpToolKit\",\"httpdns\"]; 0)'\n"
            "http-response-jq y 'socketmonitor'")
        self.assertNotIn("JDHttpToolKit", jd)
        self.assertIn("socketmonitor", jd)
        cleaner = (ROOT / "Scripts/app-cleaner.js").read_text(encoding="utf-8")
        for token in ('"mi.com"', '"kuaishou.com"', '"map.baidu.com"', '"cainiao.com"'):
            self.assertNotIn(token, cleaner)


if __name__ == "__main__":
    unittest.main()

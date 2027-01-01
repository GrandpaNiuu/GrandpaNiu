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

    # --- JS -> jq conversions (2027-01-01) ---
    # Each fixture below is the output the audited upstream JS produces
    # for the same input (verified against the fetched scripts); the jq
    # program shipped in the source/converter must reproduce it exactly.

    def _jq_program(self, record_id: str, needle: str) -> str:
        for _markers, lines in sync.JS_TO_JQ_CONVERSIONS[record_id]:
            for line in lines:
                if line.startswith("http-response-jq ") and needle in line:
                    return line.split(" '", 1)[1].rsplit("'", 1)[0]
        raise AssertionError(f"no jq line for {record_id} {needle}")

    def _run_jq(self, program: str, payload: object) -> object:
        import json
        import shutil
        import subprocess

        if shutil.which("jq") is None:
            self.skipTest("jq binary not available")
        result = subprocess.run(
            ["jq", "-c", program],
            input=json.dumps(payload, ensure_ascii=False),
            capture_output=True,
            text=True,
            check=True,
        )
        return json.loads(result.stdout)

    def test_js_to_jq_fixture_equivalence(self) -> None:
        import json

        uuid = "13502ede-f5fd-4d5c-90f5-f2454a30fda0"
        cases = [
            ("wechat-mini-programs", "homePage-Config",
             {"data": {"config": json.dumps([{"id": uuid}, {"id": "keep"}]), "o": 1}},
             {"data": {"config": json.dumps([{"id": "keep"}], separators=(",", ":")), "o": 1}}),
            ("wechat-mini-programs", "pageInfoByChannel",
             {"info": {"moduleJson": json.dumps(
                 [{"moduleName": "首页广告"}, {"moduleName": "寄件"}],
                 ensure_ascii=False)}},
             {"info": {"moduleJson": json.dumps(
                 [{"moduleName": "寄件"}], ensure_ascii=False,
                 separators=(",", ":"))}}),
            ("wechat-mini-programs", "mall/main",
             {"data": {"p3": 1}, "code": 0}, {"code": 0}),
            ("wechat-mini-programs", "getActivity",
             {"data": {"p3": 1, "keep": 2}}, {"data": {"keep": 2}}),
            ("wechat-mini-programs", "banner/list",
             {"data": {"topBanner": [1], "keep": 2}}, {"data": {"keep": 2}}),
            ("wechat-mini-programs", "v1/home",
             {"data": {"homeButtonList": [], "dysmorphismPictureList": [], "k": 1}},
             {"data": {"k": 1}}),
            ("wechat-mini-programs", "queryByCodes",
             {"data": {"INDEX_SLOT_01": {}, "INDEX_SLOT_02": {},
                       "INDEX_TOP_BANNER": {"contents": [
                           {"bubble": 1, "figure": 2, "value": "old", "k": 3}]}}},
             {"data": {"INDEX_TOP_BANNER": {"contents": [
                 {"k": 3, "value": "http://10.0.0.5:3100/isous/ProxyResource"
                                    "/raw/branch/main/Resource/Script"
                                    "/WexinMiniPrograms/chayanyuese/cyys1.jpg"}]}}}),
            ("wechat-mini-programs", "queryByCodes",
             {"data": {"INDEX_SLOT_01": {}}}, {"data": {}}),
            ("wechat-mini-programs", "v1/home/info",
             {"data": {"top_background_url": "u", "bottom_banner_list": [], "k": 1}},
             {"data": {"k": 1}}),
            ("wechat-mini-programs", "homeConfig",
             {"data": {"bannerInfoConfig": {}, "k": 1}}, {"data": {"k": 1}}),
            ("wechat-mini-programs", r"set\.ad",
             {"data": [1], "code": 0}, {"code": 0}),
            ("wechat-mini-programs", "index/info",
             {"data": {"homeNewsAdv": {"jumpValue": 1, "k": 2},
                       "homeDineInAdv": 1, "homePickupAdv": 1,
                       "nearbyShopInfo": 1, "homeEventThemesAdv": 1,
                       "eventThemes": 1, "homeRootAdv": 1, "homeTopAdv": 1,
                       "homeDialogAdv": 1, "homeBannerAdv": 1,
                       "homeCouponAdv": 1, "homeCompanyAdv": 1,
                       "homeDeliveryAdv": 1, "keep": 3}},
             {"data": {"homeNewsAdv": {"k": 2}, "keep": 3}}),
            ("wechat-mini-programs", "passenger",
             {"data": {"ad": 1}, "code": 0}, {"code": 0}),
            ("wechat-mini-programs", "newton-buyer",
             {"data": [1, 2], "code": 0}, {"data": [], "code": 0}),
            ("mobile-clouds", "getPushContent",
             {"data": [{"actsList": [
                 {"putStartTime": "2020-01-01", "putEndTime": "2020-01-02",
                  "adUrl": "u", "k": 1},
                 {"putStartTime": "", "adUrl": ""}]}, None]},
             {"data": [{"actsList": [
                 {"putStartTime": "2090-12-31 00:00:00.0",
                  "putEndTime": "2090-12-31 23:59:59.0", "adUrl": "", "k": 1},
                 {"putStartTime": "", "adUrl": ""}]}, None]}),
            ("mobile-clouds", "adv-filter",
             {"body": [{"adposname": "APP-启动页"}, {"adposname": "其他"}, None]},
             {"body": [{"adposname": "其他"}, None]}),
            ("mobile-clouds", "adv-filter", {"body": []}, {"body": {}}),
            ("mobile-clouds", "adv-filter", {"body": None}, {"body": None}),
            ("mobile-clouds", "adv-filter", {"body": ""}, {"body": ""}),
            ("picc-insurance", "homeInit",
             {"data": {"startupPage": {"x": 1}, "templates": [
                 {"name": "主轮播图"}, {"name": "我的保单"},
                 {"name": "保险推荐位"}], "k": 1}},
             {"data": {"startupPage": {}, "templates": [{"name": "我的保单"}],
                       "k": 1}}),
            ("picc-insurance", "myPageConfigList",
             {"data": {"YFList": [1], "k": 1}}, {"data": {"YFList": [], "k": 1}}),
            ("vgtime", "ad",
             {"data": {"ad": {"x": 1}, "k": 1}}, {"data": {"ad": None, "k": 1}}),
            ("vgtime", "ad", {"data": {"ad": 0}}, {"data": {"ad": 0}}),
            ("vgtime", "ad", {}, {}),
            ("weread", "readingstat", {"x": 1},
             {"friendFinishReadingCount": 0, "markedStatus": 1,
              "friendReadingCount": 0, "friendNotFollowingCount": 0,
              "readingUsers": [], "recommendUsers": [], "isReading": 0,
              "readingCount": 0, "finishReadingCount": 0,
              "todayReadingCount": 0}),
            ("weread", "readingStat", {"x": 1},
             {"friendFinishReadingCount": 0, "mixReadingUsers": [],
              "friendReadingCount": 0, "friendNotFollowingCount": 0,
              "recommendUsers": [], "isReading": 0, "readingCount": 0,
              "finishReadingCount": 0, "todayReadingCount": 0}),
            ("weread", "chapterReview", {"x": 1},
             {"synckey": 0, "shareCount": 0}),
            ("weread", "review", {"x": 1},
             {"refUsers": [], "hasMore": 0, "totalCount": 0, "removed": [],
              "columns": [], "atUsers": [], "reviews": []}),
            ("weread", "profile", {"showMedal": 1, "name": "n"},
             {"showMedal": 0, "name": "n", "showReview": 0,
              "canExchangeDay": 0, "exchangeMsg": ""}),
            ("weread", "mobileSync", {"discover": True, "k": 1},
             {"discover": False, "k": 1, "discoverFeed": 0, "browseUpdate": 0,
              "notifCount": 0, "storyfeed": 0, "storyfeedUpdated": 0,
              "readingExchange": 0, "friendReviewUpdate": 0}),
        ]
        for record_id, needle, payload, expected in cases:
            with self.subTest(record=record_id, needle=needle):
                self.assertEqual(
                    expected,
                    self._run_jq(self._jq_program(record_id, needle), payload),
                )
        # readerEntrance embeds the current epoch second, like the JS
        # parseInt(new Date().getTime() / 1000).
        import time

        result = self._run_jq(self._jq_program("weread", "readerEntrance"), {})
        self.assertEqual(0, result["hasGroup"])
        self.assertLessEqual(abs(result["synckey"] - int(time.time())), 5)

    def test_js_to_jq_converter_replaces_scripts_and_is_idempotent(self) -> None:
        for record_id in sync.JS_TO_JQ_CONVERSIONS:
            source = (ROOT / f"Rewrite/Sources/Apps/{record_id}.conf").read_text(
                encoding="utf-8")
            # Shipped source already converted: no script lines remain and
            # postprocessing it again changes nothing.
            self.assertNotIn("script-path=", source, record_id)
            self.assertIn("[Body Rewrite]", source, record_id)
            self.assertEqual(
                source,
                sync.postprocess_converted_source({"id": record_id}, source),
                record_id,
            )
        # A fresh upstream-shaped source gets its script lines swapped for
        # jq, MITM untouched, and an already-removed upstream script is
        # not resurrected.
        upstream = (
            "[Script]\n"
            "# vgTime\n"
            "vgTime = type=http-response,pattern=^http:\\/\\/app02\\.vgtime"
            "\\.com:8080\\/vgtime-app\\/api\\/v2\\/init\\/ad\\.json,"
            "requires-body=1,script-path=https://example.com/js/vgtime.js\n"
            "\n[MITM]\nhostname = %APPEND% app02.vgtime.com\n"
        )
        converted = sync.postprocess_converted_source({"id": "vgtime"}, upstream)
        self.assertNotIn("script-path=", converted)
        self.assertNotIn("[Script]", converted)
        self.assertIn("http-response-jq", converted)
        self.assertIn("hostname = %APPEND% app02.vgtime.com", converted)
        self.assertEqual(
            converted,
            sync.postprocess_converted_source({"id": "vgtime"}, converted),
        )
        removed = "[MITM]\nhostname = %APPEND% app02.vgtime.com\n"
        self.assertEqual(
            removed,
            sync.postprocess_converted_source({"id": "vgtime"}, removed),
        )
        # Umetrip needs request-header handling and must stay JS.
        umetrip = (ROOT / "Rewrite/Sources/Apps/umetrip.conf").read_text(
            encoding="utf-8")
        self.assertIn("Umetrip_remove_ads.js", umetrip)

    def test_cleaner_admission_exclusions_and_wildcards(self) -> None:
        upstream = "\n".join(
            [
                "#!name=CLEANER",
                "[Rule]",
                "DOMAIN,p3-ad-sign.byteimg.com,DIRECT",
                "DOMAIN-WILDCARD,*-ad-sign.byteimg.com,REJECT",
                "DOMAIN-WILDCARD,ads*-normal-l*.zijieapi.com,REJECT",
                "DOMAIN-SUFFIX,getui.com,REJECT",
                "DOMAIN-SUFFIX,gepush.com,REJECT",
                "DOMAIN,sdk.open-track.alipay.com,REJECT",
                "DOMAIN,shopee-tracker-sign-in.shopeemobile.com,REJECT",
                "DOMAIN,m-stat.m.shopee.tw,REJECT",
                "",
                "[URL Rewrite]",
                r"^https?://api.xiaoyi.com\/v5\/app\/mobile\/ads - REJECT",
                r"^https?://api.xiaoyi.com\/v5\/app\/config\?userid=.* - REJECT",
                "",
                "[Body Rewrite]",
                r"http-response-jq ^https:\/\/api\.pinterest\.com\/v\d\/feeds\/home\/\? '.data |= map(select(.is_promoted == false))'",
                "",
                "[Script]",
                "web-element-block = type=http-response,pattern=^https?:\\/\\/([a-zA-Z0-9-]+\\.)*(baozimhcn|dzmanga)\\.com\\/.*,requires-body=1,script-path=https://lowertop.github.io/Shadowrocket-First/JS/baozimh.js",
                "",
                "[MITM]",
                "hostname = %APPEND% static-tw.baozimh.com, *.baozimhcn.com, *.dzmanga.com, *.xiaoyi.com, api.pinterest.com",
            ]
        )
        record = {
            "id": "cleaner",
            "name": "Cleaner",
            "source_url": "https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/Cleaner.module",
            "risk": "medium",
        }
        converted, _ = sync.converted_source(record, upstream)
        converted = sync.postprocess_converted_source(record, converted)
        # DIRECT exception stays ahead of the REJECT wildcard.
        self.assertLess(
            converted.index("DOMAIN,p3-ad-sign.byteimg.com,DIRECT"),
            converted.index("DOMAIN-WILDCARD,*-ad-sign.byteimg.com,REJECT"),
        )
        # Narrow zijieapi ad wildcard survives the protected-core token.
        self.assertIn(sync.CLEANER_ZIJIEAPI_AD_WILDCARD, converted)
        for excluded in sync.CLEANER_EXCLUDED_RULE_LINES:
            self.assertNotIn(excluded, converted)
        self.assertIn("DOMAIN,m-stat.m.shopee.tw,REJECT", converted)
        self.assertIn("mobile", converted)
        self.assertIn("- reject", converted)
        self.assertNotIn("- REJECT", converted)
        self.assertNotIn("app/config", converted.replace("\\/", "/"))
        # Pinterest jq duplicates kelee pinterest.conf; section is dropped.
        self.assertNotIn("http-response-jq", converted)
        self.assertNotIn("[Body Rewrite]", converted)
        self.assertIn("api.xiaoyi.com", converted)
        self.assertNotIn("*.xiaoyi.com", converted)
        self.assertIn("baozimh.js,script-update-interval=86400", converted)
        # Idempotent: re-syncing the shipped source changes nothing.
        shipped = (ROOT / "Rewrite/Sources/Apps/cleaner.conf").read_text(encoding="utf-8")
        self.assertEqual(shipped, sync.postprocess_converted_source(record, shipped))

    def test_normalize_jq_syntax_fixes_silent_failures(self) -> None:
        # 2027-01-01 audit: these upstream jq typos compiled nowhere and
        # silently disabled their filters; sync must not reintroduce them.
        broken = "\n".join(
            [
                """http-response-jq ^https://api.zhihu.com/x 'select(.target?.answer_type?// "" | tostring)'""",
                r"""http-response-jq ^https://app.bilibili.com/x 'select((.uri? // "") | test("cm\.bilibili|ad\.bilibili|mall\.bilibili|bilicm"))'""",
                """http-response-jq ^https://gateway.kugou.com/x 'def namesToRemove:["AI帮唱","长相思2","K歌","小说","游戏"];def removeParentIfNameMatches:if type=="object"then with_entries(select(.value|(type=="object"and .name as $name|$name|IN(namesToRemove[])|not)))|map_values(removeParentIfNameMatches)else .end;removeParentIfNameMatches'""",
                "http-response-jq ^https://comment-card.iqiyi.com/x ''",
            ]
        )
        fixed = sync.normalize_jq_syntax(broken)
        self.assertIn('select((.target?.answer_type?) // ""', fixed)
        self.assertIn(r'test("cm\\.bilibili|ad\\.bilibili|mall\\.bilibili|', fixed)
        self.assertIn("def namesToRemove: [", fixed)
        self.assertIn("else . end; removeParentIfNameMatches", fixed)
        self.assertIn("iqiyi.com/x '.'", fixed)
        self.assertEqual(fixed, sync.normalize_jq_syntax(fixed))


if __name__ == "__main__":
    unittest.main()

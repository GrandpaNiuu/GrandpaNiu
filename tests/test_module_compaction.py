import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build_module  # noqa: E402


class ModuleCompactionTests(unittest.TestCase):
    def test_url_rewrite_compaction_preserves_reject_suffix(self) -> None:
        body = "\n".join(
            [
                r"^https?:\/\/a\.example\.com\/ad - reject",
                r"^https?:\/\/b\.example\.com\/ad - reject",
                r"^https?:\/\/c\.example\.com\/ad - reject-dict",
                r"^https?:\/\/link\.example\.com\/x http://$1 302",
            ]
        )

        compacted = build_module.compact_url_rewrite(body)

        self.assertIn(r"(?:^https?:\/\/a\.example\.com\/ad)|(?:^https?:\/\/b\.example\.com\/ad) - reject", compacted)
        self.assertIn(r"(?:^https?:\/\/c\.example\.com\/ad) - reject-dict", compacted)
        self.assertIn(r"^https?:\/\/link\.example\.com\/x http://$1 302", compacted)
        self.assertNotIn(r"\/ad reject", compacted)

    def test_body_rewrite_compaction_only_merges_identical_operations(self) -> None:
        body = "\n".join(
            [
                r"http-response ^https?:\/\/a\.example\.com\/api ad_list []",
                r"http-response ^https?:\/\/b\.example\.com\/api ad_list []",
                r"http-response ^https?:\/\/c\.example\.com\/api ad_list {}",
            ]
        )

        compacted = build_module.compact_body_rewrite(body)

        self.assertIn(r"http-response (?:^https?:\/\/a\.example\.com\/api)|(?:^https?:\/\/b\.example\.com\/api) ad_list []", compacted)
        self.assertIn(r"http-response (?:^https?:\/\/c\.example\.com\/api) ad_list {}", compacted)

    def test_body_rewrite_compaction_merges_same_pattern_delpaths(self) -> None:
        body = "\n".join(
            [
                r"""http-response-jq ^https:\/\/api\.example\.com\/cms\? 'delpaths([["result","ad_banner"]])'""",
                r"""http-response-jq ^https:\/\/api\.example\.com\/cms\? 'delpaths([["result","ad_popup"],["result","ad_banner"]])'""",
                r"""http-response-jq ^https:\/\/api\.example\.com\/other\? 'delpaths([["result","ad_banner"]])'""",
            ]
        )

        compacted = build_module.compact_body_rewrite(body)
        lines = [line for line in compacted.splitlines() if line.strip()]

        self.assertEqual(len(lines), 2)
        self.assertIn(r"""'delpaths([["result","ad_banner"],["result","ad_popup"]])'""", compacted)

    def test_body_rewrite_compaction_drops_https_delpaths_covered_by_https_optional(self) -> None:
        body = "\n".join(
            [
                r"""http-response-jq ^https:\/\/api\.example\.com\/cms\? 'delpaths([["result","ad_banner"]])'""",
                r"""http-response-jq ^https?:\/\/api\.example\.com\/cms\? 'delpaths([["result","ad_banner"],["result","ad_popup"]])'""",
                r"""http-response-jq ^https:\/\/api\.example\.com\/keep\? 'delpaths([["result","only_here"]])'""",
                r"""http-response-jq ^https?:\/\/api\.example\.com\/keep\? 'delpaths([["result","other"]])'""",
            ]
        )

        compacted = build_module.compact_body_rewrite(body)
        lines = [line for line in compacted.splitlines() if line.strip()]

        # cms https-only group is a strict subset of the https? group: dropped.
        # keep https-only group has a path the broader group lacks: retained.
        self.assertEqual(len(lines), 3)
        self.assertIn("only_here", compacted)

    def test_map_local_compaction_only_merges_identical_responses(self) -> None:
        body = "\n".join(
            [
                r"^https?:\/\/a\.example\.com\/ad data-type=text data=\"{}\" status-code=200",
                r"^https?:\/\/b\.example\.com\/ad data-type=text data=\"{}\" status-code=200",
                r"^https?:\/\/c\.example\.com\/ad data-type=text data=\"[]\" status-code=200",
            ]
        )

        compacted = build_module.compact_map_local(body)

        self.assertIn(
            r"(?:^https?:\/\/a\.example\.com\/ad)|(?:^https?:\/\/b\.example\.com\/ad) data-type=text data=\"{}\" status-code=200",
            compacted,
        )
        self.assertIn(r"(?:^https?:\/\/c\.example\.com\/ad) data-type=text data=\"[]\" status-code=200", compacted)


if __name__ == "__main__":
    unittest.main()

"""Offline regression tests for the public skills mirror."""
import hashlib
import json
import pathlib
import tempfile
import unittest
import urllib.error
from unittest.mock import patch

import sync


class MirrorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = pathlib.Path(self.temp.name)
        self.bodies = {
            "alterlab-price-watch": b"Helper: `scripts/price_watch.py`",
            "alterlab-rank-report": b"Helper: `scripts/rank_report.py`",
            "alterlab-lead-list": b"Helper: `scripts/lead_list.py`",
            "alterlab-scrape": b"Helper: `scripts/scrape.py`",
            "alterlab-knowledge": b"No helper; use the MCP tool.",
        }
        self.responses = {}
        index = {"skills": []}
        for name, body in self.bodies.items():
            url = f"{sync.BASE}/agent-skills/{name}/SKILL.md"
            self.responses[url] = body
            index["skills"].append({
                "name": name, "url": url,
                "digest": "sha256:" + hashlib.sha256(body).hexdigest(),
            })
        for name, helper in (
            ("alterlab-price-watch", "price_watch.py"),
            ("alterlab-rank-report", "rank_report.py"),
            ("alterlab-lead-list", "lead_list.py"),
            ("alterlab-scrape", "scrape.py"),
        ):
            self.responses[f"{sync.BASE}/agent-skills/{name}/scripts/{helper}"] = b"print('helper')"
        self.responses[f"{sync.BASE}/.well-known/agent-skills/index.json"] = json.dumps(index).encode()

    def fetch(self, url):
        if url not in self.responses:
            raise urllib.error.HTTPError(url, 404, "Not found", {}, None)
        return self.responses[url]

    def test_mirrors_exact_documented_helpers_and_skips_no_helper(self):
        with patch.object(sync, "ROOT", self.root), patch.object(sync, "get", side_effect=self.fetch) as fetch:
            sync.main()
        for name, helper in (
            ("alterlab-price-watch", "price_watch.py"),
            ("alterlab-rank-report", "rank_report.py"),
            ("alterlab-lead-list", "lead_list.py"),
            ("alterlab-scrape", "scrape.py"),
        ):
            self.assertEqual((self.root / "agent-skills" / name / "scripts" / helper).read_bytes(), b"print('helper')")
        self.assertTrue((self.root / "agent-skills" / "alterlab-knowledge" / "SKILL.md").is_file())
        self.assertFalse((self.root / "agent-skills" / "alterlab-knowledge" / "scripts").exists())
        self.assertFalse(any("knowledge/scripts/" in c.args[0] for c in fetch.call_args_list))

    def test_declared_missing_helper_fails_mirror(self):
        missing = f"{sync.BASE}/agent-skills/alterlab-price-watch/scripts/price_watch.py"
        del self.responses[missing]
        with patch.object(sync, "ROOT", self.root), patch.object(sync, "get", side_effect=self.fetch):
            with self.assertRaises(urllib.error.HTTPError) as error:
                sync.main()
        self.assertEqual(error.exception.code, 404)
        self.assertFalse((self.root / "agent-skills" / "alterlab-price-watch" / "SKILL.md").exists())

    def test_digest_mismatch_is_rejected(self):
        url = f"{sync.BASE}/agent-skills/alterlab-price-watch/SKILL.md"
        self.responses[url] = b"tampered"
        with patch.object(sync, "ROOT", self.root), patch.object(sync, "get", side_effect=self.fetch):
            with self.assertRaises(SystemExit):
                sync.main()


if __name__ == "__main__":
    unittest.main()

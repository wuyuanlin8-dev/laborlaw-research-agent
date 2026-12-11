from __future__ import annotations

import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONNECTOR = ROOT / "workbuddy-connector"


class WorkBuddyConnectorTests(unittest.TestCase):
    def test_package_has_required_files(self) -> None:
        for name in ("connector-meta.json", "mcp.json", "token-schema.json", "icon.svg",
                     "skills/labor-law-research/SKILL.md"):
            self.assertTrue((CONNECTOR / name).is_file(), name)

    def test_mcp_uses_single_secure_remote_server_and_token_placeholder(self) -> None:
        mcp = json.loads((CONNECTOR / "mcp.json").read_text(encoding="utf-8"))
        self.assertEqual(list(mcp["mcpServers"]), ["yuandian"])
        server = mcp["mcpServers"]["yuandian"]
        self.assertEqual(server["type"], "streamableHttp")
        self.assertEqual(server["url"], "https://open.chineselaw.com/mcp")
        self.assertEqual(server["headers"]["Authorization"], "Bearer ${YUANDIAN_API_KEY}")
        self.assertTrue(server["url"].startswith("https://"))

    def test_token_schema_matches_mcp_placeholder_without_real_secret(self) -> None:
        metadata = json.loads((CONNECTOR / "connector-meta.json").read_text(encoding="utf-8"))
        token = json.loads((CONNECTOR / "token-schema.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["auth_mode"], "token")
        self.assertGreaterEqual(tuple(map(int, metadata["minWorkbuddyVersion"].split("."))), (4, 23, 0))
        keys = {field["key"] for field in token["fields"]}
        placeholders = set(re.findall(r"\$\{([A-Z0-9_]+)\}",
                                      (CONNECTOR / "mcp.json").read_text(encoding="utf-8")))
        self.assertEqual(placeholders, keys)
        self.assertTrue(any(field["type"] == "password" for field in token["fields"]))


if __name__ == "__main__":
    unittest.main()

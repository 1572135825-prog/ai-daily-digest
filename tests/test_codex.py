import os
import subprocess
import unittest
from unittest.mock import patch

from ai_daily_digest.sources.codex import _github_headers


class CodexAuthenticationTests(unittest.TestCase):
    def test_explicit_github_token_takes_precedence(self):
        with patch.dict(os.environ, {"GITHUB_TOKEN": "env-token"}, clear=True), patch(
            "ai_daily_digest.sources.codex.subprocess.check_output"
        ) as check_output:
            headers = _github_headers()

        self.assertEqual(headers["Authorization"], "Bearer env-token")
        check_output.assert_not_called()

    def test_github_cli_token_is_used_as_fallback(self):
        with patch.dict(os.environ, {}, clear=True), patch(
            "ai_daily_digest.sources.codex.subprocess.check_output",
            return_value="cli-token\n",
        ):
            headers = _github_headers()

        self.assertEqual(headers["Authorization"], "Bearer cli-token")

    def test_anonymous_access_remains_available_without_cli_credentials(self):
        with patch.dict(os.environ, {}, clear=True), patch(
            "ai_daily_digest.sources.codex.subprocess.check_output",
            side_effect=subprocess.CalledProcessError(1, ["gh", "auth", "token"]),
        ):
            headers = _github_headers()

        self.assertNotIn("Authorization", headers)


if __name__ == "__main__":
    unittest.main()

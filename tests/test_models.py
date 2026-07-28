from datetime import datetime, timezone
import unittest

from ai_daily_digest.models import CATEGORIES, CATEGORY_LABELS, Item
from ai_daily_digest.sources import FETCHERS


class ItemSerializationTests(unittest.TestCase):
    def test_public_categories_only_include_six_update_sections(self):
        expected = [
            "arxiv",
            "ai_news",
            "github_trending",
            "llm_updates",
            "claude_code",
            "codex",
        ]

        self.assertEqual(CATEGORIES, expected)
        self.assertEqual(list(CATEGORY_LABELS), expected)
        self.assertEqual(list(FETCHERS), expected)

    def test_round_trip_preserves_content_evidence(self):
        now = datetime(2026, 7, 20, 9, 0, tzinfo=timezone.utc)
        item = Item(
            category="ai_news",
            title="AI industry update",
            url="https://example.com/ai-update",
            source="Example",
            published_at=now,
            content="Verified page body",
            source_version="etag:v1|sha256:abc",
            retrieved_at=now,
            provenance={"status": "verified", "content_sha256": "abc"},
        )

        restored = Item.from_dict(item.to_dict())

        self.assertEqual(restored, item)


if __name__ == "__main__":
    unittest.main()

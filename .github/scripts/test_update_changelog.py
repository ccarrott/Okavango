import unittest
from unittest.mock import patch

from update_changelog import (
    BOT_BRANCH, entry, merged_prs, recorded_numbers, safe_title, update,
)

REPO = "okavang0/Okavango"
INITIAL = (
    "# Changelog\n\nKeep this introduction.\n\n"
    "## 2026-12-24\n\n"
    "### 2026-12-24 — Research\n\n"
    "- Sourced research. [#9](https://github.com/okavang0/Okavango/pull/9).\n\n"
    "## 2026-12-23\n\n- Earlier work.\n"
)


def pr(number, when="2026-12-24T12:00:00Z", title="Add research", branch="docs"):
    return {
        "number": number,
        "title": title,
        "merged_at": when,
        "head": {"ref": branch},
        "user": {"login": "contributor"},
    }


class ChangelogTests(unittest.TestCase):
    def test_add_and_preserve_history(self):
        output, count = update(
            INITIAL, [pr(10), pr(9)], REPO, lambda _: False
        )
        self.assertEqual(count, 1)
        self.assertIn("Keep this introduction.", output)
        self.assertIn("- Earlier work.", output)
        self.assertIn("- Sourced research.", output)
        self.assertIn("### 2026-12-24 — Merged pull requests", output)
        self.assertEqual(recorded_numbers(output, REPO), {9, 10})
        self.assertEqual(update(output, [pr(9), pr(10)], REPO, lambda _: False),
                         (output, 0))

    def test_wat_midnight_and_sorted_dates(self):
        output, count = update(
            INITIAL, [pr(11, "2026-12-24T23:45:00Z")], REPO, lambda _: False
        )
        self.assertEqual(count, 1)
        self.assertLess(output.index("## 2026-12-25"), output.index("## 2026-12-24"))

    def test_repeat_same_day_and_preserve_other_categories(self):
        once, _ = update(INITIAL, [pr(10)], REPO, lambda _: False)
        once = once.replace(
            "## 2026-12-23", "### 2026-12-24 — Other\n\n- Manual note.\n\n## 2026-12-23"
        )
        twice, count = update(once, [pr(11), pr(10)], REPO, lambda _: False)
        self.assertEqual(count, 1)
        self.assertEqual(twice.count("### 2026-12-24 — Merged pull requests"), 1)
        self.assertIn("- Manual note.", twice)
        self.assertLess(twice.index("/pull/11"), twice.index("Manual note."))

    def test_skip_bot_and_changelog_only(self):
        output, count = update(
            INITIAL, [pr(10, branch=BOT_BRANCH), pr(11)], REPO, lambda _: True
        )
        self.assertEqual((output, count), (INITIAL, 0))

    def test_no_duplicate_for_external_repository(self):
        external = INITIAL + "\n- [external](https://github.com/other/project/pull/10)\n"
        output, count = update(external, [pr(10)], REPO, lambda _: False)
        self.assertEqual(count, 1)
        self.assertIn("https://github.com/okavang0/Okavango/pull/10", output)

    def test_title_is_safe_data(self):
        secret = "ghp_" + "a" * 25
        self.assertNotIn(secret, safe_title(secret))
        self.assertIn("omitted pending review", safe_title(secret))
        value = entry(pr(10, title="<script>\n@everyone [bad](https://example.com)"), REPO)
        self.assertNotIn("<script>", value)
        self.assertNotIn("@everyone", value)
        self.assertNotIn("https://example.com", value)

    def test_invalid_changelog_fails_closed(self):
        with self.assertRaises(ValueError):
            update("# Changelog\n", [pr(10)], REPO, lambda _: False)

    @patch("update_changelog.api_json")
    def test_api_pagination_and_unmerged_filtering(self, api):
        closed = dict(pr(10), merged_at=None)
        api.side_effect = [[closed] * 99 + [pr(11)], [pr(12)]]
        self.assertEqual([p["number"] for p in merged_prs(REPO, None)], [11, 12])
        self.assertEqual(api.call_count, 2)


if __name__ == "__main__":
    unittest.main()

"""Run with: python3 -m unittest discover -s .github/scripts

Risky-looking values are built from pieces so this file passes the guards itself.
"""
import unittest

from repo_guards import check_line

ID_11 = "4820" + "5519" + "376"
ID_13 = "4820" + "5519" + "37604"
ID_9 = "4820" + "55193"


class RepoGuards(unittest.TestCase):
    def test_flags_id_like_numbers(self):
        for value in (ID_9, ID_11, ID_13):
            self.assertTrue(check_line(f'const id = "{value}"'), len(value))

    def test_flags_phone_numbers(self):
        self.assertTrue(check_line("+234 " + "803 " + "482 0551"))
        self.assertTrue(check_line("+27" + "8248" + "20551"))
        self.assertTrue(check_line("+256 " + "772 " + "482 055"))
        self.assertTrue(check_line("+233 " + "244 " + "482 055"))

    def test_flags_secrets(self):
        for value in ("sk" + "_live_" + "a1B2" * 6, "ghp" + "_" + "a1B2" * 9, "AKIA" + "A1B2" * 4):
            self.assertTrue(check_line(f"KEY={value}"), value[:4])

    def test_flags_placeholders(self):
        self.assertTrue(check_line("github.com/ORG_NAME"))
        self.assertFalse(check_line("github.com/ORG_NAME", placeholders=False))

    def test_allows_fake_values(self):
        for value in ("00000000000", "1111111111111", "12345678901", "+234 000 000 0000", "+256 000 000 000", "+233 000 000 000"):
            self.assertEqual(check_line(value), [], value)

    def test_allows_links_dates_and_short_numbers(self):
        for value in (f"[Gazette](https://example.org/{ID_11}.pdf)", "2026-12-21", "R10 in 52893", "20261221"):
            self.assertEqual(check_line(value), [], value)

    def test_allowlist(self):
        self.assertEqual(check_line(ID_13, frozenset({ID_13})), [])

    def test_never_repeats_the_value(self):
        self.assertNotIn(ID_11, " ".join(check_line(ID_11)))


if __name__ == "__main__":
    unittest.main()

# Fake Test-Data Guidelines

okavango handles identity verification and payments across African markets. Every contributor, test fixture, and documentation example must use **synthetic, clearly fake data only**.

## Why we never use real data (even your own)

1. **Privacy laws apply to contributor repos.** National frameworks (such as Nigeria's NDPA, South Africa's POPIA, and Kenya's Data Protection Act) protect personal identifiers including ID numbers, biometrics, bank identifiers, and phone numbers.
2. **Git history is permanent.** Deleting a line in a later commit does not remove it from prior commits, forks, or caches.
3. **Zero-data-store principle.** okavango wraps licensed providers and never stores real personal data in code, tests, issues, pull requests, or screenshots.

## How to create safe, format-valid fake values

Use values that satisfy format or regex checks while unmistakably belonging to no real person:

| Data type | Safe example | Notes |
|---|---|---|
| Email addresses | `fake_user@example.com` | Use reserved `.example` / `example.com` domains ([RFC 2606](https://www.rfc-editor.org/rfc/rfc2606)). |
| Names | `Test User`, `Jane Example` | Avoid real colleagues, public figures, or personal names. |
| Nigerian NIN / BVN (11 digits) | `00000000000` | Use repeated zeros or clearly synthetic sequences; never copy a real issued number. |
| Kenyan / SA / BW ID numbers | `00000000`, `0000000000000` | Use repeated-digit or incrementing sequences (CI runs `.github/scripts/repo_guards.py` to block realistic IDs); if a checksummed dummy value must be committed, add it to `.github/guard-allowlist.txt`. |
| Ugandan NIN (14 letters/digits), national ID card number (9 digits), TIN (10 digits) | `00000000000000`, `000000000`, `0000000000` | Formats from [`countries/ug`](../countries/ug/README.md); the NIN length is provider-documented, not official, so keep validators permissive. |
| Ghana Card PIN | `GHA-000000000-0` | Format from [`countries/gh`](../countries/gh/README.md): `GHA-` plus 9 digits plus a checksum character. The checksum algorithm is not published, so this all-zero example will not pass a real checksum check; generate checksummed fakes in test code instead. |
| Phone numbers | `+2340000000000`, `+254000000000`, `+256000000000`, `+233000000000` | Use all-zero subscriber digits or officially reserved test ranges; never use a working number. |
| API keys / webhook secrets | `fake_test_key_000000`, `whsec_fake_example_only` | Prefix with `fake_` so secret scanners and reviewers immediately recognize them as dummy values. |
| Documents & selfies | Blank placeholder PNG/SVG with `FAKE TEST` text | Never upload photos of real ID cards, passports, or faces. |

When a validator requires a **valid checksum**, write a small deterministic generator helper inside the test file rather than pasting a real checksummed number from the wild.

## Naming conventions for fixtures

Use the `fake_` prefix consistently for test fixtures, variables, and helper factories so reviewers can distinguish synthetic inputs at a glance:

- **Fixture files:** `fake_ng_nin.json`, `fake_ke_payout_webhook.json`, `fake_za_id_invalid.json`
- **Variables / constants:** `fake_bvn`, `fake_phone`, `fake_customer_email`, `fake_api_key`
- **Factory helpers:** `make_fake_verification_request()`, `build_fake_payout_event()`

Never name a fixture after a real customer, teammate, or live transaction ID.

## If real data is committed by accident

Do **not** open a public issue or PR quoting the value, and do **not** assume a follow-up commit that deletes the line fixes the leak: the data remains in git history.

1. Report the leak **privately** right away following [SECURITY.md](../SECURITY.md#personal-data-leaks) (private vulnerability reporting on the **Security** tab or direct message to a maintainer in [MAINTAINERS.md](../MAINTAINERS.md)).
2. Do not push more copies or share screenshots containing the leaked value.
3. If an API key, token, or webhook secret was exposed, **rotate/revoke it immediately** with the provider.
4. Maintainers will coordinate removing the sensitive commit(s) from repository history.

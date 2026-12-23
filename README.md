# okavango

**Plug in once. Verify identities and track payments across Africa.**

okavango is an open-source toolkit that puts one clean interface in front of the messy, country-by-country plumbing of **KYC / ID verification** and **cross-border payments** in Africa. Every developer currently spends months working out the same ID formats, provider APIs and compliance rules from scratch, country by country. We'd rather do that work once, together, in the open.

> Born in the **AI Lounge Africa** community. Built by Africans, for anyone building on African rails.

---

## Status

🌱 **Early days.** We're scoping the first six countries:

| Country | Code | Focus | Folder |
|---|---|---|---|
| 🇳🇬 Nigeria | `ng` | ID formats, verification providers, payment rails | [`countries/ng`](countries/ng) |
| 🇰🇪 Kenya | `ke` | ID formats, verification providers, mobile money | [`countries/ke`](countries/ke) |
| 🇿🇦 South Africa | `za` | ID formats, verification providers, payment rails | [`countries/za`](countries/za) |
| 🇧🇼 Botswana | `bw` | ID formats, verification providers, payment rails | [`countries/bw`](countries/bw) |
| 🇺🇬 Uganda | `ug` | ID formats, verification providers, mobile money | [`countries/ug`](countries/ug) |
| 🇬🇭 Ghana | `gh` | ID formats, verification providers, payment rails | [`countries/gh`](countries/gh) |

Want your country added? [Open a "New country" issue](../../issues/new/choose).

## What we're building

1. **Country specs:** a plain, sourced description of each country's ID types (format, length, checksum rules, who issues them) and payment rails.
2. **Validators:** offline checks that catch obviously wrong IDs *before* anyone calls a paid API.
3. **Provider adapters:** one common interface in front of each country's verification and payment providers, so switching providers or countries doesn't mean rewriting your app.
4. **A compliance map:** what each country requires (data protection law, retention rules, consent), written for developers, with links to the official sources.

```text
your app ──► okavango (one interface)
                 ├── countries/ng ──► NG providers
                 ├── countries/ke ──► KE providers
                 ├── countries/za ──► ZA providers
                 ├── countries/bw ──► BW providers
                 ├── countries/ug ──► UG providers
                 └── countries/gh ──► GH providers
```

> **Stack:** still open. Propose and vote in [Discussions](../../discussions) before we write the core.

## What this is *not*

- **Not a data store.** okavango never keeps anyone's ID numbers or personal data.
- **Not legal advice.** The compliance map points you to official sources; it doesn't replace a lawyer.
- **Not a provider.** We wrap existing licensed providers; we don't replace them.

## Get involved

You don't need an invite to contribute. Fork the repo, pick an issue, open a pull request.

- 👋 New here? Start with issues labelled [`good first issue`](../../issues?q=is%3Aopen+label%3A%22good+first+issue%22).
- 📖 Read [CONTRIBUTING.md](CONTRIBUTING.md) before your first PR.
- 💬 Ideas and questions go to [Discussions](../../discussions), not issues.
- 🔒 Found a security problem? **Don't open an issue.** Follow [SECURITY.md](SECURITY.md).

Non-coders are welcome too: researching a country's ID rules, checking official sources, writing docs and testing are all real contributions.

## Ground rules

- **No real personal data, ever.** No real ID numbers, BVNs, phone numbers or selfies in code, tests, issues or screenshots. Use clearly fake test values.
- **No secrets.** API keys go in `.env` (git-ignored), never in commits.
- **Cite sources.** Any claim about a country's ID format or regulation links to an official or primary source.

## License

[Apache License 2.0](LICENSE): free to use, modify and ship commercially, with an explicit patent grant from contributors.

## Community

- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Maintainers](MAINTAINERS.md)

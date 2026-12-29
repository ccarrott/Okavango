# okavango

**Keep your signup, change your provider.**

okavango is an open-source toolkit for **KYC / identity verification** across Africa. We aim to put one clean interface in front of country-specific ID formats, verification providers and compliance rules, so developers can change providers without rewriting their signup flow. We'd rather do that research once, together, in the open.

**First release: identity verification only.** Payment rails and payment providers are being researched for future use; payment execution and cross-border payment integrations are not part of the current implementation roadmap.

> Born in the **AI Lounge Africa** community. Built by Africans, for anyone building on African rails.

---

## Status

🌱 **Early days.** We're scoping the first six countries:

| Country | Code | Focus | Folder |
|---|---|---|---|
| 🇳🇬 Nigeria | `ng` | ID formats, verification providers, compliance | [`countries/ng`](countries/ng) |
| 🇰🇪 Kenya | `ke` | ID formats, verification providers, compliance | [`countries/ke`](countries/ke) |
| 🇿🇦 South Africa | `za` | ID formats, verification providers, compliance | [`countries/za`](countries/za) |
| 🇧🇼 Botswana | `bw` | ID formats, verification providers, compliance | [`countries/bw`](countries/bw) |
| 🇺🇬 Uganda | `ug` | ID formats, verification providers, compliance | [`countries/ug`](countries/ug) |
| 🇬🇭 Ghana | `gh` | ID formats, verification providers, compliance | [`countries/gh`](countries/gh) |

**Country status legend:** 🔴 not started · 🟡 researching · 🟢 spec done · 🔵 implementing · ✅ validators + adapters shipped.

Current milestones are marked on each country page. See the [official status definitions and Spec done acceptance criteria](MAINTAINERS.md#country-status-and-specification-completion) for what each milestone means and how it is reviewed.

Want your country added? [Open a "New country" issue](../../issues/new/choose) or start a [Discussion](../../discussions). See [how to propose new countries](https://github.com/okavang0/Okavango/discussions/71). Check for an existing request first. Maintainers coordinate the request and follow the [new-country decision process](MAINTAINERS.md#new-country-requests) before adding it to the roadmap.

## What we're building

1. **Country specs:** a plain, sourced description of each country's ID types (format, length, checksum rules, who issues them) and relevant compliance requirements. Payment rails are research only.
2. **Validators:** offline checks that catch obviously wrong IDs *before* anyone calls a paid API.
3. **Provider adapters:** one common interface in front of each country's identity verification providers, so switching providers or countries doesn't mean rewriting your app.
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

See the [research and design workstreams](docs/research-roadmap.md) for current coordination, open questions and dependencies.

## What this is *not*

- **Not a data store.** okavango never keeps anyone's ID numbers or personal data.
- **Not legal advice.** The compliance map points you to official sources; it doesn't replace a lawyer.
- **Not a provider.** We wrap existing licensed providers; we don't replace them.

## Get involved

You don't need an invite to contribute. Fork the repo, pick an issue, open a pull request.

- 👋 New here? Start with issues labelled [`good first issue`](../../issues?q=is%3Aopen+label%3A%22good+first+issue%22).
- 📖 Read [CONTRIBUTING.md](CONTRIBUTING.md) before your first PR.
- 💬 General ideas and questions go to [Discussions](../../discussions). New-country requests can start there or through the issue form.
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

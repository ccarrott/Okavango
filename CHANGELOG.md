# Changelog

This file records notable changes to Okavango. Dates are in West Africa Time (WAT); pull requests are recorded by their merge date. Entries describe merged changes, not proposed work or production releases. The project is still in its pre-release research phase.

For current tasks and design decisions, see the [research roadmap](docs/research-roadmap.md) and [GitHub issues](https://github.com/okavang0/Okavango/issues). For the full technical history, see [merged pull requests](https://github.com/okavang0/Okavango/pulls?q=is%3Apr+is%3Amerged).

## 2026-12-24

### 2026-12-24 — Research and documentation

- Moved provider research into each country's `providers.md`, retained the shared index, and updated country links and research coordination. Existing Nigeria, Kenya and South Africa provider tables were preserved; Botswana, Uganda and Ghana remain incomplete. [#99](https://github.com/okavang0/Okavango/pull/99) (phensteve).
- Added a dedicated provider research PR template, leaving the ordinary PR checklist unchanged. [#98](https://github.com/okavang0/Okavango/pull/98) (phensteve).
- Clarified identity verification as the first-release focus; payment providers and rails remain research only. Added a research and design roadmap. [#97](https://github.com/okavang0/Okavango/pull/97) (phensteve).
- Added an open-source landscape survey covering identity tools, payment infrastructure and provider SDKs; documented reusable work and evidence gaps. [#73](https://github.com/okavang0/Okavango/pull/73) (Cism-Ch).
- Added South Africa's provider baseline (11 identity verification and 11 payment providers) and aligned the country summary. [#67](https://github.com/okavang0/Okavango/pull/67) (ccarrott).
- Expanded the backend comparison to include Rust and added a runnable research example; this is not a final stack decision. [#65](https://github.com/okavang0/Okavango/pull/65) (coleRodneyMigisha).

### 2026-12-24 — Governance and contribution

- Clarified that country expansion proposals may begin in either an issue or a Discussion, with formal approval still requiring community feedback. [#70](https://github.com/okavang0/Okavango/pull/70) (phensteve).
- Expanded the general PR template with country and coverage categories. [#69](https://github.com/okavang0/Okavango/pull/69) (phensteve).

## 2026-12-23

### 2026-12-23 — Research

- Added Nigeria's KYC and payment-provider baseline, with supported IDs and rails, sandbox access and signup requirements. [#54](https://github.com/okavang0/Okavango/pull/54) (abdulsamadtaiwo648-dotcom).
- Added Kenya's KYC and payment-provider baseline and summarised it on the country page. [#58](https://github.com/okavang0/Okavango/pull/58) (k3lick).
- Added Botswana's initial ID-types research and explicitly marked uncertainties. [#52](https://github.com/okavang0/Okavango/pull/52) (0xClumzzy).
- Documented Uganda's self-reported ID shapes with sample limitations; these are not official format rules. [#53](https://github.com/okavang0/Okavango/pull/53) (coleRodneyMigisha).
- Compared TypeScript, Python, PHP and Go for the shared backend and tested an approach to handling delayed responses without storing personal data. The stack remains undecided. [#51](https://github.com/okavang0/Okavango/pull/51) (ccarrott).

### 2026-12-23 — Tooling and fixes

- Extended forms, CI and documentation to cover all six countries, including Ghana and Uganda. [#64](https://github.com/okavang0/Okavango/pull/64) (abdulsamadtaiwo648-dotcom).
- Corrected the research examples to reject non-ASCII digits in ID-number checks. [#61](https://github.com/okavang0/Okavango/pull/61) (ccarrott).
- Replaced a broken South Africa payment-report source link. [#60](https://github.com/okavang0/Okavango/pull/60) (ccarrott).
- Standardised the provider table headings and contribution instructions (later superseded by the country-file structure). [#59](https://github.com/okavang0/Okavango/pull/59) (phensteve).
- Documented country leads for Kenya, Botswana, Uganda and Ghana. [#55](https://github.com/okavang0/Okavango/pull/55) (phensteve).

## 2026-12-22

### 2026-12-22 — Country research

- Added the initial South Africa country page, then expanded its ID types and compliance research. [#7](https://github.com/okavang0/Okavango/pull/7) (ccarrott); [#47](https://github.com/okavang0/Okavango/pull/47) (ccarrott); [#48](https://github.com/okavang0/Okavango/pull/48) (ccarrott).
- Added Nigeria's ID types and strengthened the compliance section with official sources. [#35](https://github.com/okavang0/Okavango/pull/35) (abdulsamadtaiwo648-dotcom); [#49](https://github.com/okavang0/Okavango/pull/49) (k3lick).
- Added Kenya's initial sourced country research and compliance information. [#50](https://github.com/okavang0/Okavango/pull/50) (Craggy-sense).
- Added Uganda's country page, rebuilt the ID-types section from official sources and expanded compliance documentation. [#36](https://github.com/okavang0/Okavango/pull/36) (coleRodneyMigisha); [#40](https://github.com/okavang0/Okavango/pull/40) (coleRodneyMigisha); [#42](https://github.com/okavang0/Okavango/pull/42) (coleRodneyMigisha).
- Added Ghana's ID-types and compliance specifications. [#44](https://github.com/okavang0/Okavango/pull/44) (1realbzy); [#45](https://github.com/okavang0/Okavango/pull/45) (1realbzy).

### 2026-12-22 — Tooling, security and governance

- Repaired CODEOWNERS and strengthened personal-data and secret scanning. Avoided printing flagged values in CI logs and introduced a reviewed allowlist for synthetic values. [#21](https://github.com/okavang0/Okavango/pull/21) (phensteve).
- Routed country review requests to the corresponding teams while retaining the lead maintainer as fallback owner. [#41](https://github.com/okavang0/Okavango/pull/41) (phensteve).
- Added Markdown lint and link-check workflows. [#37](https://github.com/okavang0/Okavango/pull/37) (olaf6630).
- Established a KYC/payment glossary and repaired its broken source links. [#20](https://github.com/okavang0/Okavango/pull/20) (olaf6630); [#38](https://github.com/okavang0/Okavango/pull/38) (olaf6630).
- Added fake test-data guidance and removed empty test placeholders. [#23](https://github.com/okavang0/Okavango/pull/23) (olaf6630); [#22](https://github.com/okavang0/Okavango/pull/22) (phensteve).
- Documented the commit-and-merge strategy for traceability. [#43](https://github.com/okavang0/Okavango/pull/43) (phensteve).

## 2026-12-21

### 2026-12-21 — Project foundation

- Initial repository setup: project naming, Apache 2.0 licensing, country research structure and contribution templates. See [initial commit](https://github.com/okavang0/Okavango/commit/35901a4d) and the [repository history](https://github.com/okavang0/Okavango/commits/main/).
- Replaced template placeholders, repaired community and security links, and introduced CODEOWNERS and repository guard checks. [#6](https://github.com/okavang0/Okavango/pull/6) (k3lick).

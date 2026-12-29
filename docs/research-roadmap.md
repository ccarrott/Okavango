# Research and design workstreams

This guide links to ongoing work; GitHub issues and Discussions are the source of truth for assignments, status and decisions. Research coverage does not mean production support. The first release is identity-first; payment rails and providers are research only.

## Country research

Follow [#24](https://github.com/okavang0/Okavango/issues/24) for the six-country ID and compliance tracker and [#13](https://github.com/okavang0/Okavango/issues/13) for providers. Reuse existing country pages and avoid duplicating research.

| Country | ID formats | Compliance | Provider baseline or follow-up |
|---|---|---|---|
| Nigeria | [#5](https://github.com/okavang0/Okavango/issues/5) | [#27](https://github.com/okavang0/Okavango/issues/27) | [Nigeria table](../countries/ng/providers.md); [#75](https://github.com/okavang0/Okavango/issues/75), [#81](https://github.com/okavang0/Okavango/issues/81), [#78](https://github.com/okavang0/Okavango/issues/78), [#79](https://github.com/okavang0/Okavango/issues/79), [#82](https://github.com/okavang0/Okavango/issues/82), [#80](https://github.com/okavang0/Okavango/issues/80), [#95](https://github.com/okavang0/Okavango/issues/95) |
| Kenya | [#8](https://github.com/okavang0/Okavango/issues/8) | [#10](https://github.com/okavang0/Okavango/issues/10) | [Kenya table](../countries/ke/providers.md); [#75](https://github.com/okavang0/Okavango/issues/75), [#86](https://github.com/okavang0/Okavango/issues/86), [#87](https://github.com/okavang0/Okavango/issues/87), [#88](https://github.com/okavang0/Okavango/issues/88), [#85](https://github.com/okavang0/Okavango/issues/85), [#84](https://github.com/okavang0/Okavango/issues/84), [#83](https://github.com/okavang0/Okavango/issues/83), [#89](https://github.com/okavang0/Okavango/issues/89), [#95](https://github.com/okavang0/Okavango/issues/95) |
| South Africa | [#28](https://github.com/okavang0/Okavango/issues/28) | [#29](https://github.com/okavang0/Okavango/issues/29) | [South Africa table](../countries/za/providers.md); [#75](https://github.com/okavang0/Okavango/issues/75), [#87](https://github.com/okavang0/Okavango/issues/87), [#90](https://github.com/okavang0/Okavango/issues/90), [#91](https://github.com/okavang0/Okavango/issues/91), [#94](https://github.com/okavang0/Okavango/issues/94), [#93](https://github.com/okavang0/Okavango/issues/93), [#92](https://github.com/okavang0/Okavango/issues/92), [#96](https://github.com/okavang0/Okavango/issues/96), [#95](https://github.com/okavang0/Okavango/issues/95) |
| Botswana | [#9](https://github.com/okavang0/Okavango/issues/9) | [#11](https://github.com/okavang0/Okavango/issues/11) | [Botswana research](../countries/bw/providers.md); [#74](https://github.com/okavang0/Okavango/issues/74) |
| Uganda | [#30](https://github.com/okavang0/Okavango/issues/30) | [#31](https://github.com/okavang0/Okavango/issues/31) | [Uganda research](../countries/ug/providers.md); [#76](https://github.com/okavang0/Okavango/issues/76); [#75](https://github.com/okavang0/Okavango/issues/75) |
| Ghana | [#39](https://github.com/okavang0/Okavango/issues/39) | [#33](https://github.com/okavang0/Okavango/issues/33) | [Ghana research](../countries/gh/providers.md); [#77](https://github.com/okavang0/Okavango/issues/77) |

The original ID and compliance tasks may be closed while official formats and other open questions remain unresolved. Use the country page's open questions to identify evidence gaps, and keep the issue checklists current.

## Backend design

- Common verification request and result: [first version](data-model.md), for [#14](https://github.com/okavang0/Okavango/issues/14). Its open questions are in [Discussion #66](https://github.com/okavang0/Okavango/discussions/66).
- Language-neutral OpenAPI contract: [#15](https://github.com/okavang0/Okavango/issues/15). Coordinate with the common data model and keep the contract a draft until the group agrees.
- Backend stack decision: [#25](https://github.com/okavang0/Okavango/issues/25), [Discussion #56](https://github.com/okavang0/Okavango/discussions/56).
- Deployment and hosting decision: [#62](https://github.com/okavang0/Okavango/issues/62), [Discussion #63](https://github.com/okavang0/Okavango/discussions/63).

The data model and draft API contract can progress before the stack decision. Production implementation must wait for the relevant design decisions. Prefer fake-data sandbox testing and never include real personal data or secrets.

## Proposed countries

The [country expansion discussion](https://github.com/okavang0/Okavango/discussions/71) explains the process. Côte d'Ivoire is tracked in [#72](https://github.com/okavang0/Okavango/issues/72) and is a proposal, not an approved seventh country. A dedicated approval Discussion must be linked in its tracking issue, remain open for at least five days and have a recorded maintainer decision before implementation is scheduled.

See [maintainer governance](../MAINTAINERS.md#new-country-requests) for the approval process.

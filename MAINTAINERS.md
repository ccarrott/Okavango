# Maintainers

| Role | GitHub | Country / area |
|---|---|---|
| Lead maintainer (Owner) | @phensteve | Overall project |
| Backup owner | @ccarrott | Overall project |
| 🇳🇬 Nigeria lead | @phensteve | `countries/ng` |
| 🇰🇪 Kenya lead | @Craggy-sense | `countries/ke` |
| 🇿🇦 South Africa lead | @ccarrott | `countries/za` |
| 🇧🇼 Botswana lead | @0xClumzzy | `countries/bw` |
| 🇺🇬 Uganda lead | @coleRodneyMigisha | `countries/ug` |
| 🇬🇭 Ghana lead | @1realbzy | `countries/gh` |

## Responsibilities

- Review PRs for your area within 3 days
- Triage new issues: add labels, close duplicates, flag `good first issue`
- Keep your country's spec accurate and sourced
- Welcome newcomers

## Decision making

- **Small decisions** (a fix, a doc change): one maintainer's approval.
- **Bigger decisions** (stack choice, formally adding a country to the roadmap, changing the API): discussed in [Discussions](../../discussions), open for at least 5 days, then decided by the maintainers. Silence after 5 days counts as agreement.
- Disagreements that don't resolve go to a simple majority vote of maintainers.

## New-country requests

- Contributors may start with either the [New country / ID type issue form](../../issues/new/choose) or a [Discussion](../../discussions). Check for existing requests first.
- Maintainers triage the request, link an existing Discussion and tracking issue (or create the missing one when needed), and keep one tracking issue per proposed country. Opening an issue is not roadmap approval.
- The formal decision to add a country follows the bigger-decision process above, regardless of where the request started. Record the decision and link it in the tracking issue.
- Once approved, coordinate research and implementation through focused issues and PRs. Requests for an ID type or payment rail in an existing country can use the issue form without a new-country approval process.

## Country status and specification completion

This section is the source of truth for country milestones. They describe the maturity of an **approved** country's work, not approval to add a new country, production readiness, or legal certification. The selected status is the bolded label in the country README.

| Status | Meaning |
|---|---|
| 🔴 not started | Country approved for the roadmap; specification work has not begun. |
| 🟡 researching | Specification research or review is underway; the Spec done criteria below have not yet been met. |
| 🟢 spec done | The country specification has met the acceptance criteria below and has been reviewed; some tracked research or implementation gaps may remain. |
| 🔵 implementing | The specification meets the Spec done criteria and implementation of approved identity-verification scope is underway, following the relevant design decisions. |
| ✅ validators + adapters shipped | The agreed in-scope identity validators and provider adapters have been implemented, tested, reviewed and released; supported coverage and limitations are documented. |

Existing country pages may omit the implementing label until their next status update. The shipped label does not imply support for every ID or provider, production access, or payment execution. Payment rails and payment-provider research remain research-only for the first release.

### Spec done acceptance criteria

Use this checklist in the status-change PR. All items must be satisfied; unresolved details are allowed only under the gap rules below.

- [ ] **ID types (section 1):** identify the relevant ID types, issuers and documented formats/checksums. Distinguish established rules from unknown or unverified ones.
- [ ] **Verification providers (section 2):** document baseline identity-provider coverage and link the country's provider research, covering KYC and payment providers, supported IDs or rails, sandbox availability, signup/solo-developer eligibility and official documentation where available.
- [ ] **Payment rails (section 3):** document the main relevant rails, operators, cross-border availability and sources, with unknowns marked. This is research only.
- [ ] **Compliance (section 4):** document the applicable data protection law, regulator, consent and retention requirements, and any relevant KYC obligations, with sources and limitations.
- [ ] **Open questions (section 5):** record remaining research gaps, their impact and links to existing or new focused tracking issues; classify each gap as blocking or non-blocking for the specification and identify any implementation work it blocks.
- [ ] **Evidence and completeness:** all five sections contain substantive research, not empty tables or placeholders standing in for a baseline. Confirmed factual claims link to official or primary sources. Missing, conflicting or unverified evidence is explicitly marked (for example, `needs-source`), not presented as established fact. No real personal data or secrets are included.
- [ ] **Engineering handoff:** no critical gap prevents the reviewed specification from guiding the agreed identity-verification scope. Supported rules and limitations are clear, and implementation work depending on unresolved evidence is identified and deferred.
- [ ] **Review:** the relevant country lead or responsible maintainer has reviewed the evidence, gap classifications and proposed status change; normal PR approval and passing-check requirements are satisfied before merge.

### Handling unresolved research

A **blocking specification gap** prevents a meaningful, evidence-backed baseline or safe engineering handoff (for example, an empty required section or an unresolved fundamental question affecting the entire intended identity-verification scope). Keep the country researching until the gap is resolved.

A **non-blocking specification gap** is a bounded, explicitly documented unknown with a linked follow-up issue that does not prevent the rest of the specification from being used. It may still block specific implementation work. For example, a missing official ID-number format or checksum can remain open if the rest of the specification meets the criteria; do not implement or claim that unverified rule as supported. If the missing rule prevents a safe handoff for the agreed scope, it is a blocking specification gap instead.

Closing a research issue, merging a provider baseline or marking an ID/compliance tracker item complete is not by itself proof that a country is Spec done. Do not close follow-up issues solely because a status changes.

### Status changes and review

- Propose a status change in a focused PR that updates the bolded status in `countries/<code>/README.md`, links the relevant research/implementation issues, and records the evidence for each applicable milestone criterion. Reuse existing trackers (notably [#24](../../issues/24) and [#13](../../issues/13)) rather than duplicating work.
- Request review from the relevant country lead or responsible maintainer, following existing CODEOWNERS and normal review/merge rules in [CONTRIBUTING.md](CONTRIBUTING.md). The review record in the PR is the decision record. Do not self-approve or bypass required review/checks.
- A status may regress if new evidence invalidates a criterion; use the same reviewed PR process and explain the reason.
- Resolve disagreements and larger scope or roadmap decisions through the decision-making process above. A status change cannot approve a new country, choose the stack, alter the API, or expand the release scope.
- Apply the standard consistently to all approved countries. Adopting this policy does not itself change any existing country status; assess each country in a separate status-change PR.

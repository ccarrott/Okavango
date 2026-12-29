# Contributing to okavango

Thanks for helping. This project only works if many people across many countries each own a small piece, so every contribution counts, code or not.

## The short version

1. Find or open an issue.
2. Comment **"I'll take this"** and wait to be assigned (so two people don't build the same thing).
3. Fork → branch → commit → open a pull request that says `Closes #<issue>`.
4. A reviewer from the right country team reviews it. Fix feedback, get 1 approval, and it gets merged.

## Ways to contribute

| You are… | You can… |
|---|---|
| A developer | Build validators, provider adapters, tests, CI |
| A researcher / analyst | Document a country's ID types and payment rails, with sources |
| A lawyer / compliance person | Review the compliance map for your country |
| A designer / writer | Improve docs, diagrams, the README |
| Anyone | Test things, report bugs, answer questions in Discussions |

## Step by step

### 1. Fork and clone

```bash
# Fork on GitHub first (top-right "Fork" button), then:
git clone https://github.com/<your-username>/Okavango.git
cd Okavango
git remote add upstream https://github.com/okavang0/Okavango.git
```

### 2. Create a branch

Name it `type/short-description`:

```bash
git checkout -b feat/ng-nin-validator
# other examples: fix/za-id-checksum, docs/ke-mobile-money, chore/ci-lint
```

### 3. Keep your fork up to date

```bash
git fetch upstream
git rebase upstream/main
```

### 4. Commit

We use [Conventional Commits](https://www.conventionalcommits.org/) and add a country scope where it applies:

```
feat(ng): add NIN format validator
fix(za): correct ID checksum for edge case
docs(bw): document Omang card fields
chore: add lint workflow
```

### 5. Open a pull request

- Keep PRs **small**, one idea each. Big PRs sit unreviewed.
- Fill in the PR template completely.
- Link the issue: `Closes #12`.
- Make sure checks pass.

### Provider research PRs only

For new or revised KYC/payment provider research, use the [provider research PR template](.github/PULL_REQUEST_TEMPLATE/provider_research.md). Ordinary code, documentation, compliance and tooling PRs use the default template unless they also change provider research.

On the GitHub compare page, append `?quick_pull=1&template=provider_research.md` to the compare URL (or `&template=provider_research.md` if it already has query parameters). For example, for a fork, replace `YOUR-USERNAME` and `YOUR-BRANCH` in:

```text
https://github.com/okavang0/Okavango/compare/main...YOUR-USERNAME:YOUR-BRANCH?quick_pull=1&template=provider_research.md
```

If a PR is already open or the default template appears, copy the provider research checklist from the dedicated template into its description. Request review from each affected country lead; explain non-applicable or unresolved items. The checklist is not required for unrelated PRs.

## Review and merge rules

- `main` is protected: nothing lands without a PR and **1 approving review**.
- `CODEOWNERS` automatically requests reviews from the right country team.
- We **commit-and-merge**, so your PR is traceable and intact.
- Reviewers aim to respond within **3 days**. Ping in the PR if it has been longer.
- Be kind in reviews. Critique the code, not the person.

## Changelog updates

The [project changelog](CHANGELOG.md) lists merged work. The **Prepare changelog update** workflow runs after changes to `main` (excluding changelog-only pushes), daily at 08:00 WAT, or manually from [Actions](https://github.com/okavang0/Okavango/actions). It reads merged PRs targeting `main`, preserves existing entries, and records new PR titles, dates, links and authors. Changelog-only PRs are intentionally omitted to avoid feedback loops; issue creation, direct commits and proposals are not automatically recorded.

The workflow respects the organization restriction on Actions creating or approving PRs:

1. After a run with new entries, use the [automation branch compare link](https://github.com/okavang0/Okavango/compare/main...automation/changelog?expand=1) from the job summary to open a normal PR, or review the existing PR for that branch.
2. If branch publishing is unavailable, download the `changelog` artifact from the completed run, replace `CHANGELOG.md` on a fresh branch based on `main`, review the diff and open a PR manually.
3. Review the generated titles and context, ensure CI passes and merge through the usual process. Do not give the bot bypass or PR-approval permissions.

The `automation/changelog` branch is reserved for generated changes: do not edit it by hand. New runs may replace its bot-only commits with a fresh snapshot of `main`; the workflow refuses to replace non-bot or non-changelog commits and uses a push lease to protect concurrent edits. Download the artifact instead if a branch contains manual work. No step pushes to `main` or creates, approves or merges a PR.

## Country contributions: the evidence rule

Anything stating a fact about a country (an ID format, a regulator rule, a provider's API) **must link a source**, ideally the official issuer, regulator or provider documentation. Unsourced claims won't be merged as facts. If evidence is missing or sources disagree, record the uncertainty explicitly as an open question rather than presenting it as a verified rule.

## Country status changes

Before proposing a milestone change, follow the [country status and Spec done policy](MAINTAINERS.md#country-status-and-specification-completion). Open a focused PR with the applicable checklist and evidence in its description, link existing tracking issues, and request review from the relevant country lead or responsible maintainer. Use the normal review and merge process; a merged research PR alone does not change a country's status.

## Country provider research

Update `countries/<code>/providers.md` for the affected country instead of adding provider tables to `docs/providers.md`. The [provider index](docs/providers.md) links to the country files; update it only when adding an approved country or when its baseline status changes.

When opening a PR, update the relevant country README summary if it changes, and request review from the affected country lead. Keep country-specific PRs focused on one country where practical. Shared provider research may touch multiple country files; request review from every affected country lead. The existing country CODEOWNERS rules apply to these paths.

For an approved new country, create its `countries/<code>/providers.md` using:

```markdown
# <Country> (`<code>`)

## <Country> KYC / ID verification providers

## <Country> Payment / payout providers

## <Country> Notes

## <Country> Open questions
```

Use the same two-letter code as the country folder. Include official sources, supported IDs or rails, sandbox and signup requirements, solo-developer eligibility and unresolved gaps. Do not repeat factual tables in the index.

## Data and secrets: hard rules

These get a PR closed immediately:

- ❌ Real ID numbers, BVNs, bank account numbers, phone numbers, names, faces or documents, **including your own**
- ❌ API keys, tokens or passwords
- ✅ Use obviously fake values (e.g. `00000000000`) or generated test data that passes format checks but belongs to no one

A check runs on every PR and fails on likely API keys, phone numbers and any run of 9 to 19 digits. All-same (`00000000000`) and counting (`12345678901`) digits pass. For any other fake value, add it to `.github/guard-allowlist.txt` in the same PR, so a reviewer sees it. Run the check yourself with `python3 .github/scripts/repo_guards.py`. It can't catch everything, such as names, photos or shorter ID numbers, so check your own work too.

If you accidentally commit something sensitive, tell a maintainer **privately** right away. Deleting it in a new commit is not enough, because it stays in git history.

## Issues

- **Bug?** Use the Bug report form.
- **New country?** Use the [New country / ID type form](../../issues/new/choose) or start a [Discussion](../../discussions). Check for an existing request first. Maintainers link both locations and follow the [new-country decision process](MAINTAINERS.md#new-country-requests) before approving roadmap expansion.
- **New ID type or payment rail for an existing country?** Use the New country / ID type form.
- **Provider integration?** Use the Provider request form.
- **General idea or question?** Use [Discussions](../../discussions) instead.

## Labels you'll see

| Label | Meaning |
|---|---|
| `good first issue` | Small and well-scoped, great for your first PR |
| `help wanted` | Maintainers would love someone to pick this up |
| `country:ng` / `ke` / `za` / `bw` / `ug` / `gh` | Which country it touches |
| `area:kyc` / `area:payments` / `area:compliance` | Which part of the project |
| `needs-source` | A claim is missing an official source |
| `blocked` | Waiting on a decision or another issue |

## Becoming a maintainer

Consistent, good-quality contributions over time (reviews count as much as code) get you invited to a country team with Write access. Maintainers are listed in [MAINTAINERS.md](MAINTAINERS.md).

## Code of Conduct

By taking part you agree to our [Code of Conduct](CODE_OF_CONDUCT.md).

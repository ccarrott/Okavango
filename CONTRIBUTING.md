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

## Review and merge rules

- `main` is protected: nothing lands without a PR and **1 approving review**.
- `CODEOWNERS` automatically requests reviews from the right country team.
- We **commit-and-merge**, so your PR is traceable and intact.
- Reviewers aim to respond within **3 days**. Ping in the PR if it has been longer.
- Be kind in reviews. Critique the code, not the person.

## Country contributions: the evidence rule

Anything stating a fact about a country (an ID format, a regulator rule, a provider's API) **must link a source**, ideally the official issuer, regulator or provider documentation. Unsourced claims won't be merged. If sources disagree, say so in the PR.

## Adding a country to `docs/providers.md`

Add the new country at the end of the file, using the headings below. Put the country's name in every heading, because the Markdown check fails if two headings in a file are the same.

```markdown
## <Country> (`<code>`)

### <Country> KYC / ID verification providers

### <Country> Payment / payout providers

### <Country> Notes

### <Country> Open questions
```

Replace `<Country>` with the country's name and `<code>` with its two-letter code, the same one used for its folder in `countries/`.

## Data and secrets: hard rules

These get a PR closed immediately:

- ❌ Real ID numbers, BVNs, bank account numbers, phone numbers, names, faces or documents, **including your own**
- ❌ API keys, tokens or passwords
- ✅ Use obviously fake values (e.g. `00000000000`) or generated test data that passes format checks but belongs to no one

A check runs on every PR and fails on likely API keys, phone numbers and any run of 9 to 19 digits. All-same (`00000000000`) and counting (`12345678901`) digits pass. For any other fake value, add it to `.github/guard-allowlist.txt` in the same PR, so a reviewer sees it. Run the check yourself with `python3 .github/scripts/repo_guards.py`. It can't catch everything, such as names, photos or shorter ID numbers, so check your own work too.

If you accidentally commit something sensitive, tell a maintainer **privately** right away. Deleting it in a new commit is not enough, because it stays in git history.

## Issues

- **Bug?** Use the Bug report form.
- **New country or ID type?** Use the New country / ID type form.
- **Provider integration?** Use the Provider request form.
- **Idea or question?** Use [Discussions](../../discussions) instead.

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

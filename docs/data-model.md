# Data model: one shape for every identity check

> **Status: first version, for [issue #14](https://github.com/okavang0/Okavango/issues/14). It can still change.** Nobody had answered the questions in [Discussion 66](https://github.com/okavang0/Okavango/discussions/66) by 2026-12-29, so they are listed under [Still open](#still-open). Providers' docs were checked again that day. All examples are made up.

An app sends one kind of request and gets one kind of answer, whichever country or provider is underneath.

It works the same whoever runs Okavango, which is still open in [#62](https://github.com/okavang0/Okavango/issues/62).

## The four rules

1. **"We couldn't check" never looks like "this person failed".** Otherwise a server being down turns people away.
2. **Every ID detail the app sends gets its own answer.** Nothing is skipped in silence.
3. **The overall status is worked out from those answers,** by one rule that is the same for every provider.
4. **We return answers about data, never the data.**

## Request

```json
{
  "country": "ZA",
  "id_type": "national_id",
  "id_number": "0000000000000",
  "reference": "customer-1",
  "legal_reason": "consent",
  "consent": {
    "given_at": "2026-12-23T09:58:00Z",
    "notice_language": "en",
    "notice_url": "https://example.com/privacy"
  },
  "given_names": "Example",
  "last_name": "Person",
  "date_of_birth": "2000-01-01"
}
```

| Field | Needed? | Notes |
|---|---|---|
| `country` | Yes | Two capital letters |
| `id_type` | Yes | A name from that country's list. #15 adds the address that returns the list |
| `id_number` | Yes | Text, never a number, so zeros at the start survive |
| `reference` | Yes | The app's own name for this check, up to 100 characters. Refused if it contains the ID number. Don't use an email address or phone number, because it comes back in the result |
| `legal_reason` | Yes | Why the app may do this check. See [below](#legal-reason) |
| `consent` | If the legal reason is `consent`, or the provider demands it | All three parts: when it was given, and the language and web address of the notice shown |
| `given_names`, `last_name` | Some providers need them | Send both or neither. They get one answer, `name` |
| `date_of_birth` | Some providers need it | Year, month, day, as above |
| `email`, `phone` | Some providers need one | Contact details, not ID details. They are passed on, not checked, so they get no answer |

**Selfies are not in the first version.** We store nothing, so a "selfie reference" would have nothing to point to. The result already has room for `face`, `fingerprint` and `liveness`, so they can be added later.

### Bad requests

A bad request gets HTTP 400 and never reaches a provider. The error names the field and never repeats what was in it:

```json
{ "error": "invalid_field", "field": "date_of_birth" }
```

| `error` | Meaning |
|---|---|
| `missing_field` | The field is needed, by us or by this provider |
| `invalid_field` | The wrong format, or a country or ID type we don't cover |
| `consent_required` | This provider only works with consent, and none was sent |
| `invalid_receipt` | The receipt is damaged or too old |

A finished check always gets HTTP 200, even when its status is `error`. The request worked; the check didn't.

## Result

```json
{
  "reference": "customer-1",
  "status": "partial",
  "checks": {
    "record": { "outcome": "pass" },
    "name": { "outcome": "fail", "reason": "mismatch" },
    "date_of_birth": { "outcome": "pass" }
  },
  "warnings": [],
  "provider": "example-provider",
  "checked_at": "2026-12-23T10:00:00Z"
}
```

`checks` always has `record`, plus one entry for each ID detail sent. Something that wasn't sent isn't listed. `provider` is a short name from our list, and `checked_at` is in UTC.

### Checks: what was really checked

This is the "level of verification". It is a list, not a number, because checks don't stack neatly: an ID number can be real while the register has no photo to compare.

| Check | A `pass` means | It does not mean |
|---|---|---|
| `record` | The register has this ID, and nothing says it can't be used | That the person using it is the owner |
| `name`, `date_of_birth` | It matches the record | That the person using it is the owner |
| `face`, `fingerprint` | It matches the one on the record | That it was taken live |
| `liveness` | A live person was in front of the camera | Who they are |

A correct format is not on the list. It only means the number is well formed.

### Outcomes

| Outcome | Meaning | `reason` |
|---|---|---|
| `pass` | Checked, and it matches | None |
| `unsure` | Checked, but the answer isn't a clear yes or no | Always |
| `fail` | Checked, and it doesn't match or can't be used | Always |
| `not_checked` | No answer. It says nothing about the person | Always |

### Status

`pending` means the answer comes later, so there are no checks yet. See [late results](#late-results). For a finished check, read this table from the top. The first line that fits is the status.

| `status` | When | What the app does |
|---|---|---|
| `not_verified` | `record`, `face`, `fingerprint` or `liveness` failed, or every detail sent was checked and wrong | Don't continue. Show the person how to fix a mistake |
| `verified` | Everything passed, and there are no warnings | Continue, if these checks are enough for you |
| `partial` | Some answers, but not enough for a yes or a no, or there is a warning | Don't continue yet. The reasons and warnings say what is needed |
| `error` | No check gave an answer | Never refuse someone for this. The reasons say what to do |

One wrong detail gives `partial`, because names are often spelled differently or change. If the other detail couldn't be checked, it is still `partial`: a missing answer must never tip the result into a refusal.

**`verified` doesn't mean "legally enough".** Our [Ghana page](https://github.com/okavang0/Okavango/blob/main/countries/gh/README.md#4-compliance) says a Ghana Card check must be a biometric match since 9 June 2026. A result without `face` or `fingerprint` can't meet that, even when it says `verified`.

### Reasons

| With `fail` | On | Meaning | What the app can do |
|---|---|---|---|
| `not_found` | `record` | The register has no such ID | Ask the person to check the number |
| `not_found_or_mismatch` | `record` | No match, and the provider doesn't say why | Ask them to check the number and the details |
| `deceased` | `record` | The register says the holder has died | Stop |
| `blocked` | `record` | The issuer suspended or restricted the ID | Send them to the issuer |
| `out_of_date` | `record` | The document has expired or been replaced | Ask for the newest one |
| `mismatch` | Details, face, fingerprint | It differs from the record | Let them correct a detail |
| `not_live` | `liveness` | A photo of a photo, a screen or a mask | Stop, or let a person look |

| With `unsure` | Meaning | What the app can do |
|---|---|---|
| `close` | Nearly the same, such as a spelling difference | A person looks |
| `inconclusive` | The register answered, but couldn't decide | A person looks, or try with more details |

| With `not_checked` | Meaning | What the app can do |
|---|---|---|
| `source_unavailable` | The register was down | Try again later |
| `provider_error` | The provider had a fault, or was too busy | Try again later, then report it |
| `input_unusable` | For example, a blurry photo | Send a better one |
| `no_reference` | The register holds nothing to compare with | Use another kind of check |
| `not_supported` | This provider can't check it | Use another provider |
| `not_reached` | An earlier check already decided it | Read that check's reason |
| `recently_checked` | The provider won't repeat a recent check | Use the earlier result |
| `withheld` | The provider didn't say | Read the other reasons and warnings |
| `provider_account` | A problem with the provider account, such as an empty wallet | Whoever owns the account fixes it |
| `unknown_answer` | The provider said something we don't know | Report it. The adapter needs fixing |

New reasons and warnings may be added later. New outcomes may not. An app that meets an unknown reason can still rely on the outcome.

### Warnings

A warning is something the provider flagged that isn't an answer to any check. It stops `verified`, but never causes `not_verified`.

| Warning | Meaning | What the app can do |
|---|---|---|
| `risk_medium`, `risk_high` | The provider's own fraud score | A person looks |
| `under_18` | The provider held the answer back because the person is a child | Follow the rules for children |
| `blocked_by_provider` | The provider has locked this person out | Ask the provider why |

Smile ID shows why they are separate: it uses one word, [`block`](https://docs.usesmileid.com/products/onboarding-without-biometrics/enhanced-kyc.md), for "no such ID", "high risk" and "under 18".

## When something goes wrong

The register was down:

```json
{
  "reference": "customer-2",
  "status": "error",
  "checks": { "record": { "outcome": "not_checked", "reason": "source_unavailable" } },
  "warnings": [],
  "provider": "example-provider",
  "checked_at": "2026-12-23T10:00:00Z"
}
```

The number is real, but the register has no photo:

```json
{
  "reference": "customer-3",
  "status": "partial",
  "checks": {
    "record": { "outcome": "pass" },
    "face": { "outcome": "not_checked", "reason": "no_reference" }
  },
  "warnings": [],
  "provider": "example-provider",
  "checked_at": "2026-12-23T10:00:00Z"
}
```

## Late results

Some providers answer later, by webhook. The app then gets HTTP 202 and:

```json
{ "reference": "customer-1", "status": "pending", "receipt": "sealed-text" }
```

- The final result has the shape above, and arrives in a signed webhook.
- If the app misses it, it sends the receipt and asks again. The design is in [Storing nothing while waiting for a result](https://github.com/okavang0/Okavango/blob/main/docs/technology-stack.md#storing-nothing-while-waiting-for-a-result).
- `pending` becomes a final status once. The same result can arrive twice, with the same `webhook-id`.
- **A limit:** for late results, Okavango can't compare a name itself, because it kept nothing to compare. If the provider doesn't compare it, the answer is `not_checked` with `not_supported`. In Smile ID's sandbox, asking for a result later returned the status without any personal details.

## Legal reason

| Value | ZA | NG | KE | GH | UG | BW |
|---|---|---|---|---|---|---|
| `consent` | Yes | Yes | Yes | Yes | Yes | Yes |
| `contract` | Yes | Yes | Yes | Yes | Yes | Yes |
| `legal_obligation` | Yes | Yes | Yes | Yes | Yes | Yes |
| `public_duty`, mainly for public bodies | Yes | Yes | Yes | Yes | Yes | Yes |
| `protects_person` | Their legitimate interest | Vital interests | Vital interests | Their legitimate interest | Not listed | Vital interests |
| `legitimate_interest` of the app or a third party | Yes | Yes | Yes | Yes | Not listed | Yes |

`protects_person` covers two different tests. South Africa and Ghana allow protecting a *legitimate* interest of the person. Nigeria, Kenya and Botswana ask for a *vital* interest, which is narrower.

Sources: [ZA](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) (s11), [NG](https://ndpc.gov.ng/wp-content/uploads/2024/03/Nigeria_Data_Protection_Act_2023.pdf) (s25), [KE](https://odpc.go.ke/wp-content/uploads/2024/02/TheDataProtectionAct__No24of2019.pdf) (s30), [GH](https://dpc.gov.gh/documents/9/Data-Protection-Act-2012-Act-843.pdf) (s20) and [UG](https://library.health.go.ug/file-download/download/public/1274) (s7). Botswana (s26) was read in [an unofficial copy](https://www.dpo-india.com/Resources/privacy_laws_in_africa_nations/Botswana's-Data-Protection-Act,2024.pdf). Each ground has conditions, and face or fingerprint data can need more. This is not legal advice.

- The app states its reason. Okavango passes it on and doesn't judge it.
- **Okavango never fills in consent for the app.** Smile ID's sandbox refuses a check without `consent.granted: true`. If the app's reason is something else and it has no consent, the answer is HTTP 400 with `consent_required`, or another provider.

## What we never return or log

- The ID number, name, date of birth, address, phone number, photo or fingerprint
- The provider's raw answer
- Request bodies, and web addresses we call, because [Dojah's South African lookup](https://docs.dojah.io/api-reference/individual-verification/south-africa/national-id) puts the ID number in the address

When a provider sends the person's record instead of an answer, the adapter compares it in memory and throws it away. The name comparison rules need their own issue.

## Rules for adapters

- **HTTP 200 is not a pass.** [Didit](https://docs.didit.me/api-reference/database-validation/south-africa/national-id) answers 200 when nobody was found. Dojah's South African record has a separate `living_status`. Its page only shows `ALIVE`, so treat any other value as `unknown_answer` until Dojah lists them.
- **If there is no record, the name is `not_checked`, not `fail`.** Didit marks it `no_match`, though there was nothing to compare.
- **Keep the provider's codes in a data file,** with one line for each code. An unknown code becomes `unknown_answer`, never a pass or a fail.

## How this was tested

- We put every answer listed on five providers' pages into this shape: Smile ID, Didit, Dojah (South Africa), Prembly and Youverify, 55 in all. We left out two that only concern how Smile ID handles selfies. No two answers that need different actions look the same. Which action each one needs is our reading.
- The status rule was run on every mix of answers. Losing an answer never turned a result into `verified` or `not_verified`.
- **Not tested:** real provider responses, apart from Smile ID's sandbox. The late-result rules come from the earlier design and are not part of these tests.

## Still open

This is what the first version does until the group decides otherwise. Answer in [Discussion 66](https://github.com/okavang0/Okavango/discussions/66).

| Question | This version |
|---|---|
| The name doesn't match, but the date of birth does | `partial`, because names are often spelled differently |
| The provider says "high risk" | A warning and `partial`. It is the provider's opinion, not a fact from the register |
| Do the legal reasons fit each country's law? | The [table above](#legal-reason). The other five country leads have not confirmed their columns yet |
| The provider demands consent, but the app has another legal reason | Refused with `consent_required` |
| Should the app be told that the holder has died? | Yes, as `deceased`. It helps stop fraud, but it is sensitive |
| Selfies | Left out. So a Ghana Card check can't meet the biometric rule yet |
| What does a country need that this can't express? | Not known |

## Where the ideas come from

| Idea | Learned from |
|---|---|
| "Failed" and "couldn't check" are different answers | Email's [SPF](https://www.rfc-editor.org/rfc/rfc7208.html#section-2.6), which separates `fail` from `temperror`. Europe's [payee check](https://www.europeanpaymentscouncil.eu/sites/default/files/kb/file/2026-05/EPC103-24%20v1.1.1%20VOP%20API%20Specifications.pdf), which has "Verification Check Not Possible" |
| Three different answers for "wrong", "nothing on file" and "couldn't compare" | [MOSIP](https://github.com/mosip/id-authentication), open-source software for national IDs |
| One answer for each detail sent, without returning the data | [CAMARA KYC Match](https://github.com/camaraproject/KnowYourCustomerMatch), an open telecoms standard |
| A list of checks instead of one level | [RFC 8485](https://www.rfc-editor.org/rfc/rfc8485.html): one number "can't express many real-world situations" |
| Provider codes in a data table | [Hyperswitch](https://api-reference.hyperswitch.io/v1/gsm/gsm--create), open-source payments software |

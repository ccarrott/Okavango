# Uganda (`ug`)

> **Status:** 🔴 not started · 🟡 **researching** · 🟢 spec done · ✅ validators + adapters shipped
> **Lead:** @coleRodneyMigisha

Every fact on this page needs a source link. Unsourced lines get the `needs-source` label.

Sources were checked on 2026-12-22. A ‡ marks a claim we read only in a search engine's summary of the page, because the page itself would not load or was not opened. Check those before you build on them.

## 1. ID types

| ID type | Issuer | Format (length, characters) | Checksum? | Source |
|---|---|---|---|---|
| National Identification Number (NIN), citizens | National Identification and Registration Authority (NIRA) | NIRA decides the form; the law does not set it. 14 letters and digits (`^[A-Z0-9]{14}$`, any case) in a provider's rule and [contributor reports](#shapes-reported-by-contributors). No official source for the length | Not found | [Act section 68][ropa], [regulation 18(2)][ropa-regs], [Smile ID][smile-ug] |
| National ID card (card number, separate from the NIN) | NIRA | 9 digits ‡, though one [contributor report](#shapes-reported-by-contributors) differs. No official source for the length. Card valid for ten years | Not found | [Regulations 18 and 19, and forms][ropa-regs], [Trinsic][trinsic] |
| Alien identification number and card | NIRA | NIRA decides the form. Length not found | Not found | [Act sections 72 and 73][ropa], [regulation 18(2)][ropa-regs] |
| Refugee identification document (carries an identity number) | Commissioner for Refugees | Not found in the regulations. 12 digits, the first three for location ‡ (2018 report) | Not found | [Refugees Regulations, 2010, regulation 42][ref-regs], [World Bank ID4D][id4d] |
| Passport (each has a serial number) | Passport Control Officer, for the citizenship and immigration board | No official source. See [contributor reports](#shapes-reported-by-contributors) | Not found | [Citizenship and Immigration Control Act, section 40][ucic], [Passport Regulations, 2004, regulation 10][pass-regs] |
| Driving licence (formerly "driving permit") | Ministry of Works and Transport | No official source. See [contributor reports](#shapes-reported-by-contributors) | Not found | [2023 amendment regulations][licence-regs] |
| Tax Identification Number (TIN) | Uganda Revenue Authority (URA) | 10 digits | Not found | [URA][tin] |
| Voter number | Electoral Commission | Not found. No official source read | Not found | [Dojah voter lookup][dojah-voter] |

**Do not validate the NIN beyond its length and characters.** A [community library][nin-lib] ‡ describes two letters (`CM` or `CF` for citizens), eight digits, then four letters or digits. Two of the five NINs reported below have a letter where it expects the eighth digit. No official source sets a layout, and the regulations leave the form to NIRA.

**A softer check for citizens: `^C[MF][0-9A-Z]{12}$`.** This pattern, from the test-data site [Global IDs][globalids], means `CM` or `CF`, then twelve letters or digits, after removing spaces and changing to capitals. It fits all five NIN shapes below, and all six contributors reported one of those two prefixes. Use it to **warn, not to reject**:

- It is not official. The site rates its own data "best-effort", and we found no mention of Uganda in the Wikipedia article it cites (checked 2026-12-25).
- Other first letters exist. The [World Bank][id4d] (2018) says `C` is for citizens and `A` for aliens, meaning legal foreign residents. A specimen card on the [Uganda Mission in Geneva's page][geneva-id] starts with `DM`. Rejecting these would lock people out.
- It refuses the all-zero test NIN that Smile ID and Trinsic publish.

**What the specimen cards show.** The Geneva page has pictures of sample cards, but no written format rule. One has a 14-character NIN, shape `LL99999999999L`, and what looks like a 9-digit card number. The other shows plain counting digits, 13 for the NIN and 10 for the card number, which look like placeholders. Treat both as illustrations, not rules (checked 2026-12-25).

Do not use Global IDs' generated NINs as test data: the site says they are "not collision-guaranteed", so one could belong to a real person.

### Shapes reported by contributors

Six people described their own documents on 22 December 2026 through an anonymous form that accepts only `L` (letter) and `9` (digit), so no real number was collected. **This is self-reported and not official.** Six answers cannot establish a format, and nobody checked them against the documents. Five national ID cards were issued before 2025 and one in 2025 or later.

| Item | Reports |
|---|---|
| NIN (5 answers) | All 14 characters: `LL99999999LLLL`, `LL9999999L9LLL`, `LL99999999L9LL`, `LL9999999L9L9L`, `LL999999999LLL` (one each) |
| NIN starts with `CM` or `CF` (6 answers) | 6 yes |
| Two digits after those letters match the birth year (6 answers) | 5 yes, 1 no |
| Card number (6 answers) | `999999999` (3); `LL999999999` (1, the card from 2025 or later). Two answers look like mistakes: `LLLL`, and a 14-character shape that resembles a NIN |
| Card expires ten years after issue (6 answers) | 5 yes, 1 no |
| Passport number (3 answers) | `L99999999` (2), `L9999999` (1) |
| Driving licence number (1 answer) | `999999999` |

**When a number is required.** Government and public service providers must ask for a NIN, alien identification number or the matching card. The [Act, section 66][ropa], names bank accounts, insurance, consumer credit and financial services among those services.

## 2. Verification providers

The full comparison, with sandbox access, sign-up needs and payment providers, is in [Uganda provider research](providers.md). In alphabetical order. A listing is not a recommendation.

| Kind of check | What it shows | Providers that document it for Uganda |
|---|---|---|
| Registry: details compared with an authority's records | The record exists and matches | Dojah (NIN, voter, telco), Laboremus (NIN), NIRA itself, Smile ID (NIN, phone number), Trinsic (NIN) |
| Document: a photo of the ID is read and tested | The document looks genuine. Not that a record exists | Didit (includes the refugee card), Laboremus, Smile ID (says it includes refugee IDs), Youverify |
| Format: length and characters | Nothing about the person | None needed. See [ID types](#1-id-types) |

Prembly also lists a Ugandan national ID check, but not which kind.

**NIRA access changed in 2026** ‡. News reports say a new Partner Management System is live and that a NIN may now need the customer's fingerprint or iris with it. This could affect every provider that checks a NIN by text alone. [Details and sources](providers.md#nira-access-changed-in-2026).

**Refugee IDs.** We found document checks, but no registry check. [Details](providers.md#refugee-ids).

**Fees.** NIRA's [summary of the 2024 fee amendment][nira-fees] lists, for bulk access or bulk use of the register, a range "starting with 45 Shs to Ug. Shs. 100 for verification" and UGX 500 "for each record in respect of an individual". Confirm the current price with NIRA.

**Test data.** Dojah's [NIN example][dojah-nin] is 13 characters long, so it fails Smile ID's 14-character rule. Do not copy it into a fixture.

## 3. Payment rails

| Rail (bank transfer, mobile money, card…) | Operator | Cross-border? | Docs |
|---|---|---|---|
| UNISS: real-time gross settlement, which also settles the other systems | Bank of Uganda | Links to EAPS and REPSS | [Oversight framework][bou-frame], [UNCDF assessment][uncdf] |
| Automated clearing house: EFT credits and debits, and cheques, in UGX, USD, EUR, GBP and KES | Bank of Uganda | Not found | [Oversight framework][bou-frame], [UNCDF assessment][uncdf] |
| Mobile money (MTN, Airtel and others), issued by licensed e-money issuers | Licensed operators | Needs separate approval | [Oversight framework][bou-frame], [MTN developer portal][momo], [Airtel developer portal][airtel] |
| East African Payment System (EAPS): links the settlement systems of East African Community countries | Central banks | Yes | [UNCDF assessment][uncdf] |
| REPSS: settlement among COMESA countries | COMESA | Yes | [UNCDF assessment][uncdf] |
| PAPSS: payments in African currencies. KCB Bank Uganda added it on 16 December 2026 | PAPSS, through member banks | Yes | [Ecofin][papss] |

**Cheque limit is falling.** From 1 January 2027 the largest interbank shilling cheque drops from UGX 10 million to UGX 5 million ([report][switch], [Bank of Uganda questions and answers][cheque] ‡).

**No national switch yet.** The Bank of Uganda's planned National Payment Switch, meant to connect banks and mobile money, is long delayed ([CEO East Africa][switch]). Do not assume bank-to-wallet transfers interoperate.

**Licensing.** Nobody may offer a payment service without a Bank of Uganda licence (National Payment Systems Act, section 6, quoted in the [oversight framework][bou-frame]). A licensed provider needs explicit approval to add cross-border transfers.

## 4. Compliance

This is a sourced overview, not legal advice. Numbers are from the [Data Protection and Privacy Act, 2019][dppa] unless marked "regulation" ([Data Protection and Privacy Regulations, 2021][dpr]), AMLA (the Anti-Money Laundering Act, 2013, as replaced by the [2017 amendment][aml-2017]) or AML regulation (the [2023 amendment regulations][aml-regs-2023]). The copies linked are not all on official sites.

### Law and regulators

- **Data protection law:** Data Protection and Privacy Act, 2019, and the [2021 regulations][dpr] (S.I. No. 21 of 2021).
- **Data protection regulator:** the Personal Data Protection Office, under the National Information Technology Authority ‡ ([overview][dlapiper]).
- **Anti-money laundering:** the Financial Intelligence Authority ([AMLA][aml-2017]).
- **Payments:** the Bank of Uganda licenses payment service providers ([oversight framework][bou-frame]).
- **Registration:** anyone collecting or processing personal data goes on the data protection register (section 29). A registration lasts twelve months; apply to renew at least three months before it ends (regulations 20 and 23).
- **Data protection officer:** required where processing means large-scale regular monitoring, or the core activity is special personal data (regulation 47(2)).

### Consent and lawful grounds for checking identity

- Get prior consent (section 7(1)), unless an exception applies (section 7(2)). Exceptions include collection authorised or required by law, a legal obligation and a contract with the person.
- **Financial information is special personal data**, with health, sexual life, religious or philosophical beliefs and political opinions. Collecting it is prohibited unless an exception applies (section 9).
- A child's data needs a parent's or guardian's consent, unless the law requires it or it is for research or statistics (section 8).

### Identity checks under anti-money laundering rules

These bind "accountable persons" as AMLA defines them.

- No anonymous accounts or accounts in fictitious names (AMLA section 6).
- Identify and verify the customer from reliable, independent sources when opening a relationship, making a one-off transaction (including a wire transfer), suspecting money laundering or terrorist financing, or doubting earlier data (AML regulation 18(1) and (2)).
- Verify the customer and beneficial owner before or during the relationship or one-off transaction (AML regulation 18(3)). AMLA section 6 allows later verification on stated conditions.
- Keep checking: monitor transactions and keep due diligence data current (AML regulation 18(2)).
- **Capture fingerprints** of all persons for identification and verification (AML regulation 19(6)).

### Retention and deletion

- Keep personal data no longer than necessary, unless the law, a lawful purpose, a contract or the person's consent allows it (section 18).
- **Accountable persons keep records for at least ten years**, counted from when the identity evidence was obtained, the date of a transaction or correspondence, or the end of the relationship, whichever is later (AMLA section 7).
- A person may ask you to correct or delete data, including data you no longer have authority to keep. Answer within seven days (regulation 29).
- Retention periods for other sectors, such as payments or telecoms, were not checked.

### Sending data abroad

- Before processing or storing data outside Uganda, show the Office that the country protects it at least as well as the Act does, **or** that the person consented (section 19, regulation 30(1)).
- No further transfer to a third country without the person's express consent (regulation 30(2)).
- **The regulations are not consistent.** Regulation 30 says "or". The undertaking that regulation 16(3) requires with a registration application says adequate protection **and** consent. Ask the Office, or meet both.

### Breaches

Notify the Office immediately, using Form 7 (section 23, regulation 33). The Office decides whether you must tell the people affected (section 23).

## 5. Open questions

- What are the official length and characters of the NIN, alien identification number and card number? Does any have a check digit?
- Did the card number change on cards issued from 2025? Do older and newer passports differ in length?
- What are the formats of passport, driving licence, refugee ID and voter numbers?
- Who issues driving licences day to day, and is there an official page for the licence number?
- Can a refugee ID be checked against the issuer's records? We found [document checks only](providers.md#refugee-ids).
- What are the current NIRA prices and onboarding terms for a private company, and is a fingerprint or iris now [required](providers.md#nira-access-changed-in-2026)?
- Does sending data abroad need adequacy and consent, or either one? Regulation 30 and the registration undertaking differ.
- Section numbers here follow the Acts as passed. Do the 2023 revised editions renumber them?
- Has the Data Protection and Privacy Act been amended since 2019? The Anti-Money Laundering Act was also amended [in 2022][aml-2022], in sections this page does not use.
- What retention rules apply to payment providers and telecoms?
- Which Ugandan banks and wallets can send and receive through PAPSS?
- What are the mobile money transaction limits?

[smile-ug]: https://docs.usesmileid.com/id-coverage/verify-with-id-number/uganda
[trinsic]: https://docs.trinsic.id/docs/uganda-nid-match-2
[geneva-id]: https://geneva.mofa.go.ug/consular/national-id
[globalids]: https://globalids.dev/ug/nin/
[nin-lib]: https://docs.rs/uganda-national-identification-number/latest/uganda_national_identification_number/
[id4d]: https://documents1.worldbank.org/curated/en/921761542144309171/pdf/132011-REVISED-PUBLIC-ID4D-Uganda-Diagnostic-12282018.pdf
[ucic]: https://www.ngobureau.go.ug/sites/default/files/laws_regulations/2020/12/The%20Uganda%20Citizenship%20and%20Immigration%20Act.pdf
[pass-regs]: https://demo.immigration.go.ug/sites/default/files/2021-06/Passport-Regulations-2004.pdf
[ropa]: https://bills.parliament.ug/attachments/Laws%20of%20Uganda%20(Acts)%20-%20THE%20REGISTRATION%20OF%20PERSONS%20ACT,%202015.pdf
[ropa-regs]: https://www.nira.go.ug/media/2022/08/Registration-of-Persons-SI-2015.pdf
[ref-regs]: https://www.ecoi.net/en/file/local/1237978/1930_1414507514_544e4f154.pdf
[licence-regs]: https://works.go.ug/wp-content/uploads/2026/04/Traffic-and-Road-Safety-Driving-Tests-and-Special-Provisions-for-Drivers-of-Public-Service-Vehicles-and-Goods-Vehicles-Amendment-Regulations-2023.pdf
[tin]: https://ura.go.ug/en/domestic-taxes/tin-application/tin-registration-individual/
[dojah-nin]: https://docs.dojah.io/api-reference/individual-verification/uganda/nin
[dojah-voter]: https://docs.dojah.io/api-reference/individual-verification/uganda/voter-id
[nira-fees]: https://www.nira.go.ug/media/2024/10/SUMMARY-OF-THE-REGISTRATION-OF-PERSONS-FEES.pdf
[bou-frame]: https://bou.or.ug/uploads/Revised_BOU_National_Payment_Systems_Oversight_Framework_2025_698b3e9745.pdf
[uncdf]: https://migrantmoney.uncdf.org/wp-content/uploads/2025/05/Uganda-Infrastructure-Assessment-Report_April2025.pdf
[momo]: https://momodeveloper.mtn.com/
[airtel]: https://developers.airtel.africa/
[papss]: https://www.ecofinagency.com/news-finances/1712-61955-africas-local-currency-payment-system-adds-kcb-in-uganda
[switch]: https://www.ceo.co.ug/bank-of-ugandas-vital-payments-switch-stuck-in-limbo-amid-lobbying-claims-and-competing-business-interests/
[cheque]: https://bou.or.ug/uploads/FA_Qs_Reduction_in_interbank_cheque_value_limits_4703e53fa3.pdf
[dppa]: https://library.health.go.ug/file-download/download/public/1274
[aml-2017]: https://bills.parliament.ug/attachments/ACT%20-%20THE%20ANTI%20MONEY%20LAUNDERING%20%28%20AMENDMENT%20%29%20ACT%2C2017.pdf
[dpr]: https://pmlawhub.com/wp-content/uploads/2025/12/Data-Protection-and-Privacy-Regulations-SI-No-21-of-2021-Uganda-1.pdf
[aml-regs-2023]: https://ugandabankers.org/wp-content/uploads/2024/01/Anti-Money-Laundering-Amendment-Regulations-2023.pdf
[aml-2022]: https://bills.parliament.ug/attachments/Anti-Money%20Laundering%20(Amendment)%20Act,%202022.pdf
[dlapiper]: https://www.dlapiperdataprotection.com/guide.pdf?c=UG

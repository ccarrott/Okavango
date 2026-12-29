# Ghana (`gh`)

> **Status:** 🔴 not started · 🟡 **researching** · 🟢 spec done · ✅ validators + adapters shipped
> **Lead:** @1realbzy

Every fact on this page needs a source link. Unsourced lines get the `needs-source` label.

Sources were checked on 2026-12-22.

## 1. ID types

| ID type | Issuer | Format (length, characters) | Checksum? | Source |
|---|---|---|---|---|
| Ghana Card PIN (personal identification number) | National Identification Authority (NIA) | 3-letter country code, 8 or 9 digits, checksum character, split by hyphens. For Ghanaians: `GHA-XXXXXXXXX-X` | Yes. The last character is a digit or a letter. The algorithm is not published | [OECD/GRA TIN note][oecd] |
| Non-Citizen Ghana Card PIN | NIA | Same structure. The country code shows the holder's nationality at first registration. The card says "NON-CITIZEN IDENTITY CARD" in red | Same as above | [OECD/GRA TIN note][oecd], [NIA FAQ][nia-faq] |
| TIN, individuals | Ghana Revenue Authority (GRA) | The Ghana Card PIN since 1 April 2021 | Same as the Ghana Card PIN | [OECD/GRA TIN note][oecd], [GRA Verify TIN][gra-tin] |
| TIN, organisations and some non-residents | GRA | 11 characters. A letter prefix (`P`, `C`, `G`, `Q` or `V`) then digits, e.g. `P00` for non-resident individuals | Not found | [OECD/GRA TIN note][oecd] |
| Passport | Ministry of Foreign Affairs and Regional Integration | Not found from the issuer. Provider docs use `G` plus 7 digits † | Not found | [Passport Office][passport] |
| Driver's licence | Driver and Vehicle Licensing Authority (DVLA) | Not found | Not found | [DVLA services][dvla] |
| Voter ID | Electoral Commission (EC) | Not found | Not found | [EC registration][ec] |
| SSNIT number | Social Security and National Insurance Trust (SSNIT) | Not found | Not found | [SSNIT][ssnit] |

† Only in provider docs ([Dojah][dojah-pass], [Youverify][yv-pass]). We found no Passport Office source for it.

**Ghana Card PIN notes**

- The PIN never changes, even if the holder changes nationality later ([OECD/GRA TIN note][oecd]).
- GRA's old 11-character TIN for individuals was replaced by the Ghana Card PIN ([OECD/GRA TIN note][oecd]).
- SSNIT asks new members to register with their Ghana Card number, and existing members to merge their SSNIT and Ghana Card numbers ([SSNIT][ssnit]).
- Children below 6 get a PIN linked to a parent's Ghana Card ([NIA FAQ][nia-faq]).

## 2. Verification providers

See [Ghana provider research](providers.md) for the detailed research workstream and its status.

| Provider | ID types covered | Sandbox? | Docs |
|---|---|---|---|
| | | | |

## 3. Payment rails

| Rail (bank transfer, mobile money, card…) | Operator | Cross-border? | Docs |
|---|---|---|---|
| | | | |

## 4. Compliance

This is a sourced overview, not legal advice. Section numbers are from the [Data Protection Act, 2012 (Act 843)][dpa] unless another law is named.

### Law and regulators

- **Data protection law:** [Data Protection Act, 2012 (Act 843)][dpa]. A draft [Data Protection Bill, 2025][bill] would replace it. Comments closed on 14 November 2025, and it is still under review.
- **Data protection regulator:** the [Data Protection Commission][dpc]. A data controller must register before processing personal data (s27, s53) and renew every two years (s50).
- **Anti-money laundering:** the Financial Intelligence Centre ([Anti-Money Laundering Act, 2020 (Act 1044)][aml]).
- **Payments:** the Bank of Ghana licenses payment service providers and e-money issuers ([Payment Systems and Services Act, 2019 (Act 987)][pss], s7, s21).

### Consent and lawful grounds for checking identity

- No processing of personal data without the data subject's prior consent, unless another ground applies. Grounds include a contract with the data subject, something authorised or required by law, a statutory duty, and a legitimate interest of the data subject, the controller or a third party (s20(1)).
- The data subject can object to processing (s20(2)). The [Commission][rights] says consent can be withdrawn at any time.
- Collect data directly from the data subject where possible (s21), and tell them why it is collected (s23).

### Identity checks for financial services

- The Ghana Card is the sole ID for financial transactions. All customers must be verified biometrically, and remote onboarding needs a liveness check. The notice took effect on 1 December 2025 ([BoG notice 2025/36][bog-gc]).
- Since 9 June 2026, a Ghana Card check must be a biometric match, on the card or against the NIA register. Visual checks, and copies or images of the card, are not allowed for verification ([L.I. 2523][li2523]).
- Foreign non-residents in Ghana for less than 90 days can use a passport for one-off remittances, deposits, withdrawals and card transactions, under the [2022 BoG guidance][bog-sgn]. The 2025 notice does not mention this exception.
- E-money accounts are Minimum, Medium or Enhanced KYC, plus merchant accounts. BoG sets the balance and transaction limits for each ([Act 987, s32 and schedules][pss]).

### Retention and deletion

- Do not keep personal data longer than needed for the purpose, unless the law, a lawful purpose, a contract or the person's consent allows it. After that, destroy, delete or de-identify it (s24).
- Accountable institutions keep customer and transaction records for at least five years. For customer records, counted from the end of the relationship; for transactions, from the transaction date ([Act 1044, s32(3)][aml]).
- E-money issuers keep e-money transaction records for at least six years ([Act 987, s34(4)][pss]). Records from running a payment system are kept for at least six years, even if another law says otherwise ([Act 987, s52][pss]).

### Sending data abroad

- Act 843 has no general rule on sending personal data out of Ghana. A registration application must name the countries the data may go to (s47(1)(g)).
- Data about foreign data subjects sent into Ghana for processing must follow the data protection law of the country it came from (s18(2)).

### Breaches

- If personal data may have been accessed by someone unauthorised, tell the Commission and the data subject as soon as reasonably practicable (s31).

## 5. Open questions

- What is the Ghana Card PIN checksum algorithm? No official source found.
- Is the middle part of the PIN 8 digits or 9? The OECD/GRA note says 8 or 9. Is the 8-digit form still issued?
- What are the official formats of passport, driver's licence, voter ID and SSNIT numbers?
- Has the draft Data Protection Bill, 2025 been passed?
- Can foreign non-residents still use a passport for one-off transactions, now that the Ghana Card is the sole ID?
- Does the draft Bill add rules on sending personal data out of Ghana?

[oecd]: https://www.oecd.org/tax/automatic-exchange/crs-implementation-and-assistance/tax-identification-numbers/Ghana-TIN.pdf
[nia-faq]: https://nia.gov.gh/faqs/
[gra-tin]: https://gra.gov.gh/online-tools/verify-tin/
[passport]: https://passport.mfa.gov.gh/required-documents
[dvla]: https://www.dvla.gov.gh/services
[ec]: https://ec.gov.gh/registration/
[ssnit]: https://www.ssnit.org.gh/become-a-member/
[dojah-pass]: https://docs.dojah.io/api-reference/individual-verification/ghana/passport
[yv-pass]: https://doc.youverify.co/api-reference/quickcheck/kyc--ghana/verify-international-passport
[dpa]: https://dpc.gov.gh/documents/9/Data-Protection-Act-2012-Act-843.pdf
[bill]: https://dpc.gov.gh/regulation/consultations/data-protection-bill-draft/
[dpc]: https://dpc.gov.gh/
[rights]: https://dpc.gov.gh/about/your-rights/
[aml]: https://www.fic.gov.gh/assets/publications/AML%20ACT%202020%20(ACT%201044).pdf
[pss]: https://repository.parliament.gh/bitstreams/d16e6a3c-293e-42a1-a5ee-4d3f3987b532/download
[bog-gc]: https://www.bog.gov.gh/wp-content/uploads/2025/11/NOTICE-NO.-BG-GOV-SEC-2025-36-NOTICE-Revised-Ghana-Card-for-Finantial-Transactions.pdf
[bog-sgn]: https://www.bog.gov.gh/wp-content/uploads/2022/07/SUPERVISORY-GUIDANCE-NOTE-ON-THE-USE-OF-THE-GHANA-CARD-05-07-2022-1.pdf
[li2523]: https://nia.gov.gh/wp-content/uploads/LI-2523-national-identity-register-amendment-regulations-2026.pdf

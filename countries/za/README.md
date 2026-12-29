# South Africa (`za`)

> **Status:** 🔴 not started · 🟡 **researching** · 🟢 spec done · ✅ validators + adapters shipped
> **Lead:** @ccarrott

Every fact on this page needs a source link. Unsourced lines get the `needs-source` label.

Sources were checked on 2026-12-21. The tax authority spec, passport zone, asylum file number, temporary certificate and section 4 were checked on 2026-12-22. PayInc's 2025 report no longer opened on its own site on 2026-12-23, so we link the Internet Archive's copy from 2026-05-19 and checked the text there. The providers in section 2, except Home Affairs, were checked on 2026-12-23.

## 1. ID types

| ID type | Issuer | Format (length, characters) | Checksum? | Source |
|---|---|---|---|---|
| Identity number, on the smart ID card and the green ID book | Department of Home Affairs | 13 digits, `YYMMDD SSSS C A Z` (see below) | Yes, Luhn | [Act 68 of 1997, s7][act], [regulation 3][reg3], [tax number note][oecd], [tax authority spec][sars-spec] |
| Refugee identity card or document | Department of Home Affairs | 13 digits. The Act says only "compiled in the prescribed manner"; the length is from the tax authority | Yes, the same check digit, says the tax authority ‡ | [Refugees Act 130 of 1998, s30][refugees], [tax authority spec][sars-spec] |
| Asylum seeker permit (section 22) | Department of Home Affairs | Has a file number. No official format found, so treat it as free text | Not found | [gov.za][asylum], [2020 regulations, Form 5][refugee-regs] |
| Passport | Department of Home Affairs | Starts with `A0` (tourist), `M0` (maxi) or `E0` (official) †. Full South African format not found. The machine-readable zone holds up to 9 letters and digits | In the machine-readable zone only: it has a check digit for the passport number | [Tax number note][oecd], [ICAO 9303 part 4][icao] |
| Temporary identity certificate | Department of Home Affairs | The prescribed form shows the holder's identity number. Counts as an identity card while valid, which is two months | Same as the identity number | [Act 68 of 1997, s16][act], [Annexure 8][tic-form], [Home Affairs][dha-id] |
| Driving licence card | Driving licence testing centres | Not found | Not found | [gov.za][licence] |
| Income tax reference number | South African Revenue Service | 10 digits, starting with 0, 1, 2, 3 or 9 | Yes, modulus 10: double digits 1, 3, 5, 7 and 9 | [Tax number note][oecd], [tax authority spec][sars-spec] |

† Only in South Africa's [tax number note][oecd], which the OECD publishes with the South African Revenue Service as its contact. We found no Home Affairs source for it.

‡ The [tax authority spec][sars-spec] requires an identity number for refugees, with 13 characters and a valid check digit. That is a rule for tax certificates. We found no Home Affairs source for it.

The links to regulation 3 and Annexure 8 go to a private reprint of the Identification Regulations, 1998. We found no official copy online.

**The 13 digits of an identity number** ([regulation 3][reg3], unless marked †)

| Digits | Meaning |
|---|---|
| 1–6 | Date of birth, `YYMMDD` |
| 7 | Gender. 0–4 is female, 5–9 is male. The [tax number note][oecd] gives the same split |
| 8–10 | Serial number |
| 11 | Citizenship. 0 = South African citizen, 1 = not a citizen. The tax number note reads 1 as permanent resident and adds 2 = refugee † |
| 12 | Normally 8, or 9 when a day's numbers run out |
| 13 | Check digit. The regulation calls it a "control figure" and the [tax number note][oecd] names the Luhn algorithm. The [tax authority spec][sars-spec] calls its steps a "modulus 13 check", but they give the same digit as Luhn |

**Don't reject an identity number on digits 11 or 12 alone.** The [tax authority spec][sars-spec] also has rules for identity numbers ending in 260–269 and 310–319, which don't fit the table above. They sit in a field for people who once held an asylum permit, so we read them as refugee numbers. The spec doesn't say that outright, and we found no second source.

**The green ID book is being phased out.** Home Affairs plans to stop making it by 31 March 2027 and to stop recognising it by 31 March 2028 ([statement, 4 December 2026][greenbook]).

## 2. Verification providers

Signup requirements, who can get a test key without a company, and payment providers are in [South Africa provider research](providers.md). In alphabetical order. A listing is not a recommendation.

| Provider | ID types covered | Sandbox? | Docs |
|---|---|---|---|
| Datanamix | Identity number, with or without the ID photo | Yes, free unless marked otherwise | [ID verification][datanamix], [sandbox][datanamix-sandbox] |
| Department of Home Affairs (population register) | Identity number | Not found | [Service][hanis], [fees][fees]: R10 per real-time check, R1 per field in batches, free for the state |
| Didit | Identity number, driving licence | Yes, not billed | [API][didit], [all checks][didit-countries], [sandbox][didit-sandbox] |
| Dojah | Identity number | Yes, free | [API][dojah], [sandbox][dojah-sandbox] |
| Incode | ID card, driving licence, passport | Yes, cost not stated | [API][incode], [sandbox address][incode-sandbox] |
| Kora | Identity number | Yes, test data only | [API][kora], [sandbox][kora-sandbox] |
| OmniCheck | Identity number, ID card or book, driving licence barcode | Not stated | [API][omnicheck], [ID checks][omnicheck-id] |
| Prembly (IdentityPass) | Identity number, phone number | Yes, never charged. Signup needs a company email | [Coverage][prembly], [sandbox][prembly-sandbox] |
| Smile ID | Identity number, refugee ID number, phone number. Documents: identity card and green book, driving licence, passport, residence permit, refugee ID, seaman's book | Yes, cost not stated | [ID numbers][smile], [documents][smile-documents], [sandbox][smile-sandbox] |
| Sumsub | Identity number | Yes, not billed. The free trial asks for company details | [Coverage][sumsub], [sandbox][sumsub-sandbox] |
| VerifyNow | Identity number, refugee or asylum file number, smart ID card and driving licence barcodes, passport | Yes, uses no credits | [API][verifynow] |
| Youverify | Identity number, phone number. Documents: ID card, driving licence, passport | Yes, never billed | [Coverage][youverify], [sandbox][youverify-sandbox] |

## 3. Payment rails

| Rail (bank transfer, mobile money, card…) | Operator | Cross-border? | Docs |
|---|---|---|---|
| PayShap: instant, low value. R3 000 limit at launch in March 2023, [R50 000 from October 2024][payinc-2025], [R5 million from March 2026][pasa-2025]. Banks set their own lower limits, for example [R50 000 at Standard Bank][payshap-sb] | PayInc | No, domestic ([Absa][payshap-absa]) | [Launch statement][payshap], [who runs what][psmb] |
| Real-time clearing (RTC), **being replaced by PayShap** (see below): within 60 seconds. Up to R5 million on weekdays until 16:00, except public holidays, and R250 000 at other times | PayInc | Not found | [PASA][credit] |
| EFT credit: in batches, same day to two days, up to R5 million | PayInc | No. Since 30 September 2024, payments to Eswatini, Lesotho and Namibia [count as cross-border][cma] too | [PASA][credit] |
| Debit orders: EFT debit, Registered Mandate, and DebiCheck, which the payer confirms with their bank | PayInc | No. An account in Eswatini, Lesotho or Namibia must be debited [from an account in that country][cma-pdf] | [PASA][debit] |
| Cards | Visa, Mastercard, UnionPay and PayInc clear them | Yes | [PASA][cards] |
| SAMOS: bank settlement, and payments above R5 million | South African Reserve Bank | No, domestic | [Reserve Bank][samos] |
| SADC-RTGS: settlement between banks in 16 SADC countries, including Botswana, in rand | South African Reserve Bank | Yes | [Reserve Bank][sadc] |
| TCIB (Transactions Cleared on an Immediate Basis): low-value payments between SADC countries. Countries connected and limits not confirmed | PayInc | Yes | [Reserve Bank report][nps-report] |

**RTC is ending.** PayInc has scheduled it to close in [March 2027][payinc-2025], and PASA says PayShap [will replace it][pasa-2025]. Check the date before you build on RTC.

**Neighbouring countries are moving to TCIB.** Low-value transfers between South Africa, Eswatini, Lesotho and Namibia must stop using SADC-RTGS by 31 March 2027 and use TCIB from 1 April 2027 ([Reserve Bank directive][cma-directive], [report][nps-report]). The Governor's newer plan, from [October 2026][sarb-tcib], is to move qualifying payments under R100 000 to TCIB by the end of April 2027. Check which date applies before you build.

**Who makes the rules changed in 2026.** The Payments Association of South Africa (PASA) lost its role as the payment system's management body. Its functions moved to the Reserve Bank and PayInc (formerly BankservAfrica), finishing on 2 September 2026 ([Reserve Bank][psmb]). Older guides may be out of date.

## 4. Compliance

This is a sourced overview, not legal advice. Section numbers are from [POPIA][popia], unless marked FICA.

- **Data protection law:** Protection of Personal Information Act 4 of 2013 (POPIA). Most of it applies from [1 July 2020][popia-dates]. Its regulations were [amended on 17 April 2025][popia-regs], so check the current version.
- **Regulator:** [Information Regulator][regulator], set up by [section 39 of POPIA][popia]
- **Consent requirements:** consent is only one of six lawful grounds (s11(1)). You need at least one:
  1. The person consents. Consent must be voluntary, specific and informed (s1), you must be able to prove it, and it can be withdrawn (s11(2)).
  2. It is needed for a contract with the person.
  3. The law requires it of you.
  4. It protects a legitimate interest of the person.
  5. A public body needs it for a public law duty.
  6. It is needed for your legitimate interests, or those of a third party who receives the data.

  People can object to grounds 4 to 6 on reasonable grounds, unless a law provides for the processing (s11(3)).
- **Data retention rules:** no longer than necessary, with some exceptions, then destroy, delete or de-identify (s14). Accountable institutions (see "Checking identity") must keep identity and transaction records longer (FICA [s22, s22A and s23][fica-2017]). They keep them for at least five years from:
  - the end of the business relationship, for client records
  - the date of the transaction, for transaction records
  - the date of the report, for anything reported to the Financial Intelligence Centre under s29
- **Retention may become seven years:** a [bill][fica-bill] changes all three periods from five years to seven. Parliament [sent it to the President on 9 December 2026][fica-bill-status]. It starts on a date the President sets. We found no signature by 22 December 2026, so five years is still the rule.
- **Special cases:**
  - Biometric data is prohibited unless an exception applies, such as consent (s26, s27 and s33). So is children's data (s34 and s35).
  - Using a unique identifier for a new purpose *and* to link it with other organisations' data needs the Regulator's permission first (s57). The Regulator lists identity numbers and bank account numbers as [examples][prior].
  - A decision with legal or substantial effects may not rest only on automated processing that profiles a person. There are exceptions, such as a contract with safeguards (s71). We don't know whether an identity check counts as profiling.
- **Sending personal data abroad:** allowed only if one of these is true (s72):
  1. A law, binding corporate rules or a binding agreement gives the data adequate protection where it goes, including if it is passed on to another country.
  2. The person consents.
  3. It is needed for a contract with the person, or for steps they asked for before one.
  4. It is needed for a contract with someone else that is in the person's interest.
  5. It benefits the person, you can't reasonably get consent, and they would likely give it.

  Biometric, other special or children's data going to a country without adequate protection also needs the Regulator's permission first (s57(1)(d)).
- **Processing data for someone else:** if you do this under a contract or mandate, and not under their direct authority, you are an "operator" (s1). The organisation you work for must have a written contract with you that covers security (s19 and s21). If you have reason to believe someone got unauthorised access, tell that organisation immediately (s21).
- **After a breach:** tell the Regulator and the people affected as soon as reasonably possible, with limited exceptions (s22). Since 1 April 2025, reports to the Regulator go through its [online portal][popia-faq]. The Regulator says to report every breach, whatever the risk.
- **Information officer:** every organisation must [register one with the Regulator][popia-faq].
- **Checking identity:** the Financial Intelligence Centre Act 38 of 2001 (FICA) lists "accountable institutions". They must establish and verify a client's identity ([s21(1)][fica-2017]). The [list in force since 19 December 2022][fica-list] includes banks, credit providers, money or value transfer providers, and crypto services that act for clients. Read the full list before deciding you are not on it.
- **Who enforces FICA:** the Financial Intelligence Centre receives reports. Supervisors differ by type of institution. The Prudential Authority supervises banks. It and the Reserve Bank's Financial Surveillance Department are both listed for money or value transfer providers ([Schedule 2][fica-list]).
- **Sources:** [POPIA][popia], [FICA][fica]. The FICA copy is the one on the regulator's site, headed as amended up to 2017. The section links go to Act 1 of 2017, which set the current wording. It is an amending act, so words in square brackets were removed. [Three later acts][fica-history] changed FICA, but not s21, s22, s22A or s23: [Act 19 of 2020][act-19], [Act 22 of 2022][act-22] and [Act 23 of 2022][act-23].

## 5. Open questions

- What is the full format of passport, driving licence and asylum permit numbers? No official source found.
- What are digits 11 and 12 for refugees? Regulation 3 allows only 0 or 1, then 8 or 9. The tax number note adds 2 for digit 11, and the tax authority spec has rules for numbers ending in 260–269 and 310–319.
- Two-digit years are ambiguous: `26` could be 1926 or 2026. A validator needs a rule.
- Is RTC still closing in March 2027?
- Which countries can send and receive through TCIB today? Is R100 000 TCIB's limit, or only the line for which payments move?
- How long is refugee status valid? The [2020 regulations][refugee-regs] say four years, but the [government help page][asylum] still says two.
- Has the [bill that raises FICA records to seven years][fica-bill] been signed, and when does it start?
- Has the Regulator published final guidance on sending data abroad (s72)? We found none.
- Do the health information regulations reported in March 2026 affect identity checks? We could not open the official text.
- Have the [draft identification regulations of May 2026][draft], which cover digital ID, been made final?

[act]: https://www.gov.za/sites/default/files/gcis_document/201409/a68-97.pdf
[reg3]: https://www.acts.co.za/identification-act-1997/r978_3__identity_number
[oecd]: https://www.oecd.org/tax/automatic-exchange/crs-implementation-and-assistance/tax-identification-numbers/South-Africa-TIN.pdf
[refugees]: https://www.gov.za/sites/default/files/gcis_document/201409/a130-980.pdf
[asylum]: https://www.gov.za/services/temporary-residence/asylum-seeker-and-refugee-permits
[icao]: https://www.icao.int/sites/default/files/publications/DocSeries/9303_p4_cons_en.pdf
[tic-form]: https://www.acts.co.za/identification-act-1997/r978_annexure_8__temporary_ide
[dha-id]: https://www.dha.gov.za/index.php/civic-services/identity-documents
[licence]: https://www.gov.za/services/driving-licence/apply-driving-licence
[greenbook]: https://www.dha.gov.za/index.php/statements-speeches/2119-next-phase-smart-id-card-rollout-for-naturalised-citizens-and-permanent-residents
[hanis]: https://www.gov.za/news/media-statements/home-affairs-launch-world-class-new-identity-verification-service-and-cost
[fees]: https://www.gov.za/sites/default/files/gcis_document/202506/52893gon6336.pdf
[datanamix]: https://www.datanamix.com/all-products/id-verification/
[datanamix-sandbox]: https://www.datanamix.com/developer-hub/
[didit-countries]: https://docs.didit.me/core-technology/database-validation/database-validation-supported-countries.md
[didit]: https://docs.didit.me/api-reference/database-validation/south-africa/national-id.md
[didit-sandbox]: https://docs.didit.me/integration/sandbox-testing
[dojah]: https://docs.dojah.io/api-reference/individual-verification/south-africa/national-id
[dojah-sandbox]: https://docs.dojah.io/api-reference/get-started/sandbox-test-data
[incode]: https://developer.incode.com/general-reference/system-of-record-south-africa.md
[incode-sandbox]: https://developer.incode.com/ecosystem-workforce/tines
[kora]: https://developers.korapay.com/docs/za-said
[kora-sandbox]: https://developers.korapay.com/docs/testing-identity-on-sandbox
[omnicheck]: https://www.omnicheck.co.za/developer
[omnicheck-id]: https://www.omnicheck.co.za/id-verification
[prembly]: https://docs.prembly.com/guides/products/verification/kyc
[prembly-sandbox]: https://docs.prembly.com/api-reference/sandbox
[smile-documents]: https://docs.usesmileid.com/id-coverage/verify-with-document/africa
[smile]: https://docs.usesmileid.com/id-coverage/verify-with-id-number/south-africa
[smile-sandbox]: https://docs.usesmileid.com/developer-resources/essentials/testing-in-sandbox
[sumsub]: https://docs.sumsub.com/docs/south-africa
[sumsub-sandbox]: https://docs.sumsub.com/docs/test-in-sandbox
[verifynow]: https://www.verifynow.co.za/api-docs
[youverify]: https://doc.youverify.co/resources/coverage
[youverify-sandbox]: https://doc.youverify.co/get-started/quickstart
[payshap]: https://www.resbank.co.za/content/dam/sarb/publications/media-releases/2023/payshap-/Press%20release%20on%20the%20launch%20of%20Payshap%20-%20a%20digital%20payment%20service.pdf
[psmb]: https://www.resbank.co.za/en/home/what-we-do/payments-and-settlements/psmb
[credit]: https://pasa.org.za/about-payments/introduction-to-payments/credit-payments/
[debit]: https://pasa.org.za/about-payments/introduction-to-payments/debit-payments/
[cards]: https://pasa.org.za/about-payments/introduction-to-payments/card-payments/
[samos]: https://www.resbank.co.za/en/home/what-we-do/payments-and-settlements/settlement-services
[sadc]: https://www.resbank.co.za/en/home/what-we-do/payments-and-settlements/SADC-RTGS
[popia]: https://www.justice.gov.za/legislation/acts/2013-004.pdf
[popia-dates]: https://www.gov.za/documents/protection-personal-information-act
[regulator]: https://inforegulator.org.za/
[prior]: https://inforegulator.org.za/wp-content/uploads/2020/07/Revised-Guidance-Note-on-applications-for-Prior-Authorisation-adopted-by-Members-30-Jan14.pdf
[fica]: https://www.fic.gov.za/wp-content/uploads/2023/10/Financial-Intelligence-Centre-Act-2001-Act-38-of-2001.pdf
[fica-2017]: https://www.treasury.gov.za/Legislation/acts/2017/FIC%20Amendment%20Act%201%20of%202017.pdf
[fica-list]: https://www.gov.za/sites/default/files/gcis_document/202211/47596gon2800.pdf
[fica-history]: https://www.gov.za/documents/financial-intelligence-centre-act
[fica-bill]: https://pmg.org.za/files/B15B-2026_1.pdf
[fica-bill-status]: https://www.parliament.gov.za/bill/2330292
[act-19]: https://www.gov.za/sites/default/files/gcis_document/202106/44651gon324.pdf
[act-22]: https://www.treasury.gov.za/public/47815%2029-12%20Anti-MoneyLaunderingAct22of2022.pdf
[act-23]: https://www.gov.za/sites/default/files/gcis_document/202212/47803-protectionofconstidemocracyagainstterroristrelatedactivamendmentact-232022.pdf
[popia-faq]: https://inforegulator.org.za/popia/
[sars-spec]: https://www.sars.gov.za/wp-content/uploads/Docs/PAYE/BRS/SARS_PAYE_BRS-PAYE-Employer-Reconciliation_V25-3-0.pdf
[payshap-sb]: https://www.standardbank.co.za/southafrica/personal/products-and-services/ways-to-bank/innovative-payment-solutions/payshap
[payshap-absa]: https://www.absa.co.za/self-service/digital-banking-services/payshap/
[cma]: https://www.resbank.co.za/en/home/publications/publication-detail-pages/media-releases/2024/cma-countries-move-to-regularise-electronic-funds-transfer-payments
[cma-pdf]: https://www.resbank.co.za/content/dam/sarb/publications/media-releases/2024/cma-digitisation/Common%20Monetary%20Area%20countries%20move%20to%20regularise%20electronic%20funds%20transfer%20payments.pdf
[nps-report]: https://www.resbank.co.za/content/dam/sarb/what-we-do/payments-and-settlements/regulation-oversight-and-supervision/regulatory-and-oversight-reports/NPS%20Regulatory%20and%20Oversight%20Report%202025-2026.pdf
[popia-regs]: https://www.justice.gov.za/legislation/notices/2025/20250417-gg52523gon6126-POPIA-Regulations-Amendment.pdf
[refugee-regs]: https://www.gov.za/sites/default/files/gcis_document/202001/42932rg11024gon1707.pdf
[payinc-2025]: https://web.archive.org/web/20260519182007/https://businessreports.payinc.co.za/pdf/PayInc_Business_Report_2025.pdf
[pasa-2025]: https://pasa.org.za/wp-content/uploads/2026/06/PASA-Annual-Integrated-Report-2025.pdf
[sarb-tcib]: https://www.resbank.co.za/en/home/publications/publication-detail-pages/speeches/speeches-by-governors/2026/kganyago-payments-conference
[cma-directive]: https://www.gov.za/sites/default/files/gcis_document/202504/52435gon3106.pdf
[draft]: https://www.gov.za/sites/default/files/gcis_document/202605/54610-rg11991gon7428.pdf

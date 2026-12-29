# Uganda (`ug`)

Uganda slice of the providers research ([#76](https://github.com/okavang0/Okavango/issues/76), part of #13). Sources were checked on 2026-12-24. Tables are in alphabetical order. A listing is not a recommendation.

A ‡ marks a claim we read only in a search engine's summary or in news coverage, because the primary page would not load or was not found. Check those before you build on them.

**Three kinds of check**, which are easy to confuse:

- **Registry:** the details are compared with an authority's records.
- **Document:** a photo of the card or passport is read and tested for tampering. This does not show that the authority still holds a matching record.
- **Format:** only the length and characters are tested. This proves nothing about the person.

"Solo developer" means someone **without** a registered business. No provider below uses those words about its sandbox, so each answer rests on the documented sign-up steps.

## Uganda KYC / ID verification providers

| Provider | Uganda IDs and kind of check | Sandbox? | Can a solo developer test? | Live access needs | Docs |
| --- | --- | --- | --- | --- | --- |
| Didit | **Document:** passport, national ID card, **refugee identity card**, driving licence. **No registry check:** "No government database check is connected for Uganda" | Yes, free, with simulated results | **Probably.** The sandbox is free. No business requirement was seen on the pages checked | Not checked | [Uganda][didit-ug], [sandbox][didit-sandbox] |
| Dojah | **Registry:** NIN (`GET /api/v1/ug/kyc/nin`, also needs the mother's maiden name), voter (by voter number, application ID or NIN, plus names), telco subscriber name | Yes, but **no Ugandan test values are published** | **Yes, by the documented steps.** Every new account starts in sandbox. Sign-up asks for company details and a work email | Approved compliance form: company registration number, certificate of incorporation, website, director's ID, signed agreement. Then a funded wallet | [Coverage][dojah-cov], [NIN][dojah-nin], [voter][dojah-voter], [telco][dojah-telco], [sandbox][dojah-sandbox], [account][dojah-account], [compliance][dojah-comp] |
| Laboremus (Streamline), Kampala | **Registry:** national ID, through NIRA. The result is fetched later with a request ID. Also document, face, TIN and phone checks | Not found | **No sandbox to test in.** Streamline Flex, a web app, opens with an email and password, but it runs real paid checks on real people | Flex: pay per check. The API: through sales | [ID API][lab-niv], [KYC][lab-kyc], [Flex][lab-flex] |
| NIRA (the register itself) | **Registry:** the source the others depend on. See [below](#nira-access-changed-in-2026) | A test environment, for institutions that connect | **No** | A signed agreement and onboarding | [Presentation, 2023][nira-pres] |
| Prembly | National ID and phone number. The pages checked do not say whether this is a registry check | Yes. Checks return sample data until you are verified | **Yes, by the documented steps,** but sign-up needs a company email (see the [Kenya section](../ke/providers.md)) | Business registration number and certificate of incorporation, reviewed by hand | [KYC guide][prembly-kyc], [account][prembly-account] |
| Smile ID | **Registry:** NIN (`NATIONAL_ID_NO_PHOTO`, 14 letters and digits). Basic KYC matches only the date of birth and card number. Enhanced KYC returns names and date of birth, no photo. **Phone number:** the older docs match it with the person's names. It is in the published ID list but not on the Uganda page. **Document:** national ID, passport, driving licence, voter ID, travel documents and "resident ID", which it says **includes refugee IDs** | Yes, separate from production, with its own keys. Accepts Smile ID's test identities only: the name and email decide the result, and the ID number only has to match the format | **Not confirmed: the docs conflict (checked 24 Dec 2026).** Company KYC is asked for only for production, and the current setup guide says to create an account in the portal. The older sign-up guide starts with a call to Smile ID, then one form for both the account and company KYC. Neither says whether a person without a company qualifies. **In practice, "Sign Up" on the [portal](https://portal.usesmileid.com) leads to a business form.** A contributor opened that [onboarding form](https://usesmileid-service-order-portal.zite.so/) on 25 Dec 2026: new customers are offered only a business route, whose steps end in an agreement and KYC. The sales form it can lead to, depending on monthly volume, requires a business email and company name. No route for individuals was offered. The form was not submitted, so whether Smile ID would accept one who asks is unknown. The portal also has a [separate sign-up page](https://portal.usesmileid.com/signup), not linked from its login page, that asks for a name, email, phone and organisation name but no company documents. Nobody has tested whether it still works | Company KYC, then a funded wallet. The older docs list an incorporation document or, "if you are not yet incorporated", a record of tax-paying status and domicile, plus a director's ID | [Uganda ID][smile-ug], [full ID list][smile-list], [phone][smile-phone], [Uganda documents][smile-country], [sandbox][smile-sandbox], [test IDs][smile-test], [setup][smile-setup], [older sign-up][smile-signup], [older KYC list][smile-kyc] |
| Trinsic | **Registry:** NIN, card number and date of birth, matched with the government record | Yes, with published test data | **Not confirmed** | Contact Trinsic to register before live use | [Uganda NID][trinsic] |
| Youverify | **Document:** driving licence and ID card. Uganda has no country-specific registry endpoint. "Global ID Validation" covers other countries, but Uganda is not confirmed | Yes | **Yes, by the documented steps** (see the [Kenya section](../ke/providers.md)) | Business documents | [Coverage][youverify] |

### NIRA access changed in 2026

The [2023 presentation][nira-pres] describes the route: write to the Executive Director, hold technical talks, sign a memorandum of understanding that sets access levels, use the test environment, then move to production over a VPN. NIRA bills each record, except to government. It offers a yes or no check and, with the person's consent, one that returns their details. Recent news reports describe a new system on top of it. **We did not find NIRA's own guidelines, so all of this is ‡:**

- NIRA's **Partner Management System** is live, for institutions doing electronic KYC ([allAfrica][nins]).
- NIRA said it would stop verifying IDs by email from 15 October 2026 ([allAfrica][nins]). The same report also says email help continues during the transition, so its own account conflicts.
- NIRA sent integration guidelines to 107 partners. By 28 October 2026, **10** were using the system ([Kampala Post][nins-kp]).
- **A NIN alone may no longer be enough.** The report says data is released only for a NIN **with the customer's fingerprint or iris**, and attributes this to accounts on social media ([allAfrica][nins]). Two other reports support it in part: banks are installing "compatible biometric readers" ([Kampala Post][nins-kp], [The Cooperator][nins-coop]).

**Why this matters to us.** The NIN checks that Dojah, Smile ID and Trinsic describe take text only, with no fingerprint. We do not know whether those still reach NIRA, use another route or will change. Ask each provider before building an adapter that depends on one.

**Fees.** NIRA's [2024 summary][nira-fees] gives UGX 45 to 100 for bulk verification and UGX 500 for each individual record. We found no newer schedule. Laboremus advertises UGX 1,500 a check on [one page][lab-kyc] and from UGX 1,000 on [another][lab-flex].

### Refugee IDs

The Office of the Prime Minister issues refugee IDs, not NIRA. **We found document checks, but no provider that documents a registry check.**

- **Document check:** Didit lists the refugee identity card by name. Smile ID says its "resident ID" group includes refugee IDs.
- **Checking with the issuer:** a [2022 study][cenfri] found remittance staff telephoning the Office to confirm each card, and paying nothing out if nobody answered. It called for a central database. We found no public API since.
- **Is the card accepted?** The study says Schedule 5 of the National Payment Systems Regulations, 2021 lists the refugee card for some e-money accounts. We did not read the regulations.
- **SIM cards:** the communications regulator allowed refugee documents in August 2019, then suspended them that October over forgery ‡ ([Daily Monitor][ucc-halt]). We could not confirm today's rule.

## Uganda Payment / payout providers

Research only. No transactions were made. Mobile money here means MTN and Airtel unless stated.

| Provider | Uganda rails | Sandbox? | Can a solo developer test? | Live access needs | Docs |
| --- | --- | --- | --- | --- | --- |
| Airtel Africa (operator) | Airtel Money | Not confirmed. The portal is a web app whose text we could not read | **Not confirmed** | Not confirmed | [Portal][airtel] |
| dLocal | Collect: Visa, Mastercard, mobile money. Pay out: bank account, mobile wallet | Not checked for Uganda | **Not confirmed** | Not checked | [Collect][dlocal], [pay out][dlocal-out] |
| DPO Pay | Cards and mobile money, in UGX. Availability "depends on your country" | Its pages conflict (see the [Kenya section](../ke/providers.md)) | **Not confirmed** | Through sales | [Methods][dpo] |
| Flutterwave | Collect: card, mobile money. Pay out: mobile money, bank account | Yes. Test mobile money payments are approved automatically | **Probably.** Test mode exists, and an individual account type is listed | Individual: ID, bank reference letter, website or social page, address. Company: also certificate of incorporation and URA PIN. The page was last updated 31 months ago | [Collect][flw-mm], [pay out to wallet][flw-out], [to bank][flw-bank], [Uganda onboarding][flw-onb] |
| IntaSend | Collect: mobile money, UGX 500 to 5,000,000. Pay out: mobile money (same limits) and bank, UGX 5,000 to 5,000,000 | Yes in general. Not confirmed for Uganda | **Not confirmed** | Business checks (see the [Kenya section](../ke/providers.md)) | [Uganda][intasend] |
| MTN MoMo (operator) | MTN mobile money | Yes. You create your own test credentials through the API | **Probably.** Its Ugandan terms treat acting for a company as optional, but nothing says it outright | Choose the country, give KYC details for the owner **and the business**, sign a contract, then use the partner portal | [Portal][momo], [FAQ][momo-faq], [MTN Uganda][momo-ug] |
| pawaPay | Collect and pay out: mobile money | Yes, "immediately after creating" an account, with Ugandan test numbers | **Probably.** Sign-up is for merchants, but no document is mentioned before the sandbox | Onboarding, done from the sandbox account | [Start][pawapay], [providers][pawapay-prov], [test numbers][pawapay-test] |
| Pesapal | Hosted payment page for cards and mobile money | Yes, with a shared Ugandan demo account | **Yes.** No Pesapal account is needed | Sole trader: ID, business permit, business registration, URA PIN, bank proof. Company: certified certificate of incorporation and more | [Quickstart][pesapal], [test data][pesapal-test], [documents][pesapal-docs] |
| Ssentezo Wallet | Collect and pay out: mobile money, bank account. Collect: Visa, Mastercard | Yes, with separate registration. It says the sandbox behaves the same as live | **Not confirmed** | Not stated on the page checked | [Docs][ssentezo] |

## Uganda Notes

- **Where a solo developer can start today:** Pesapal for payments, because it needs no account. For ID checks, Dojah's sandbox has the clearest documented path.
- **Dojah's NIN example does not work as a test value.** `CM123456789AB` has 13 characters. Smile ID requires 14, and so did all five shapes [reported to us](README.md#shapes-reported-by-contributors). Its code samples also leave out `mother_maiden_name`, which the same page marks as required. Do not copy either.
- **dLocal describes the national ID as "between 14 to 17 digits".** This conflicts with Smile ID's 14 letters and digits, so do not use it as a format rule.
- **Safe test values:** Trinsic publishes `00000000000000` with card number `000000000`. Smile ID's [older docs][smile-legacy] use the same NIN. In its current sandbox the name and email decide the result, not the number.
- **Dojah's voter lookup returns a polling station and village.** This is more personal data than an identity check needs. Drop it in any adapter.
- **Do not test on real people.** Laboremus Flex and every live key reach real records.
- **Country support is not test access.** A provider can cover Uganda and still publish no Ugandan sandbox data, as Dojah does.

## Uganda Open questions

- Does NIRA now require a fingerprint or iris for every check? Where are its integration guidelines published?
- Do Dojah, Smile ID, Trinsic and Laboremus still return live NIRA results under the new system? By which route?
- What does NIRA charge now, and can a company outside financial services join?
- Does the Office of the Prime Minister offer any system for checking refugee IDs?
- May refugees register SIM cards today, and with which document?
- Will Smile ID, MTN and pawaPay give sandbox access to someone with no company? Smile ID's docs [conflict](#uganda-kyc--id-verification-providers). Ask them directly.
- What does Airtel's portal require for sandbox and live access in Uganda?
- Is Prembly's Ugandan national ID check a registry check?
- Two leads were not verified: UNIFID, which has a page on checking Ugandan NINs, and Yo! Payments, whose API page we could not open.

[didit-ug]: https://didit.me/solutions/countries/uganda/
[didit-sandbox]: https://docs.didit.me/integration/sandbox-testing
[dojah-cov]: https://docs.dojah.io/get-started/country-coverage
[dojah-nin]: https://docs.dojah.io/api-reference/individual-verification/uganda/nin
[dojah-voter]: https://docs.dojah.io/api-reference/individual-verification/uganda/voter-id
[dojah-telco]: https://docs.dojah.io/api-reference/individual-verification/uganda/telco-subscriber
[dojah-sandbox]: https://docs.dojah.io/api-reference/get-started/sandbox-test-data
[dojah-account]: https://docs.dojah.io/dashboard-guide/getting-started/create-your-account
[dojah-comp]: https://docs.dojah.io/dashboard-guide/getting-started/compliance
[lab-niv]: https://api-docs.streamline.laboremus.ug/person-kyc/national-id-verification/
[lab-kyc]: https://www.laboremus.ug/solutions/kyc
[lab-flex]: https://www.laboremus.ug/flex.html
[nira-pres]: https://id4africa.com/wp-content/uploads/2023/06/PS1-S3-5-Rosemary-Kisembo-NIRA-Uganda.pdf
[nira-fees]: https://www.nira.go.ug/media/2024/10/SUMMARY-OF-THE-REGISTRATION-OF-PERSONS-FEES.pdf
[nins]: https://allafrica.com/stories/202611180649.html
[nins-kp]: https://www.kampalapost.com/articles/banks-ordered-to-adopt-new-nira-verification-system-amid-complaints-over-charges
[nins-coop]: https://thecooperator.news/new-nira-system-set-to-tighten-security-in-banking-transactions/
[cenfri]: https://cenfri.org/wp-content/uploads/UPDATED_dentity-verification-for-refugees-in-Uganda-note_Oct-2022.pdf
[ucc-halt]: https://www.monitor.co.ug/uganda/news/national/ucc-halts-use-of-refugee-ids-to-register-sim-cards-1852206
[prembly-kyc]: https://docs.prembly.com/guides/products/verification/kyc
[prembly-account]: https://docs.prembly.com/guides/get-started/set-up-your-account
[smile-ug]: https://docs.usesmileid.com/id-coverage/verify-with-id-number/uganda
[smile-country]: https://smile.id/countries/uganda
[smile-sandbox]: https://docs.usesmileid.com/developer-resources/essentials/testing-in-sandbox
[smile-test]: https://docs.usesmileid.com/developer-resources/essentials/testing-in-sandbox/test-id-number
[smile-legacy]: https://legacy-docs.usesmileid.com/supported-id-types/for-individuals-kyc/backed-by-id-authority/supported-countries/uganda/national-id-without-photo
[smile-list]: https://docs.usesmileid.com/api-reference/core-resources/services/supported-id-types
[smile-phone]: https://legacy-docs.usesmileid.com/products/for-individuals-kyc/phone-number-verification
[smile-setup]: https://docs.usesmileid.com/developer-resources/sdks/server-side/setup
[smile-signup]: https://legacy-docs.usesmileid.com/getting-started/signing-up
[smile-kyc]: https://legacy-docs.usesmileid.com/getting-started/complete-your-kyc
[trinsic]: https://docs.trinsic.id/docs/uganda-nid-match-2
[youverify]: https://doc.youverify.co/resources/coverage
[airtel]: https://developers.airtel.africa/
[dlocal]: https://docs.dlocal.com/docs/uganda
[dlocal-out]: https://docs.dlocal.com/docs/uganda-payouts-v3
[dpo]: https://docs.dpopay.com/dpo-pay-by-network/docs/payment-methods-currencies
[flw-mm]: https://developer.flutterwave.com/docs/collections-inflow/mobile-money
[flw-out]: https://developer.flutterwave.com/docs/payout-outflow/mobile-money-transfer
[flw-bank]: https://developer.flutterwave.com/docs/payout-outflow/bank-account-transfer
[flw-onb]: https://flutterwave.com/us/support/onboarding/onboarding-requirements-for-using-flutterwave-in-uganda
[intasend]: https://developers.intasend.com/countries/uganda/
[momo]: https://momodeveloper.mtn.com/
[momo-faq]: https://momodeveloper.mtn.com/faqs
[momo-ug]: https://www.mtn.co.ug/helppersonal/mtn-open-api/
[pawapay]: https://docs.pawapay.io/v2/docs/how_to_start
[pawapay-prov]: https://docs.pawapay.io/v2/docs/providers
[pawapay-test]: https://docs.pawapay.io/v2/docs/test_numbers
[pesapal]: https://developer.pesapal.com/start/quickstart
[pesapal-test]: https://developer.pesapal.com/start/test-data/
[pesapal-docs]: https://www.pesapal.com/blog/what-documents-are-required-for-setting-up-a-pesapal-account
[ssentezo]: https://wallet.ssentezo.com/documentation

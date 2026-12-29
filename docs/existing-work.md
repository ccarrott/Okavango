# Existing open-source work we can learn from or build on

Research for #12. We checked GitHub repository metadata and search, the npm
registry and PyPI on 2026-12-24. A listing is not a recommendation.

- **Last activity** is the GitHub `pushed_at` date (any branch) or the latest
  registry publish date, as seen on 2026-12-24. It is not a release date and it
  does not measure code quality.
- **Licence** is what GitHub, npm or PyPI reports. "None reported" means no
  licence file or licence metadata was found. Do not copy code without a
  licence.
- **Stars** are a rough adoption signal only, also from 2026-12-24.
- Descriptions of ID formats below are what a library's README claims. They are
  not verified country rules. See the evidence rule in
  [CONTRIBUTING.md](../CONTRIBUTING.md): any rule we adopt needs an official
  issuer, regulator or provider source.

## Summary

- **No maintained library covers all six countries.** Coverage is uneven:
  South Africa and Nigeria have several active libraries, Kenya and Ghana have
  small format utilities, Uganda has only a generated implementation, and
  Botswana is covered only by a library whose README warns that its rules are
  not from official documentation.
- **Useful starting points:** `idnumbers` (MIT, NG and ZA), `naija-id` (MIT,
  NG), `rsa-id-number` and `south-african-id-validator` (MIT, ZA),
  `kenya-utils` (MIT, KE formats), and `python-stdnum` (LGPL-2.1, most mature).
  Check their rules against official sources before shipping them.
- **Generated code alert:** the `publicprojects-io` org has about 115 public
  repos, most created 2026-12-19 to 2026-12-22, each offering a validator in 15
  languages with 0 stars. Treat these as unproven leads, not dependencies.
- **Payment SDKs exist but licences are messy.** Paystack, Flutterwave and
  Smile ID have multi-language org SDKs. MTN's linked MoMo SDKs stopped
  maintenance on 2025-07-14. No official Airtel or licensed Pesapal server SDK
  was found. Several official org repos (Safaricom PHP/Java, Hubtel web/Android,
  IntaSend PHP, Payfast plugins excluded) have no licence.
- **Mojaloop is not a direct adapter target.** It is Apache-2.0 scheme
  infrastructure (ledger, account lookup, connectors), not a KYC or PSP API.
  Its adapter and testing-toolkit design is worth learning from if Okavango
  ever connects to a Mojaloop-based scheme.

## 1. Mojaloop

Mojaloop is an open-source software platform for inclusive instant payment
systems (IIPS). The [Mojaloop Foundation](https://mojaloop.io/how-it-works/)
describes a hub and switches that connect financial service providers, with an
account lookup service and a central ledger. It is infrastructure for a scheme,
bank, switch or mobile money provider, not a SaaS KYC API or a merchant payment
gateway.

### Mojaloop components

All four repos below include the same Apache License 2.0 text in their
`LICENSE.md`; GitHub's licence detector reports "Other" for these repos, so
rely on the licence file itself.

| Project | Role | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [mojaloop/central-ledger](https://github.com/mojaloop/central-ledger) | Scheme ledger that records and settles transfers between participants | Apache-2.0 per [LICENSE.md](https://github.com/mojaloop/central-ledger/blob/main/LICENSE.md) | 2026-12-23 | 61 | Ledger and settlement state model; participant accounting |
| [mojaloop/account-lookup-service](https://github.com/mojaloop/account-lookup-service) | ALS: resolves a payer or payee identifier to a participant, using oracle routing | Apache-2.0 per `LICENSE.md` | 2026-12-18 | 7 | Keep identifier lookup separate from the payment flow; design for pluggable registries |
| [mojaloop/sdk-scheme-adapter](https://github.com/mojaloop/sdk-scheme-adapter) | Reference connector that lets a DFSP talk to a Mojaloop scheme | Apache-2.0 per `LICENSE.md` | 2026-12-15 | 9 | Adapter boundary between a bank's own API and scheme APIs; callback and retry handling |
| [mojaloop/ml-testing-toolkit](https://github.com/mojaloop/ml-testing-toolkit) | Functional and self-testing toolkit for FSPs and hubs | Apache-2.0 per `LICENSE.md` | 2026-12-16 | 13 | Contract and conformance tests as a product feature, not an afterthought |

### Where Mojaloop is used

The Foundation's [implementer directory](https://mojaloop.io/implementer-directory/)
lists schemes and implementers. Official Mojaloop articles cover launches using
the software, including the [Central Bank of Liberia IIPS](https://mojaloop.io/central-bank-of-liberia-launches-transformational-inclusive-instant-payments-system-iips-powered-by-mojaloop),
[Guinea's NimbaPay](https://mojaloop.io/mojaloop-foundations-open-source-technology-powers-launch-of-nimbapay-guineas-national-instant-payment-system)
and [Rwanda's RNDPS 2.0 / eKash](https://mojaloop.io/how-mojaloop-enables-rndps-2-0-ekash).
Verify the current list in the directory rather than relying on this snapshot.

### Could Okavango integrate Mojaloop?

Not as a provider adapter. Okavango's model is calling a PSP or KYC provider
with API keys and mapping responses. Mojaloop is software a central bank,
switch or licensed DFSP runs. A connection would only make sense if an
Okavango user is a DFSP joining a Mojaloop scheme, or a scheme wants a test
harness. In that case `sdk-scheme-adapter` and `ml-testing-toolkit` are the
starting points. For now, learn from its separation of lookup, ledger and
connector; do not add a "Mojaloop adapter".

### Adjacent to Mojaloop: Tazama

[Tazama](https://www.tazama.org/products/fraud-detection-for-payment-switches)
is an open-source real-time fraud and AML detection platform for payment
switches. It has a
[payment platform adapter for Mojaloop](https://github.com/tazama-lf/payment-platform-adapter).
The Tazama site says it is Apache-2.0, but GitHub licence metadata varies by
repo (some Apache-2.0, some none), so check each repo before reuse. It is not a
KYC library, but it is relevant prior art for transaction monitoring.

## 2. Open-source KYC and ID validation libraries

### Nigeria (ng) ID libraries

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [lintdeveloper/naija-id](https://github.com/lintdeveloper/naija-id) | TypeScript validators, formatters, generators and PII redaction for 14 Nigerian identifiers (NIN, BVN, vNIN, NUBAN, CAC, phone, passport, driver's licence and others). npm package [naija-id](https://www.npmjs.com/package/naija-id). README says format validation only; NUBAN's CBN check digit is the only checksum | MIT | 2026-08-04 (npm 0.5.3 same day) | 5 | Good API shape: validate, format, generate, detect and redact. Zero dependencies. Young single-maintainer project; verify rules before reuse |
| [abrahamadebisi/naija-validators](https://github.com/abrahamadebisi/naija-validators) | Zero-dependency JavaScript format checks for phone, BVN, NIN and NUBAN | MIT | 2026-12-21 | 0 | Minimal reference implementation; too new to depend on |
| [kolapoimam/nuban-validator](https://github.com/kolapoimam/nuban-validator) | TypeScript NUBAN validator using the CBN check digit, following the CBN Revised NUBAN Standards (2020) per README. Supports commercial bank codes and microfinance or other 5-digit codes. npm package [@kolapoimam/nuban](https://www.npmjs.com/package/@kolapoimam/nuban) | MIT | 2026-11-15 | 1 | Reuse for bank account number pre-checks before a name enquiry |
| [tonyuki/nuban](https://github.com/tonyuki/nuban) | Rust crate for NUBAN verification based on CBN guidelines | MIT | 2023-01-29 | 4 | Reuse if Rust is needed; otherwise a compact algorithm reference |
| [mojoblanco/NUBAN](https://github.com/mojoblanco/NUBAN) | Go implementation of the NUBAN validation algorithm | None reported | 2021-06-10 | 36 | Most-starred NUBAN result, but no licence means reference only |
| [publicprojects-io/nigeria-national-identification-number](https://github.com/publicprojects-io/nigeria-national-identification-number) | Generated NIN validator in 15 languages | Other; multi-licence list in `LICENSE.md` | 2026-12-20 | 0 | See the note on generated validators below |

Also see `idnumbers` under [cross-country and phone libraries](#cross-country-and-phone-libraries),
which covers NG NIN and ZA ID.

### Kenya (ke) ID libraries

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [Collins87mbathi/kenya-utils](https://github.com/Collins87mbathi/kenya-utils) | TypeScript/JavaScript utilities: Kenyan national ID format (README says 7 or 8 digits), Maisha Card expiry helpers, KRA PIN, phone parsing, 47 counties, M-PESA helpers. npm package [kenya-utils](https://www.npmjs.com/package/kenya-utils) | MIT | 2026-05-10 (npm 1.0.2 same day) | 3 | Closest thing found to a KE national ID format utility. Small, typed, zero dependencies. Format only; the author built it from repeated project needs, so verify rules |
| [publicprojects-io/kenya-kra-personal-identification-number](https://github.com/publicprojects-io/kenya-kra-personal-identification-number) | Generated KRA PIN format validator in 15 languages; README says it is not the national ID or Maisha Namba | Other; multi-licence | 2026-12-20 | 0 | KRA PIN, not national ID. See generated-validator note |
| [Borwe/Decitizen](https://github.com/Borwe/Decitizen) | Node service experiment that checks a Kenyan ID plus first name and year of birth against eCitizen | MIT | 2024-08-01 | 10 | Shows the gap between format checks and registry checks, but README says the server is not implemented and tests need real eCitizen values. Do not copy the portal automation or PII handling |

No maintained Python library for Kenyan national ID was found. `python-stdnum`
only has a KRA PIN module (`stdnum.ke.pin`).

### South Africa (za) ID libraries

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [teamgeek-io/rsa-id-number](https://github.com/teamgeek-io/rsa-id-number) | Python utilities for South African ID numbers. PyPI package [rsa-id-number](https://pypi.org/project/rsa-id-number/) | MIT | 2025-09-15 | 21 | Clean, focused MIT library. Candidate to wrap or port after checking the rules against an official source |
| [dale-french/south-african-id-validator](https://github.com/dale-french/south-african-id-validator) | TypeScript validator that also extracts date of birth, gender and citizenship. npm package [south-african-id-validator](https://www.npmjs.com/package/south-african-id-validator) | MIT | 2026-06-08 (npm 2.0.0 on 2026-05-22) | 6 | Reuse in TypeScript; recent release and clear API |
| [tiaanduplessis/valid-south-african-id](https://github.com/tiaanduplessis/valid-south-african-id) | JavaScript regex and checksum check. npm package [valid-south-african-id](https://www.npmjs.com/package/valid-south-african-id) | MIT | 2022-05-25 | 9 | Older and smaller; useful reference |
| [arthurdejong/python-stdnum](https://github.com/arthurdejong/python-stdnum) | Python library for standard numbers. Includes `stdnum.za.idnr`, `stdnum.za.tin`, `stdnum.ke.pin` and `stdnum.gh.tin`. No `ng`, `bw` or `ug` module found | LGPL-2.1 | 2026-12-23 (PyPI 2.2 on 2026-01-04) | 618 | Most mature and best maintained option. LGPL-2.1: review obligations before modifying or vendoring. Good source of test vectors and validation patterns |
| [zero-one-software/za_id_number](https://github.com/zero-one-software/za_id_number) | Ruby library for South African ID numbers | MIT | 2023-04-05 | 4 | Use if Ruby is needed |
| [vandll/rsaid](https://github.com/vandll/rsaid) | Go validator for South African ID numbers | MIT | 2026-02-22 | 0 | Use if Go is needed |
| [publicprojects-io/south-africa-identity-number](https://github.com/publicprojects-io/south-africa-identity-number) | Generated validator in 15 languages | Other; multi-licence | 2026-12-22 | 0 | Duplicates existing libraries. See generated-validator note |

`idnumbers` (MIT) also supports South African ID numbers; see the next section.

### Botswana (bw) ID libraries

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [adieyal/id_validation](https://github.com/adieyal/id_validation) | Python library for national ID validation and data extraction. Supports Botswana (format and checksum, extracts gender), Nigeria (format only), South Africa, Zimbabwe and countries in other regions. PyPI package [id-validation](https://pypi.org/project/id-validation/) | MIT | 2026-01-30 | 7 | Plugin-based validator design is useful. Its README explicitly warns: "the validation logic has been implemented from anecdotal information available online and not against official documentation". Do not trust the BW rules until checked against an official source |
| [ksekwamote/Omang-Data-Extraction](https://github.com/ksekwamote/Omang-Data-Extraction) | Java experiment for extracting data from Omang cards | None reported | 2019-11-22 | 1 | OCR experiment, not a validator, and no licence. Reference only |

No Botswana-specific validator was found on npm or PyPI; `id-validation`
covers BW inside a multi-country package. GitHub searches for Botswana ID and
Omang validation returned no maintained dedicated library, and
`python-stdnum` has no `bw` module.

### Uganda (ug) ID libraries

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [publicprojects-io/uganda-national-identification-number](https://github.com/publicprojects-io/uganda-national-identification-number) | Generated Uganda NIN validator in 15 languages. README describes a 14-character format issued by NIRA and says no check-digit algorithm is published | Other; multi-licence | 2026-12-22 | 0 | Only implementation found. Its README points to Wikipedia as a reference, not a NIRA specification, and it was created days before this check with 0 stars. Useful as a package and test-vector template, not as a trusted source |

Other search results were ID scanner or OCR apps, not format validators. No
npm or PyPI package for Uganda NIN validation was found.

### Ghana (gh) ID libraries

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [vincentaddai882-eng/ghana-card-validator](https://github.com/vincentaddai882-eng/ghana-card-validator) | Python format and structure validator for Ghana Card PINs. README says the NIA does not publicly document the trailing check-digit algorithm, so it checks prefix, digit count and separators only. Not on PyPI; install locally | MIT | 2026-09-27 | 0 | Small and readable. Candidate to wrap after checking official NIA sources; single author and no adoption yet |
| [PatrickAttankurugu/ghana-card-detector](https://github.com/PatrickAttankurugu/ghana-card-detector) | TypeScript package to detect Ghana cards in images and video streams. npm package [ghana-card-detector](https://www.npmjs.com/package/ghana-card-detector) | npm says MIT; GitHub reports none | 2025-04-02 | 0 | Image detection, not ID validation. Registry and repo licence metadata disagree; verify before reuse |
| [publicprojects-io/ghana-card-personal-identification-number](https://github.com/publicprojects-io/ghana-card-personal-identification-number) | Generated Ghana Card PIN validator in 15 languages. README itself notes sources disagree on the digit-run length and the NIA does not publish the check-character algorithm | Other; multi-licence | 2026-12-19 | 0 | See generated-validator note |

### Generated multi-country validators

The `publicprojects-io` org is worth knowing about because its repos dominate
fresh search results. It had about 115 public repos on 2026-12-24, most created
2026-12-19 to 2026-12-22, each generated from a shared
[`identifiers` generator](https://github.com/publicprojects-io/identifiers) and
shipping implementations in 15 languages plus test vectors. The repos we
checked had 0 stars; their `LICENSE.md` offers a menu of seven
licences (MIT, Apache-2.0, BSD-3-Clause, GPL-2.0, GPL-3.0, OGL-UK-3.0 and
CC-BY-SA-4.0), which is why GitHub reports "Other".

What to learn: a single language-neutral spec plus shared test vectors and
per-language packages is a clean structure for multi-language validators.
What not to assume: recent creation and green CI do not prove the format rules.
The Uganda and Ghana READMEs show unresolved sourcing questions, so these repos
must be checked against official issuer documents before use.

### Cross-country and phone libraries

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [identique/idnumbers](https://github.com/identique/idnumbers) | Python library to validate and parse national ID numbers. Among our six countries it supports only NGA and ZAF (`NGA.NationalID`, `ZAF.NationalID`, with ZAF parsing). PyPI package [idnumbers](https://pypi.org/project/idnumbers/) | MIT | 2026-12-19 (PyPI 1.25.0 on 2026-12-10) | 11 | Active, MIT, clear API. Good for NG NIN and ZA ID; limited coverage |
| [identique/idnumbers-npm](https://github.com/identique/idnumbers-npm) | TypeScript/JavaScript version of the same project. npm package [idnumbers](https://www.npmjs.com/package/idnumbers). README claims 85 countries, but the country directory has only NGA and ZAF for our six | MIT | 2026-12-10 (npm 2.3.0 on 2026-10-13) | 0 | Reuse in TypeScript for NG and ZA only |
| [koblas/stdnum-js](https://github.com/koblas/stdnum-js) | TypeScript port of the python-stdnum idea. npm package [stdnum](https://www.npmjs.com/package/stdnum). Among our six: ZA IDNR, KE PIN, GH TIN, plus passport validators for GH, KE, NG, UG and ZA per README; no BW module found | MIT | 2026-12-20 (npm 1.17.5 on 2026-11-26) | 64 | Tree-shakeable imports and a clear per-country layout. Not a national ID library for NG, UG, GH or BW |
| [kingztech2019/guardrails-african-pii](https://github.com/kingztech2019/guardrails-african-pii) | Guardrails AI validator for African PII: BVN, NIN, Ghana Card, KRA PIN, SA ID and phone per README. PyPI package [guardrails-african-pii](https://pypi.org/project/guardrails-african-pii/) | Apache-2.0 | 2026-06-20 | 0 | Useful ideas for PII redaction and guardrails; single author, no adoption |
| [catamphetamine/libphonenumber-js](https://github.com/catamphetamine/libphonenumber-js) | JavaScript/TypeScript phone number parsing, formatting and validation. npm package [libphonenumber-js](https://www.npmjs.com/package/libphonenumber-js) | MIT | 2026-11-10 (npm 1.13.19 on 2026-12-17) | 3,010 | Reuse for phone normalization across the six countries |
| [google/libphonenumber](https://github.com/google/libphonenumber) | Google's canonical phone number library (Java, C++, JavaScript) | Apache-2.0 | 2026-12-23 | 18,425 | Upstream metadata and algorithms; use as the reference for phone rules |
| [daviddrysdale/python-phonenumbers](https://github.com/daviddrysdale/python-phonenumbers) | Python port of Google's libphonenumber. PyPI package [phonenumbers](https://pypi.org/project/phonenumbers/) | Apache-2.0 | 2026-12-21 (PyPI 9.0.46 on 2026-12-21) | 3,786 | Reuse for Python phone normalization and validation |

### KYC provider SDKs

These are provider API clients, not ID format validators. They are included
because they show how KYC providers package their own APIs. Okavango already
tested Smile ID's sandbox directly in
[stack-research/README.md](stack-research/README.md).

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [smileidentity](https://github.com/smileidentity) server SDKs: [Python](https://github.com/smileidentity/smileid-sdk-python), [JavaScript](https://github.com/smileidentity/smileid-sdk-js), [Java](https://github.com/smileidentity/smileid-sdk-java), [Go](https://github.com/smileidentity/smileid-sdk-go), [PHP](https://github.com/smileidentity/smileid-sdk-php), [Ruby](https://github.com/smileidentity/smileid-sdk-ruby) | Official Smile ID server SDK suite for its V3 APIs | MIT for the listed `smileid-sdk-*` repos; the older `smile-identity-core-js`, `-java` and `-ruby` repos report no licence | 2026-12-22 to 2026-12-24 | 0 to 1 each | Consistent multi-language wrapper design; matches the job and webhook patterns already tested in stack-research |
| [prembly/prembly_python](https://github.com/prembly/prembly_python), [prembly/prembly_java](https://github.com/prembly/prembly_java), [prembly/flutter_identity_kyc](https://github.com/prembly/flutter_identity_kyc) | Prembly (IdentityPass) SDKs for Python, Java and Flutter | GPL-3.0 for Python and Java; Other for Flutter | 2026-12-17 (Flutter 2026-12-23) | 1, 17, 3 | Learn the API shape only. Strong copyleft on the Python and Java SDKs, so do not copy code into a permissive codebase without checking compatibility |
| [dojah-inc/dojah-sdks](https://github.com/dojah-inc/dojah-sdks), [dojah-inc/Dojah-flutter-sdk](https://github.com/dojah-inc/Dojah-flutter-sdk) | Dojah multi-language SDK monorepo (Java, Python, TypeScript, C#, PHP and Go packages per its README) and Flutter SDK. The org also has React, React Native, Swift and Kotlin repos; several report no licence | MIT | 2026-05-28 (Flutter SDK 2026-11-11) | 0 and 2 | These two are MIT, but check each Dojah repo separately before reuse |

## 3. Open-source SDKs for African payment providers

### Paystack SDKs

Paystack's [server SDK docs](https://paystack.com/docs/v2/developer-tools/server-sdks)
point to the PaystackOSS org. Mobile SDKs live in PaystackHQ.

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [PaystackOSS/paystack-node](https://github.com/PaystackOSS/paystack-node) | Node/TypeScript API client. npm package [@paystack/paystack-sdk](https://www.npmjs.com/package/@paystack/paystack-sdk) | MIT | 2026-10-21 (npm 1.2.2 same day) | 33 | Official server SDK; good reference for typed request and response shapes |
| [PaystackOSS/paystack-python](https://github.com/PaystackOSS/paystack-python) | Python API client | MIT | 2025-04-03 | 37 | Official Python server SDK |
| [PaystackOSS/paystack-php](https://github.com/PaystackOSS/paystack-php) | PHP API client | MIT | 2026-02-12 | 4 | Official PHP server SDK |
| [PaystackHQ/paystack-android](https://github.com/PaystackHQ/paystack-android) | Android SDK | Apache-2.0 | 2026-11-16 | 129 | Official mobile SDK; PCI scope separation pattern |
| [PaystackHQ/paystack-sdk-ios](https://github.com/PaystackHQ/paystack-sdk-ios) | Swift iOS SDK repo. The older [paystack-ios](https://github.com/PaystackHQ/paystack-ios) repo is also MIT | MIT | 2026-12-07 (older repo 2026-11-03) | 3 (older repo 29) | Two iOS repos exist; check the docs for which one is current |
| [PaystackOSS/openapi](https://github.com/PaystackOSS/openapi) | Paystack's OpenAPI specification, with a `src` directory, generated `dist` output and Spectral and vacuum lint configs | MIT | 2026-12-17 | 27 | Very relevant to Okavango's OpenAPI work (#15): good example of keeping a spec source and lint rules in one repo |

Paystack also has a Ruby client,
[PaystackOSS/paystack-ruby](https://github.com/PaystackOSS/paystack-ruby)
(MIT, 2 stars, pushed 2026-07-16).

### Flutterwave SDKs

Official developer docs: [developer.flutterwave.com](https://developer.flutterwave.com/docs/quickstart).
The SDKs live in the `Flutterwave` GitHub org.

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [Flutterwave/Node-v3](https://github.com/Flutterwave/Node-v3) | Official Node library for Flutterwave for Business v3 APIs. npm package [flutterwave-node-v3](https://www.npmjs.com/package/flutterwave-node-v3) | MIT | 2026-06-17 (npm 1.4.1 same day) | 49 | Broad API coverage: collections, payouts, subscriptions, disputes, bills and BVN/account resolution |
| [Flutterwave/PHP-v3](https://github.com/Flutterwave/PHP-v3) | Official PHP library for v3 APIs | MIT | 2026-10-29 | 25 | Official PHP reference |
| [Flutterwave/Python-v2](https://github.com/Flutterwave/Python-v2) | Official Python library for v2 APIs | MIT | 2026-06-18 | 27 | Note the name is v2 while Node and PHP are v3; check feature parity before relying on it |
| [Flutterwave/React-v3](https://github.com/Flutterwave/React-v3) | Official React library for v3 payments. npm package [flutterwave-react-v3](https://www.npmjs.com/package/flutterwave-react-v3) | MIT | 2026-03-16 (npm 1.3.3 on 2026-02-11) | 28 | Frontend checkout pattern |
| [Flutterwave/React-Native](https://github.com/Flutterwave/React-Native) | Official React Native library for v2 and v3 APIs | MIT | 2025-10-22 | 17 | Mobile integration reference |

Mobile SDK repos have weaker licence metadata: `Flutterwave/AndroidSDK` reports
no licence and `Flutterwave/iOS-v3` reports Other. Check before reuse.

### M-Pesa Daraja SDKs

Official Daraja portal: [developer.safaricom.co.ke](https://developer.safaricom.co.ke/).
The repos are in the Safaricom GitHub org, but most have not been updated
since 2023-2024.

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [safaricom/mpesa-node-library](https://github.com/safaricom/mpesa-node-library) | Node.js M-Pesa REST API library. README says `npm i mpesa-node` | Apache-2.0 | 2024-06-26 | 181 | Best-licensed official repo; useful for STK and C2B callback patterns |
| [safaricom/mpesa-php-sdk](https://github.com/safaricom/mpesa-php-sdk) | PHP SDK for M-Pesa REST APIs | None reported | 2024-06-02 | 198 | Most-starred Daraja repo, but no licence means reference only |
| [safaricom/mpesa-java-sdk](https://github.com/safaricom/mpesa-java-sdk) | Java library for M-Pesa REST APIs | None reported | 2023-08-31 | 45 | Reference only; no licence |
| [safaricom/android-daraja-sdk](https://github.com/safaricom/android-daraja-sdk) | Android M-Pesa SDK | MIT | 2023-08-31 | 39 | Mobile integration reference |
| [safaricom/mpesa-py](https://github.com/safaricom/mpesa-py) | Python M-Pesa Daraja wrapper. Its own description calls it an unofficial wrapper despite living in the Safaricom org | MIT | 2023-01-19 | 30 | Useful reference, but confirm status before treating it as official |

Because the official repos are stale and inconsistently licensed, Okavango's
M-Pesa adapter should follow the Daraja documentation and test against the
sandbox rather than depending on these libraries.

### MTN MoMo SDKs

Official MoMo developer portal: [momodeveloper.mtn.com](https://momodeveloper.mtn.com/).
MTN's developer community has a [MoMo SDKs page](https://momodevelopercommunity.mtn.com/product-updates/momo-sdks-133)
that describes Java, PHP, Android, JavaScript and Node.js SDKs. The `sparkplug`
repos below all carry a notice that they are no longer actively maintained as
of 2025-07-14.

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [sparkplug/momoapi-node](https://github.com/sparkplug/momoapi-node) | MTN MoMo API client for Node/TypeScript | MIT | 2025-07-14 | 64 | Read for API flow examples; not maintained |
| [sparkplug/momoapi-python](https://github.com/sparkplug/momoapi-python) | MTN MoMo API client for Python | MIT | 2025-07-14 | 51 | Read for API flow examples; not maintained |
| [sparkplug/momoapi-php](https://github.com/sparkplug/momoapi-php) | MTN MoMo API client for PHP | MIT | 2025-07-14 | 21 | Read for API flow examples; not maintained |
| [sparkplug/momoapi-java](https://github.com/sparkplug/momoapi-java) | MTN MoMo API client for Java | MIT | 2025-07-14 | 12 | Read for API flow examples; not maintained |

Newer community alternatives covering MTN MoMo are listed under
[community unified payment SDKs](#community-unified-payment-sdks).

### Airtel Money SDKs

Official Airtel Africa developer portal: [developers.airtel.africa](https://developers.airtel.africa/).
No official Airtel GitHub org or official SDK repo was found in this pass.
These are community libraries.

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [Chizzoz/airtel-money-expressjs](https://github.com/Chizzoz/airtel-money-expressjs) | ExpressJS client for Airtel Money collection and other endpoints | CC-BY-4.0 | 2024-02-11 | 23 | CC-BY is a content licence, not a typical software licence; check with the author before reusing code |
| [osenco/airtel](https://github.com/osenco/airtel) | PHP SDK for Airtel Money | MIT | 2021-08-02 | 32 | Reference for Airtel authentication and collection calls; old |
| [mtvbrianking/laravel-airtel-money](https://github.com/mtvbrianking/laravel-airtel-money) | Laravel integration for Airtel Money | MIT | 2025-11-19 | 1 | More recent Laravel reference |
| [ben041/Airtel-Money-SDK](https://github.com/ben041/Airtel-Money-SDK) | Python SDK for Airtel Money collections, status checks and disbursements | MIT | 2026-02-09 | 0 | Python reference; very small and new |

Verify all Airtel endpoints against the official developer portal.

### Hubtel SDKs

Official developer docs: [developers.hubtel.com](https://developers.hubtel.com/).
The repos are in the `hubtel` GitHub org, but most lack a usable licence.

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [hubtel/hubtel-mobile-ios-merchant-checkout-sdk](https://github.com/hubtel/hubtel-mobile-ios-merchant-checkout-sdk) | iOS merchant checkout SDK | MIT | 2025-06-01 | 2 | The only Hubtel SDK repo found with a clear MIT licence |
| [hubtel/hubtel-web-merchant-checkout-sdk](https://github.com/hubtel/hubtel-web-merchant-checkout-sdk) | Web checkout SDK (redirect, iframe and modal methods) | None reported | 2026-02-26 | 1 | Learn the integration flow only; no licence file found |
| [hubtel/hubtel-mobile-android-merchant-checkout-sdk](https://github.com/hubtel/hubtel-mobile-android-merchant-checkout-sdk) | Android merchant checkout SDK | None reported | 2026-07-10 | 2 | Reference only; no licence file found |
| [hubtel/hubtel-mobile-flutter-merchant-checkout-sdk](https://github.com/hubtel/hubtel-mobile-flutter-merchant-checkout-sdk) | Flutter merchant checkout SDK | Other; `LICENSE` is a placeholder ("TODO: Add your license here.") | 2026-07-13 | 2 | Not usable as licensed code; treat as unlicensed |

### Pesapal SDKs

Official developer portal: [developer.pesapal.com](https://developer.pesapal.com/).
The portal lists sample and community integrations. The `Pesapal-Ltd` GitHub
org has 8 public repos, including unlicensed samples; no licensed official
server SDK was found.

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [Pesapal-Ltd/sample_api3](https://github.com/Pesapal-Ltd/sample_api3) | Official PHP sample for API 3 | None reported | 2022-09-20 | 6 | Official integration flow, but no licence; reference only |
| [Pesapal-Ltd/Sample_Api3_node](https://github.com/Pesapal-Ltd/Sample_Api3_node) | Official Node sample for API 3 | None reported | 2024-09-27 | 1 | Reference only; no licence |
| [codrone/pesapal-node-sdk](https://github.com/codrone/pesapal-node-sdk) | Community TypeScript SDK published as npm package `pesapal-v3-node`. Repo metadata says MIT; `package.json` says ISC | MIT per GitHub; ISC in package.json | 2026-05-10 | 2 | Community implementation with conflicting licence metadata; clarify before reuse |
| [otim-otim/pesapal-node-sdk](https://github.com/otim-otim/pesapal-node-sdk) | Community TypeScript SDK. npm package [pesapal-node-sdk](https://www.npmjs.com/package/pesapal-node-sdk). `package.json` and npm say MIT; repo has no licence file | MIT in package.json and npm; none reported by GitHub | 2026-10-19 (npm 3.1.1 same day) | 0 | Same caveat: useful code, unclear repo licence |

### IntaSend SDKs

Official developer docs: [developers.intasend.com](https://developers.intasend.com/).
The official `IntaSend` GitHub org publishes SDKs with different licences.

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [IntaSend/intasend-python](https://github.com/IntaSend/intasend-python) | Python SDK for the IntaSend payment gateway | MIT | 2025-05-07 | 5 | Official Python SDK; readable example of checkout and payout calls |
| [IntaSend/intasend-node](https://github.com/IntaSend/intasend-node) | Node.js SDK | AGPL-3.0 | 2024-10-16 | 3 | Strong copyleft; do not copy into permissive code without checking obligations |
| [IntaSend/intasend-php](https://github.com/IntaSend/intasend-php) | PHP SDK | None reported | 2024-10-02 | 6 | Reference only; no licence file found |
| [IntaSend/intasend-woocommerce](https://github.com/IntaSend/intasend-woocommerce) | WooCommerce plugin | GPL-3.0 | 2026-12-02 | 1 | Plugin integration example; copyleft |

### PayFast and Yoco SDKs

PayFast docs: [developers.payfast.co.za/docs](https://developers.payfast.co.za/docs).
Yoco docs: [developer.yoco.com](https://developer.yoco.com/).

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [Payfast/payfast-php-sdk](https://github.com/Payfast/payfast-php-sdk) | Official PayFast PHP SDK | MIT | 2024-02-28 | 34 | Official server SDK; useful for signature and form integration patterns |
| [Payfast/woocommerce-gateway](https://github.com/Payfast/woocommerce-gateway) | Official WooCommerce payment plugin | GPL-3.0 | 2026-08-04 | 18 | Shows the integration is maintained; GPL |
| [YocoOpen/yoco-web-sdk-sample-php](https://github.com/YocoOpen/yoco-web-sdk-sample-php) | Yoco Web SDK sample implementation in PHP, with inline and popup demos | MIT | 2021-08-13 | 8 | Reference for Yoco's Web SDK flow |
| [YocoOpen/yoco-web-sdk-sample-react](https://github.com/YocoOpen/yoco-web-sdk-sample-react) | Yoco Web SDK sample integration in React (frontend only) | MIT | 2022-05-06 | 2 | Frontend reference |
| [sonnenglas/yoco-php-sdk](https://github.com/sonnenglas/yoco-php-sdk) | Community PHP SDK for Yoco | MIT | 2026-12-18 | 2 | Recent community SDK; small |

The Yoco sample README links to client libraries
`YocoOpen/yoco-php` and `YocoOpen/yoco-php-laravel`, but both returned 404 on
2026-12-24. Treat Yoco server libraries as unavailable or private and check
developer.yoco.com for the current supported integration.

### Community unified payment SDKs

These projects try to put several providers behind one interface. They are
young and have small adoption, but they are useful design references for
Okavango's adapter boundaries.

| Project | What it is | Licence | Last activity | Stars | What we can learn or reuse |
| --- | --- | --- | --- | --- | --- |
| [wkambale/pymomo](https://github.com/wkambale/pymomo) | Strictly typed Python SDK for MTN MoMo, Airtel Money, Wave, Safaricom M-Pesa, Paystack, Flutterwave and Orange Money, with synchronous and asynchronous clients, token caching, webhook verification and a `PaymentRouter`. PyPI package [py-momo-sdk](https://pypi.org/project/py-momo-sdk/) | MIT | 2026-12-10 (PyPI 1.3.3 on 2026-11-28) | 36 | Closest to Okavango's multi-provider idea. Study the provider interface and router design; project is about six months old with one maintainer |
| [wkambale/jsmomo](https://github.com/wkambale/jsmomo) | TypeScript/JavaScript sibling of pymomo. npm package [js-momo-sdk](https://www.npmjs.com/package/js-momo-sdk) | MIT | 2026-12-18 (npm 1.3.0 on 2026-12-17) | 4 | Same design in TypeScript; very new |
| [siyegs/pay-kit](https://github.com/siyegs/pay-kit) | Typed TypeScript SDK over Paystack and Flutterwave: charge, verify, refund, payout, split and webhook checks. npm package [@siyegs/pay-kit](https://www.npmjs.com/package/@siyegs/pay-kit) | MIT | 2026-08-09 (npm 0.11.1 same day) | 12 | Unified interface across two PSPs; still 0.x |
| [Flying-Tea-Squad/paykit-go](https://github.com/Flying-Tea-Squad/paykit-go) | Unified Go SDK for Kenyan providers including M-Pesa, Airtel Money, Pesapal and Flutterwave | MIT | 2026-12-16 | 2 | Go reference for a Kenyan multi-provider interface |

## 4. What we can reuse and what is missing

### Reuse candidates

- **South Africa ID:** `rsa-id-number` (Python, MIT) and
  `south-african-id-validator` (TypeScript, MIT) are the cleanest MIT options;
  `idnumbers` (MIT) and `python-stdnum` (LGPL-2.1) also cover ZA. Compare their
  results on shared test vectors and cite an official SA source in Okavango's
  own rules.
- **Nigeria:** `naija-id` (MIT) is the broadest utility; `idnumbers` (MIT)
  covers NIN validation in Python and JS; NUBAN check-digit implementations
  exist in TypeScript, Rust and Go. Check the rules against CBN and NIMC
  sources before publishing a validator.
- **Kenya:** `kenya-utils` (MIT) covers national ID format, KRA PIN and phone.
  No maintained Python national ID library was found.
- **Ghana, Uganda, Botswana:** no well-adopted, sourced validator was found.
  This is an opportunity for small, sourced Okavango validators with test
  vectors. Do not build on the generated repos without checking the issuer
  rules.
- **Phone numbers:** use `libphonenumber-js` (MIT) or
  `python-phonenumbers` (Apache-2.0).
- **Payment adapters:** follow official provider docs and write typed adapters
  rather than vendoring SDKs. If we reuse code, prefer MIT/Apache-2.0 repos
  with a clear licence file. Avoid copying code from unlicensed repos, and
  review AGPL/GPL/LGPL obligations before reuse.
- **OpenAPI:** Paystack's `openapi` repo is a good model for splitting a large
  specification into maintainable source files.

### Gaps

- No shared test-vector set across the six countries. Libraries disagree or
  remain silent on formats, especially for Botswana, Uganda and Ghana.
- No official Airtel Money SDK and no licensed official Pesapal server SDK
  were found. MTN's linked Sparkplug SDKs are unmaintained, leaving community
  wrappers as the only active code.
- Hubtel and Safaricom have official repos, but licence files are missing or
  placeholder. That blocks code reuse even when the integration docs are good.
- Mojaloop is not a provider adapter target. If a country scheme using
  Mojaloop becomes relevant, evaluate it separately as scheme infrastructure.

### Open questions

- Which official documents define the Botswana Omang and Uganda NIN formats
  and checks? Neither was linked from the libraries we found.
- Does the Ghana NIA publish a check-digit algorithm, or only the card layout?
  The libraries claim it does not; confirm with the issuer.
- Which Paystack iOS repo is canonical for new integrations, and is the
  Python Flutterwave SDK (v2) still intended for new projects while Node and
  PHP are on v3?
- Do we want to reuse an existing validator library, or ship our own rules with
  source links and test vectors? This research suggests reuse only after the
  rules are verified.

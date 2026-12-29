# Technology for the shared backend

> **Status: proposal for discussion. Nothing is decided.** The group chooses in [Discussions](https://github.com/okavang0/Okavango/discussions), after at least five days. This page is for [issue #25](https://github.com/okavang0/Okavango/issues/25). Anyone can correct it or add a column.

Checked on 2026-12-22. *Opinion* marks judgement. *Tested* marks something we ran ourselves, and the code is in [stack-research](stack-research/README.md). We did not measure speed or real hosting bills.

## In short

- **All five languages can do this job.** Smile ID, Didit and Dojah have [SDKs for the first four](#comparison). Rust would call them over plain HTTP.
- **The hard part is the promise to store nothing.** We [tested a way to keep it](#storing-nothing-while-waiting-for-a-result), including against one provider's sandbox.
- **Suggestion:** TypeScript with Hono first, Python with FastAPI second. [Why](#suggestion).

## What the backend must do

These rules are proposals too. They come from how the providers work today.

1. **Store no ID numbers, selfies or results.**
2. **Never resend a new check automatically.** Smile ID's own SDKs don't, "because [a retry could create a duplicate job][smile-errors]".
3. **Don't trust a webhook's result until it is proven.** Smile ID signs [the time, the partner ID and a fixed word][smile-webhooks], not the result. Didit's simplest signature is deprecated and [doesn't cover the result][didit-webhooks]. In those cases, fetch the result from the provider.
4. **Never log or repeat ID numbers.** They appear in places that are easy to miss:
   - Dojah's South African lookup [puts the number in the web address][dojah-za].
   - Smile ID's webhook [contains the number and personal details][smile-payload].
   - FastAPI's default error message sends a badly formatted ID number back to the caller (*Tested*).
5. **Give every provider's answer the same shape.** That shape is being designed in [#14](https://github.com/okavang0/Okavango/issues/14), and the API contract in [#15](https://github.com/okavang0/Okavango/issues/15).

Some checks answer at once, such as [Dojah's South African lookup][dojah-za]. Those need no webhook, so a first version could start there.

## Comparison

| Criterion | TypeScript (Node.js) | Python | PHP | Go | Rust |
|---|---|---|---|---|---|
| Developer familiarity and onboarding | Unknown for our group | Unknown for our group | Unknown for our group | Unknown for our group | Unknown for our group |
| HTTP APIs and OpenAPI support | [Hono][hono-openapi] writes the contract from the routes. So does [Fastify][fastify-swagger] | [FastAPI][fastapi-features] writes it, [webhooks included][fastapi-webhooks] | [API Platform][api-platform] writes it. Laravel needs an add-on such as [Scramble][scramble] | [Huma][huma] writes it | [utoipa][utoipa] writes the contract from annotated [axum][axum] routes |
| Validation and type safety | Zod checks input. The compiler checks types. Node.js runs TypeScript but [doesn't check types][node-ts], so CI must run the compiler | [Pydantic][pydantic] checks input. [mypy][mypy] checks types, as a separate tool | [Laravel][laravel-validation] checks input. [PHPStan][phpstan] checks types, as a separate tool | The compiler checks types. Huma checks input | The compiler checks types and serde checks the shape. Format rules need hand-written checks or a crate: utoipa only describes them |
| Provider SDKs / HTTP integrations | [Smile ID][smile-sdks], [Didit][didit-sdks], [Dojah][dojah-sdks] | [Smile ID][smile-sdks], [Didit][didit-sdks], [Dojah][dojah-sdks] | [Smile ID][smile-sdks], [Didit][didit-sdks], [Dojah][dojah-sdks] | [Smile ID][smile-sdks], [Didit][didit-sdks], [Dojah][dojah-sdks] | No Didit SDK. Smile ID has [a crate it says is not released yet][smile-rust]. We found no Dojah one |
| Async verification and webhooks | HMAC and [encryption][node-crypto] built in | HMAC built in. Encryption needs [a package][py-crypto] | HMAC built in. Encryption through [the OpenSSL extension][php-crypto] | HMAC and [encryption][go-crypto] built in | [HMAC][rust-hmac] and [encryption][rust-aes] through crates |
| Security and dependency maintenance | 8 packages with Hono, 56 with Fastify (*Tested*). Version 26 supported until [April 2029][node-releases] | 20 packages (*Tested*). Version 3.15 supported until [October 2031][py-versions] | 79 packages with Laravel and Scramble (*Tested*). Version 8.6 gets security fixes until [December 2030][php-versions] | 1 package (*Tested*). A version is supported until [two newer ones exist][go-releases] | 54 crates for the example, 135 with an HTTP client and encryption (*Tested*). Only the [newest stable release][rust-security] gets security fixes, and one ships [every six weeks][rust-releases] |
| Tests, CI and documentation | [Test runner][node-test] built in | [Test client][fastapi-testing] in FastAPI, used with pytest | [Pest and PHPUnit][laravel-testing] come with Laravel | [Testing][go-testing] built in | `cargo test` built in |
| Deployment, operating costs and portability | See [hosting](#hosting) | See [hosting](#hosting) | See [hosting](#hosting) | See [hosting](#hosting) | See [hosting](#hosting) |
| Overall trade-offs | *Opinion:* catches many mistakes with few packages. Needs an extra linter to do it | *Opinion:* very good API tools. The default error message must be changed | *Opinion:* catches the most without an extra linter, if functions are marked. Brings the most packages | *Opinion:* the fewest packages. Its checker caught the fewest mistakes | *Opinion:* catches a lot without an extra linter. No provider SDK to lean on, and the default error message must be changed |

Each has a tool that finds unsafe packages: `npm audit`, [pip-audit][pip-audit], [`composer audit`][composer], [govulncheck][govulncheck] and [`cargo audit`][cargo-audit]. GitHub's [Dependabot][dependabot] can propose updates for all five.

**The Rust column** has a runnable [example of the project structure](stack-research/rust/README.md). Anything else is welcome as a new column with the same nine rows.

### Which language catches mistakes?

Many of us build with AI, so people will often review code they did not write. We wrote the same small piece of code in each language, then made the same nine mistakes one at a time. "Yes" means the usual checker found it. "Linter" means only an extra linter did: typescript-eslint for TypeScript and golangci-lint for Go, both with stricter rules switched on.

| Mistake (*Tested*) | TypeScript | Python | PHP | Go | Rust |
|---|---|---|---|---|---|
| Misspelt field | Yes | Yes | Yes | Yes | Yes |
| Forgotten status | Yes | Yes | Yes | Linter | Yes |
| Missing customer not checked | Yes | Yes | Yes | No | Yes |
| ID number sent as a number, not text | Yes | Yes | Yes | Yes | Yes |
| Failed delivery ignored | Linter | Yes | Yes, if the function is marked `#[\NoDiscard]` | Linter | Yes, with warnings treated as errors |
| Required field left out | Yes | Yes | Yes | Linter | Yes |
| Status that does not exist | Yes | Yes | Yes | No | Yes |
| ID number and reference swapped | No | No | No | No | No |
| Provider's answer not checked | Linter | No | Yes | No | Not comparable ‡ |
| **Found by the usual checker** | **6 of 9** | **7 of 9** | **8 of 9** | **2 of 9** | **7 of 8** (6 of 8 if warnings are allowed) |
| **Found with the extra linter** | **8 of 9** | None used | None used | **5 of 9** | **7 of 8** with Clippy pedantic |

‡ In Rust the one-line way to read an answer, with serde, still checks it while running, so the mistake could not be written the same way. Do not compare Rust's score "of 8" directly with the others "of 9". Every language misses the swap because the test passes both values as plain text. Giving each its own type lets the checker catch it: a branded type in TypeScript, `NewType` in Python, a defined type in Go or a newtype in Rust, as the [example](stack-research/rust/README.md) does. We tried the first three in small separate tests (TypeScript 7, mypy 2.5 and `go vet`), not in PHP.

This is a small test with mistakes we chose, so treat 7 and 8 as equal. No checker replaces tests or a careful reviewer.

### Hosting

| | TypeScript with Hono | Python with FastAPI | PHP with Laravel | Go with Huma | Rust with axum |
|---|---|---|---|---|---|
| Google Cloud Run | [Yes][cloudrun] | [Yes][cloudrun-fastapi] | [Yes, up to PHP 8.5][cloudrun-php] | [Yes][cloudrun-go] | [Yes, as a container][cloudrun-container] |
| AWS Lambda, [web functions][lambda-web] (ordinary web servers) | [Yes, with an official sample][lambda-web-samples] | [Python 3.15 in preview][lambda-web-runtimes], not for production yet | [Not listed][lambda-web-runtimes] | [Not listed][lambda-web-runtimes] | [Not listed][lambda-web-runtimes] |
| AWS Lambda, event functions | [Yes, with an adapter][hono-lambda] | [Yes, with an adapter][lambda-adapter] | [Yes, with an adapter][lambda-adapter] | [Yes][lambda-go], with an adapter for web requests | [Yes][lambda-rust] |
| Cloudflare Workers | [Yes][workers-hono] | [Yes][workers-fastapi] | [Not listed][workers] | [Only as WebAssembly][workers] | [Yes, as WebAssembly][workers-rust]; not every crate builds there |

"Not listed" means the host's page doesn't offer it, not that it is impossible. We read these pages but have not deployed to any of them.

**Cost.** Lambda's event functions have a free tier of [a million requests a month][lambda-price]. Its web functions charge for [the processor time used, plus requests and memory][lambda-price], which may suit a service that mostly waits. Cloudflare Workers has [a free plan, and a paid plan from 5 US dollars a month][workers-price]. Google Cloud Run has a [Johannesburg region][cloudrun-regions], which may matter for rules on sending data abroad. Where data may go is a legal question for each country.

## One realistic design for each language

The steps are the same everywhere:

1. The app sends a country, an ID type, an ID number and its own reference.
2. The core checks the format, then calls one provider adapter.
3. The adapter turns the provider's answer into the shared result.
4. If the answer comes later, the core gives the app a [sealed receipt](#storing-nothing-while-waiting-for-a-result). It then receives the provider's webhook, proves it, and sends a signed one to the app.
5. Reading a status may be retried. A new check may not.

| | TypeScript (Node.js) | Python | PHP | Go | Rust |
|---|---|---|---|---|---|
| Web framework | Hono 5 | FastAPI 0.168 | Laravel 13 | Huma 2 | axum 0.8 |
| API contract | `@hono/zod-openapi` 1 | Built in | Scramble 0.13 | Built in | `utoipa` 6 with `utoipa-axum` |
| Calling providers | `fetch`, built in | HTTPX 0.29 | Laravel HTTP client | `net/http`, built in | reqwest 0.13 |
| Signing webhooks | `node:crypto` | `hmac` | `hash_hmac` | `crypto/hmac` | `hmac` 0.13 with `sha2` |
| Sealing | `node:crypto` | `cryptography` 51 | `openssl_encrypt` | `crypto/cipher` | `aes-gcm` 0.11 |
| Checks in CI | TypeScript 7, and typescript-eslint 8 with TypeScript 6 | mypy 2 | PHPStan 2 | `go vet` and golangci-lint 2 | `cargo clippy` |
| Main limitation | The linter [doesn't support TypeScript 7 yet][ts-eslint] | FastAPI's default error message can leak an ID number (*Tested*) | Usual background jobs [save the job in a queue][laravel-queues], which here could hold an ID number | Several mistakes pass its checkers | axum's default error message can leak an ID number (*Tested*) |

Versions were current on 2026-12-22 and will date quickly. TypeScript 7 is the newest, but the linter needs 6.

*Tested:* we ran a small Hono service and a small FastAPI service. Both accepted a good request, refused five bad ones, and wrote an OpenAPI 3.1 contract that includes the webhook. We did not run Laravel or Huma services. The [Rust example](stack-research/rust/README.md), tested on 2026-12-23, accepts a good request, refuses bad ones and writes an OpenAPI 3.1 contract without the webhook.

*Opinion:* start with plain HTTP calls to providers instead of their SDKs. It keeps the core small and makes every adapter look alike.

For signed webhooks to apps, [Standard Webhooks][standard-webhooks] is an open format with code for the first four languages and [Rust][standard-webhooks-rust].

## Storing nothing while waiting for a result

Most systems save a request so they can retry it, and keep a table that says whose check it was. Here is a way to avoid both:

1. **A sealed reference.** The core encrypts the app's reference, a random check ID and an expiry time. The sealed text never contains the ID number. It travels to the provider and comes back with the webhook.
2. **The provider does the waiting.** The core tells the provider "received" only after the app has accepted the result. If the app is down, the provider sends it again. The same result can arrive twice, so each one carries the same `webhook-id`, which lets the app ignore repeats.
3. **Matching.** The core gives the provider the same random check ID, then compares the two when it fetches the result. Otherwise one customer's result could be sent to another.
4. **A sealed receipt for the app.** Providers stop retrying after a while: Smile ID after [about 15 minutes][smile-webhooks], Didit after [about 5][didit-webhooks]. We found no retries in [Dojah's guide][dojah-webhooks]. So the app also gets a receipt when it asks for a check. If it misses the result, it shows the receipt and the core asks the provider again. The app must keep the receipt safe, because it opens one result until it expires.

**Tested with a fake provider:** 19 tests pass. The core restarted between the request and the result, delivered to an app that was down for 15 minutes, and recovered a missed result from a receipt a day later (we moved the clock forward). It refused forged, damaged, expired, old and mixed-up messages, and provider answers it didn't know. We also removed 20 safety checks one at a time, and a test failed each time.

**Tested with Smile ID's sandbox,** using its official made-up person:

- The sealed reference came back unchanged in the webhook, and the signature was valid.
- The check ID came back too, when we sent it as Smile ID's `user_id`.
- With no webhook delivered, the receipt alone was enough to get the result.
- Just after a request, Smile ID can answer "not found" for a moment. The core should call that "pending", so the app asks again.

**What that does not prove:**

- **Other providers may differ.** Didit has [a field for our reference][didit-webhooks] and [a way to fetch a result later][didit-session]. We have not tested either, or whether the field takes a sealed reference. Smile ID was one product in a sandbox, not the live service.
- **The provider still stores data.** Okavango can keep nothing, but it cannot promise that for the provider.
- **It is not a security review.** A security professional must check the design before it handles real ID numbers. The test does not cover:
  - storing and changing the secret key. If it is lost, every open receipt is lost too
  - checking which app is asking, or what happens if a receipt is stolen
  - encryption in transit
  - keeping ID numbers out of logs and crash reports
  - an app that sends the same reference twice, or never receives its receipt

## Suggestion

**TypeScript with Hono first. Python with FastAPI second.** The facts below are sourced or tested. How much each one matters is judgement.

- **It catches mistakes well:** 8 of 9 with its extra linter, 6 without. PHP reaches 8 without one.
- **It brings few packages:** 8, against 20 for Python and 79 for PHP. Only Go has fewer.
- **It has official pages for every host we checked,** including Lambda's new web functions.

**Why not the others, for now**

- **Python:** close behind, with 7 of 9 and very good API tools. Two things need care: the default error message, and Lambda, where it needs an adapter or a preview version. If the group prefers Python, it is a good choice.
- **PHP:** the best checker in our test. It brings the most packages and has fewer hosting options.
- **Rust:** no released provider SDK that we found, so we would write and maintain request signing ourselves. It is worth a spike if several of us write it.
- **Go:** the fewest packages by far. Its checkers caught 5 of 9, which matters if AI writes much of the code.

**What would change this:** the group's own experience. We have not asked, and a language people know well can matter more than anything on this page.

**To make the choice easier to undo:** keep each country's ID rules in data files such as JSON, and test the running service against the API contract. Then another language could take over later. We have not tested this part. In those rules, write `[0-9]` and not `\d`: in FastAPI, `\d` also accepts digits from other scripts, such as Arabic ones (*Tested*).

**If the group is split:** build one fuller mock service in each of the top two, with fake data only, and compare the effort, tests and deployment.

## Still unknown

- Whether Didit and Dojah return a sealed reference unchanged, and how long it may be
- What each provider stores, and for how long
- Real hosting costs and speed
- How Youverify, VerifyNow, OmniCheck and Incode handle webhooks
- Why [Ballerine][ballerine], the closest open-source project we found, was archived in November 2026

## Before issue #25 can close

1. Others add or correct evidence here.
2. A proposal goes to Discussions for at least five days.
3. The maintainers record the choice, the reasons and the rejected options on this page.

## Contributions

| Part | By |
|---|---|
| First comparison and tests | @ccarrott, with AI help |
| Rust column and example | @coleRodneyMigisha, with AI help. @ccarrott got the same mistake and package counts in their own tests on Windows |

[smile-sdks]: https://docs.usesmileid.com/developer-resources/sdks/server-side
[utoipa]: https://docs.rs/utoipa/latest/utoipa/
[axum]: https://docs.rs/axum/latest/axum/
[smile-rust]: https://crates.io/crates/usesmileid
[rust-hmac]: https://docs.rs/hmac
[rust-aes]: https://docs.rs/aes-gcm
[rust-security]: https://www.rust-lang.org/policies/security
[rust-releases]: https://doc.rust-lang.org/book/appendix-07-nightly-rust.html
[cargo-audit]: https://github.com/rustsec/rustsec/tree/main/cargo-audit
[cloudrun-container]: https://docs.cloud.google.com/run/docs/container-contract
[lambda-rust]: https://docs.aws.amazon.com/lambda/latest/dg/lambda-rust.html
[workers-rust]: https://developers.cloudflare.com/workers/languages/rust/
[standard-webhooks-rust]: https://github.com/standard-webhooks/standard-webhooks/tree/main/libraries/rust
[smile-errors]: https://docs.usesmileid.com/developer-resources/sdks/server-side/error-handling
[smile-webhooks]: https://docs.usesmileid.com/developer-resources/essentials/verification-webhooks/receive-webhooks
[smile-payload]: https://docs.usesmileid.com/developer-resources/essentials/verification-webhooks/webhook-types/enhanced-kyc
[didit-sdks]: https://docs.didit.me/integration/server-sdks/overview
[didit-webhooks]: https://docs.didit.me/integration/webhooks
[dojah-sdks]: https://docs.dojah.io/api-reference/widget-sdks/choosing-an-sdk
[dojah-webhooks]: https://docs.dojah.io/api-reference/core-concepts/webhooks-signatures
[dojah-za]: https://docs.dojah.io/api-reference/individual-verification/south-africa/national-id
[standard-webhooks]: https://github.com/standard-webhooks/standard-webhooks
[ballerine]: https://github.com/ballerine-io/ballerine
[fastify-swagger]: https://github.com/fastify/fastify-swagger
[node-ts]: https://nodejs.org/api/typescript.html
[node-crypto]: https://nodejs.org/api/crypto.html
[node-test]: https://nodejs.org/api/test.html
[node-releases]: https://github.com/nodejs/Release
[fastapi-features]: https://fastapi.tiangolo.com/features/
[fastapi-webhooks]: https://fastapi.tiangolo.com/advanced/openapi-webhooks/
[fastapi-testing]: https://fastapi.tiangolo.com/tutorial/testing/
[pydantic]: https://pydantic.dev/docs/validation/latest/get-started/
[mypy]: https://mypy.readthedocs.io/en/stable/getting_started.html
[py-crypto]: https://cryptography.io/en/latest/hazmat/primitives/aead/
[py-versions]: https://devguide.python.org/versions/
[pip-audit]: https://github.com/pypa/pip-audit
[api-platform]: https://api-platform.com/docs/core/openapi/
[scramble]: https://packagist.org/packages/dedoc/scramble
[laravel-validation]: https://laravel.com/docs/13.x/validation
[laravel-testing]: https://laravel.com/docs/13.x/testing
[phpstan]: https://phpstan.org/user-guide/getting-started
[php-crypto]: https://www.php.net/manual/en/function.openssl-encrypt.php
[php-versions]: https://www.php.net/supported-versions.php
[composer]: https://getcomposer.org/doc/03-cli.md
[huma]: https://huma.rocks/
[go-crypto]: https://pkg.go.dev/crypto/cipher
[go-testing]: https://pkg.go.dev/testing
[go-releases]: https://go.dev/doc/devel/release
[govulncheck]: https://go.dev/doc/tutorial/govulncheck
[dependabot]: https://docs.github.com/en/code-security/dependabot/ecosystems-supported-by-dependabot/supported-ecosystems-and-repositories
[lambda-price]: https://aws.amazon.com/lambda/pricing/
[cloudrun]: https://docs.cloud.google.com/run/docs/runtimes/function-runtimes
[cloudrun-php]: https://docs.cloud.google.com/run/docs/runtimes/php
[cloudrun-go]: https://docs.cloud.google.com/run/docs/runtimes/go
[cloudrun-regions]: https://docs.cloud.google.com/run/docs/locations
[workers]: https://developers.cloudflare.com/workers/languages/
[workers-price]: https://developers.cloudflare.com/workers/platform/pricing/
[didit-session]: https://docs.didit.me/sessions-api/retrieve-session
[hono-openapi]: https://hono.dev/examples/zod-openapi
[hono-lambda]: https://hono.dev/docs/getting-started/aws-lambda
[ts-eslint]: https://typescript-eslint.io/users/dependency-versions
[laravel-queues]: https://laravel.com/docs/13.x/queues
[lambda-web]: https://docs.aws.amazon.com/lambda/latest/dg/web-functions.html
[lambda-web-samples]: https://docs.aws.amazon.com/lambda/latest/dg/web-functions-samples.html
[lambda-web-runtimes]: https://docs.aws.amazon.com/lambda/latest/dg/web-functions-runtimes.html
[lambda-go]: https://docs.aws.amazon.com/lambda/latest/dg/lambda-golang.html
[lambda-adapter]: https://github.com/awslabs/aws-lambda-web-adapter
[cloudrun-fastapi]: https://docs.cloud.google.com/run/docs/quickstarts/build-and-deploy/deploy-python-fastapi-service
[workers-hono]: https://developers.cloudflare.com/workers/framework-guides/web-apps/more-web-frameworks/hono/
[workers-fastapi]: https://developers.cloudflare.com/workers/languages/python/packages/fastapi/

# Tests behind the technology page

Everything marked *Tested* in [technology-stack.md](../technology-stack.md) comes from these files. All data is made up. We ran them on Windows on 2026-12-22.

| File | What it shows | Needs |
|---|---|---|
| `store-nothing.test.mjs` | The core can pass results on without saving anything. Fake provider | Node.js |
| `break-checks.mjs` | Those tests notice when any of 20 safety checks is removed | Node.js |
| `smile-webhook.mjs` | Smile ID's sandbox returns our sealed reference | Node.js and a Smile ID sandbox key |
| `smile-receipt.mjs` | A missed result can be fetched with only the sealed receipt | Node.js and a Smile ID sandbox key |
| `catch-mistakes.py` | Which mistakes each language's checker finds | Python and the tools below |
| `mock-hono.mts`, `mock_fastapi.py`, `try-mocks.mjs` | Both services check input and write an API contract | Node.js, Python and the packages below |

## Store nothing

```sh
node --test store-nothing.test.mjs
node break-checks.mjs
```

All 19 tests pass. The second script removes 20 safety checks one at a time, and a test fails each time.

This tests the idea. It is not code to deploy: it runs on one computer without encryption in transit, and keeps the secret key in memory.

## Smile ID's sandbox

Put a **sandbox** key in a file outside the repo, with `SMILE_PARTNER_ID=` and `SMILE_SANDBOX_KEY=`. Then run:

```sh
node --env-file=/path/outside/the/repo/smile.env smile-receipt.mjs
```

The main lines we saw on 2026-12-22:

```text
smile-webhook.mjs
submit: 202 accepted | sealed length 135
reference field opens correctly: true
address reference opens correctly: true
our check ID in user_id: true | same job: true
signature valid: true
ID number in the webhook: true | personal fields present: 23

smile-receipt.mjs
submit: 202
asked again with only the receipt: {"http":200,"reference":"customer-1","status":"clear","sameCheck":true,"idNumberInAnswer":false}
```

In an earlier run, the first answer to `smile-receipt.mjs` was 404 `not_found`.

`smile-webhook.mjs` creates a temporary public address at webhook.site and deletes it afterwards. Anyone with that address could read what arrives, so never use it with real data or a live key.

## Mistakes

`python catch-mistakes.py <tools folder>` reads a `commands.json` in that folder. It says where each tool is:

```json
{
  "node_types": "/tools/node_modules/@types",
  "ts": ["node", "/tools/ts7/node_modules/typescript/bin/tsc"],
  "ts_extra": ["node", "/tools/node_modules/eslint/bin/eslint.js", "--config", "/tools/eslint.config.mjs"],
  "py": ["/tools/venv/bin/python", "-m", "mypy"],
  "go": ["go"],
  "go_extra": ["golangci-lint", "run", "--allow-parallel-runners", "--config", "/tools/golangci.yml", "./..."],
  "php": ["php", "-d", "memory_limit=1G", "/tools/vendor/phpstan/phpstan/phpstan.phar"]
}
```

| Language | Usual checker | Extra linter |
|---|---|---|
| TypeScript | TypeScript 7.1.2, `strict` | typescript-eslint 8.77.0, `strictTypeChecked`, with TypeScript 6.0.3 |
| Python | mypy 2.5.0, `--strict` | None. We also tried Pyright on "provider's answer not checked". It missed it too |
| PHP | PHPStan 2.4.1, level `max` | None |
| Go | Go 1.27.5, `go vet` | golangci-lint 2.16.0, the standard set plus `exhaustive`, `exhaustruct`, `nilnil`, `forcetypeassert` and `errchkjson` |

Limits:

- We wrote the code and chose the mistakes.
- PHP finds "failed delivery ignored" only because the function is marked `#[\NoDiscard]`.
- PHP's code still turns the status into an enum in "provider's answer not checked". The other three don't have that step.
- Go needs a fallback after a `switch`, so a forgotten status still compiles.
- Python would find "provider's answer not checked" while running if Pydantic read the answer.

## Packages

We installed each set and counted every package it brought in, without the checkers:

| Set | Packages |
|---|---|
| `hono @hono/node-server @hono/zod-openapi zod` | 8 |
| `fastify @fastify/swagger` | 56 |
| `fastapi httpx cryptography uvicorn` | 20 |
| `laravel/framework dedoc/scramble` | 79 |
| `github.com/danielgtaylor/huma/v2`, counting only modules built into the program | 1 |

These sets don't do exactly the same amount. Laravel, for example, includes many things we may never use.

## Rust

The Rust example, its mistake test and how to run them are in [rust/](rust/README.md). `cargo tree` counted 54 crates for the example and 135 after adding `reqwest` (with `json`), `hmac`, `sha2` and `aes-gcm`, on Linux, not counting our own crates.

## Mock services

```sh
npm install hono @hono/node-server @hono/zod-openapi zod
pip install fastapi uvicorn
node mock-hono.mts
uvicorn mock_fastapi:app --port 8792
node try-mocks.mjs
```

Both accept the good request and refuse five bad ones. FastAPI's error message repeats the ID number that was sent. Hono's did not in this test.

# A Rust backend: example structure

This is the code behind the Rust column in [technology-stack.md](../../technology-stack.md). It shows how a Rust backend could be laid out. **It is research code, not the product**, and Rust has not been chosen. All data is made up and the provider is a stand-in that makes no network call.

## Layout

```text
rust/
├── Cargo.toml              workspace: shared versions and lint rules
├── Cargo.lock              exact versions, so everyone builds the same thing
├── crates/
│   ├── core/               ID formats and shared types. No web server, no network
│   ├── providers/          one trait, and one file per provider once there are real ones
│   └── api/                HTTP only: routes, error replies, the API contract
│       ├── src/lib.rs      builds the router, so tests need no open port
│       ├── src/main.rs     opens the port
│       └── tests/http.rs   requests through the whole service
├── mistakes/clean.rs       the code the mistake test breaks
└── catch-mistakes.py       the mistake test
```

One [workspace](https://doc.rust-lang.org/cargo/reference/workspaces.html) holds several crates that share a lock file and settings. Inside each crate the files follow Cargo's [standard layout](https://doc.rust-lang.org/cargo/guide/project-layout.html). Dependencies point one way, `api` to `providers` to `core`, so the rules can be tested and reused without a server.

## Four patterns worth copying

**1. An ID number is its own type** ([newtype pattern](https://rust-lang.github.io/api-guidelines/type-safety.html)). The field is private, so code outside `core` can only get one by passing the format check. `Debug` hides it and there is no `Display`, so it cannot be printed by accident.

```rust
pub struct IdNumber(String);

impl fmt::Debug for IdNumber {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str("IdNumber(hidden)")
    }
}
```

The test run in the comparison missed "ID number and reference swapped" because both were plain text. With two types, as here, that swap does not compile.

**2. Error replies never quote the request.** `axum::Json` puts the bad value in its [rejection message](https://docs.rs/axum/latest/axum/extract/index.html): send a number where text is expected and the reply contains the number. A small wrapper keeps the status code and drops the text.

```rust
match Json::<T>::from_request(req, state).await {
    Ok(Json(value)) => Ok(Self(value)),
    Err(rejection) => Err(fail(rejection.status(), "invalid_request")),
}
```

**3. A provider is a trait.** Each real provider implements it, and tests pass in a stand-in. It uses [`impl Future` in traits](https://blog.rust-lang.org/2023/12/21/async-fn-rpit-in-traits/), so no extra crate is needed.

```rust
pub trait Provider: Send + Sync + 'static {
    fn verify(
        &self,
        country: Country,
        id_number: &IdNumber,
    ) -> impl Future<Output = Result<Status, Unavailable>> + Send;
}
```

**4. The contract comes from the code**, with [utoipa-axum](https://docs.rs/utoipa-axum/latest/utoipa_axum/). It describes input rules but does not enforce them, so `core` does the checking.

## Adding things

- **A country:** add it to `Country` and `CountryCode`, add its rule to `IdNumber::parse` with a source in `countries/`, and add valid and invalid fake examples to the tests. The compiler points at each `match` you have not updated.
- **A provider:** add a file in `providers` that implements `Provider`. Keep its request signing and answer types in that file.

## Run it

You need Rust (through [rustup](https://rustup.rs/)). We used 1.100.1.

```sh
cargo test
cargo clippy --all-targets -- -D warnings
cargo run -p okavango-api    # http://127.0.0.1:8793
python3 catch-mistakes.py    # takes a few minutes
```

```sh
curl -H 'content-type: application/json' \
  -d '{"country":"ZA","id_type":"NATIONAL_ID","id_number":"0000000000000","reference":"customer-1"}' \
  http://127.0.0.1:8793/verify
# {"reference":"customer-1","status":"clear"}
```

For CI, add [`cargo audit`](https://github.com/rustsec/rustsec/tree/main/cargo-audit) or [`cargo deny`](https://embarkstudios.github.io/cargo-deny/) to find unsafe or unwanted packages. The example is not part of this repo's CI.

## What it does not do

- No authentication or rate limit. It listens on this computer only.
- **No read timeout.** Half-sent and idle connections stay open, and enough of them stop new requests. A real service needs timeouts or a proxy in front.
- It also accepts two shapes the contract does not describe (a JSON array for the request, and `{"ZA":null}` for a choice). Every value is still checked.
- A caller who puts an ID number in `reference` gets it back. Only an exact copy of `id_number` is refused.
- No webhooks, sealed receipts or real provider. Those are the next things to try if Rust is shortlisted; [the JavaScript prototype](../README.md#store-nothing) shows what to port.
- Uganda's rule checks length and characters only, because [no official layout was found](../../../countries/ug/README.md).

## Sources

| Topic | Source |
|---|---|
| Workspaces | [Cargo reference](https://doc.rust-lang.org/cargo/reference/workspaces.html), [The Rust Book](https://doc.rust-lang.org/book/ch14-03-cargo-workspaces.html) |
| Package layout | [Cargo guide](https://doc.rust-lang.org/cargo/guide/project-layout.html) |
| Newtypes | [Rust API guidelines](https://rust-lang.github.io/api-guidelines/type-safety.html) |
| Web framework and extractors | [axum extractors](https://docs.rs/axum/latest/axum/extract/index.html), [axum examples](https://github.com/tokio-rs/axum/tree/main/examples) |
| API contract | [utoipa](https://docs.rs/utoipa/latest/utoipa/), [utoipa-axum](https://docs.rs/utoipa-axum/latest/utoipa_axum/) |
| Testing a router without a port | [tower `ServiceExt`](https://docs.rs/tower/latest/tower/trait.ServiceExt.html) |
| Linting | [Clippy](https://doc.rust-lang.org/clippy/) |

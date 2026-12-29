//! HTTP only: read the request, turn it into core types, call a provider, shape the reply.

use axum::{
    Json,
    extract::{DefaultBodyLimit, FromRequest, Request, State},
    http::StatusCode,
    routing::get,
};
use okavango_core::{Country, IdNumber, Reference, Status};
use okavango_providers::Provider;
use serde::{Deserialize, Serialize, de::DeserializeOwned};
use std::sync::Arc;
use utoipa::{OpenApi, ToSchema};
use utoipa_axum::{router::OpenApiRouter, routes};

#[derive(Deserialize, ToSchema)]
pub enum CountryCode {
    ZA,
    UG,
}

#[derive(Deserialize, ToSchema)]
pub enum IdType {
    #[serde(rename = "NATIONAL_ID")]
    NationalId,
}

/// The wire shape. It has no `Debug`, because it holds an unchecked ID number.
#[derive(Deserialize, ToSchema)]
#[serde(deny_unknown_fields)]
pub struct VerificationRequest {
    country: CountryCode,
    #[allow(dead_code)] // only one type so far; serde still checks it
    id_type: IdType,
    id_number: String,
    reference: String,
}

#[derive(Serialize, ToSchema)]
pub struct VerificationResult {
    reference: String,
    status: &'static str,
}

/// A fixed code. Nothing the caller sent goes into it.
#[derive(Serialize, ToSchema)]
pub struct Problem {
    error: &'static str,
}

type Failure = (StatusCode, Json<Problem>);

fn fail(status: StatusCode, error: &'static str) -> Failure {
    (status, Json(Problem { error }))
}

/// `axum::Json` quotes the bad value in its error reply, so a number sent as a
/// number comes straight back. This keeps the status code and drops the text.
struct SafeJson<T>(T);

impl<T: DeserializeOwned, S: Send + Sync> FromRequest<S> for SafeJson<T> {
    type Rejection = Failure;

    async fn from_request(req: Request, state: &S) -> Result<Self, Self::Rejection> {
        match Json::<T>::from_request(req, state).await {
            Ok(Json(value)) => Ok(Self(value)),
            Err(rejection) => Err(fail(rejection.status(), "invalid_request")),
        }
    }
}

#[utoipa::path(post, path = "/verify", request_body = VerificationRequest, responses(
    (status = 200, body = VerificationResult),
    (status = 400, body = Problem),
    (status = 413, body = Problem),
    (status = 415, body = Problem),
    (status = 422, body = Problem),
    (status = 502, body = Problem),
))]
async fn verify<P: Provider>(
    State(provider): State<Arc<P>>,
    SafeJson(ask): SafeJson<VerificationRequest>,
) -> Result<Json<VerificationResult>, Failure> {
    let unprocessable = |code| fail(StatusCode::UNPROCESSABLE_ENTITY, code);
    let country = match ask.country {
        CountryCode::ZA => Country::SouthAfrica,
        CountryCode::UG => Country::Uganda,
    };
    let id_number =
        IdNumber::parse(country, &ask.id_number).map_err(|_| unprocessable("invalid_id_number"))?;
    // The reference is echoed back, so it must not be the ID number sent again. This
    // catches that one slip only: the core cannot tell what else a caller puts there.
    if ask.reference == ask.id_number {
        return Err(unprocessable("invalid_reference"));
    }
    let reference =
        Reference::parse(&ask.reference).map_err(|_| unprocessable("invalid_reference"))?;
    let status = provider
        .verify(country, &id_number)
        .await
        .map_err(|_| fail(StatusCode::BAD_GATEWAY, "provider_unavailable"))?;
    Ok(Json(VerificationResult {
        reference: reference.as_str().to_owned(),
        status: match status {
            Status::Clear => "clear",
            Status::Review => "review",
            Status::Block => "block",
        },
    }))
}

#[derive(OpenApi)]
#[openapi()]
struct Doc;

/// The whole service. Tests call this directly, without opening a port.
pub fn app<P: Provider>(provider: P) -> axum::Router {
    let (router, contract) = OpenApiRouter::with_openapi(Doc::openapi())
        .routes(routes!(verify))
        .split_for_parts();
    router
        .route("/openapi.json", get(|| async move { Json(contract) }))
        .layer(DefaultBodyLimit::max(4096))
        .with_state(Arc::new(provider))
}

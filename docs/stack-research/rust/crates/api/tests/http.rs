use axum::{body::Body, http::Request};
use okavango_core::{Country, IdNumber, Status};
use okavango_providers::{Fake, Provider, Unavailable};
use tower::ServiceExt;

async fn post(body: &str) -> (u16, String) {
    let request = Request::post("/verify")
        .header("content-type", "application/json")
        .body(Body::from(body.to_owned()))
        .unwrap();
    let response = okavango_api::app(Fake).oneshot(request).await.unwrap();
    let status = response.status().as_u16();
    let bytes = axum::body::to_bytes(response.into_body(), 65536)
        .await
        .unwrap();
    (status, String::from_utf8(bytes.to_vec()).unwrap())
}

fn ask(id_number: &str) -> String {
    format!(
        r#"{{"country":"ZA","id_type":"NATIONAL_ID","id_number":{id_number},"reference":"customer-1"}}"#
    )
}

#[tokio::test]
async fn good_request() {
    let (status, body) = post(&ask(r#""0000000000000""#)).await;
    assert_eq!(status, 200);
    assert_eq!(body, r#"{"reference":"customer-1","status":"clear"}"#);
}

#[tokio::test]
async fn no_error_repeats_the_id_number() {
    let sent = [
        ask("1234567890123"),            // a number, not text
        ask(r#""123456789012X""#),       // wrong format
        r#"{"1234567890123":1}"#.into(), // unknown field
        r#"{"country":"1234567890123"}"#.into(),
    ];
    for body in sent {
        let (status, reply) = post(&body).await;
        assert_eq!(status, 422, "{body}");
        assert!(!reply.contains("123456789012"), "{reply}");
    }
}

#[tokio::test]
async fn oversized_and_broken_bodies_are_refused() {
    assert_eq!(post("{").await.0, 400);
    assert_eq!(
        post(&ask(&format!("\"{}\"", "0".repeat(5000)))).await.0,
        413
    );
}

#[tokio::test]
async fn an_id_number_as_the_reference_is_not_echoed() {
    let body = ask(r#""0000000000000""#).replace("customer-1", "0000000000000");
    let (status, reply) = post(&body).await;
    assert_eq!(status, 422);
    assert!(!reply.contains("000000000000"), "{reply}");
}

struct Down;

impl Provider for Down {
    fn verify(
        &self,
        _country: Country,
        _id_number: &IdNumber,
    ) -> impl Future<Output = Result<Status, Unavailable>> + Send {
        std::future::ready(Err(Unavailable))
    }
}

#[tokio::test]
async fn a_provider_outage_says_nothing_about_the_request() {
    let request = Request::post("/verify")
        .header("content-type", "application/json")
        .body(Body::from(ask(r#""0000000000000""#)))
        .unwrap();
    let response = okavango_api::app(Down).oneshot(request).await.unwrap();
    assert_eq!(response.status().as_u16(), 502);
    let bytes = axum::body::to_bytes(response.into_body(), 1024)
        .await
        .unwrap();
    assert_eq!(&bytes[..], br#"{"error":"provider_unavailable"}"#);
}

use okavango_providers::Fake;

#[tokio::main]
async fn main() -> std::io::Result<()> {
    // Local only: this example has no authentication.
    let listener = tokio::net::TcpListener::bind("127.0.0.1:8793").await?;
    axum::serve(listener, okavango_api::app(Fake)).await
}

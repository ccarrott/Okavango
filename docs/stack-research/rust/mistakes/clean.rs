use serde::{Deserialize, Serialize};
use std::collections::HashMap;

#[derive(Clone, Copy, Deserialize, Serialize)]
#[serde(rename_all = "lowercase")]
pub enum Status {
    Clear,
    Review,
    Block,
}

#[derive(Deserialize, Serialize)]
pub struct CheckResult {
    reference: String,
    status: Status,
}

pub struct Customer {
    webhook: String,
}

pub struct Core {
    customers: HashMap<String, Customer>,
}

fn describe(status: Status) -> &'static str {
    match status {
        Status::Clear => "passed",
        Status::Review => "needs a person",
        Status::Block => "failed",
    }
}

fn parse_answer(text: &str) -> Result<CheckResult, serde_json::Error> {
    serde_json::from_str(text)
}

async fn deliver(url: &str, result: &CheckResult) -> Result<(), reqwest::Error> {
    reqwest::Client::new().post(url).json(result).send().await?.error_for_status()?;
    Ok(())
}

fn submit(id_number: &str, reference: &str) -> String {
    format!("{reference}:{}", id_number.len())
}

impl Core {
    /// # Errors
    /// Fails on a bad answer, an unknown customer or a failed delivery.
    pub async fn run(&self, text: &str) -> Result<String, Box<dyn std::error::Error>> {
        let result = parse_answer(text)?;
        let Some(customer) = self.customers.get(&result.reference) else {
            return Err("unknown customer".into());
        };
        deliver(&customer.webhook, &result).await?;
        let id_number = "0000000000000";
        let failed = CheckResult { reference: result.reference.clone(), status: Status::Block };
        Ok(describe(result.status).to_owned() + &submit(id_number, &result.reference) + describe(failed.status))
    }
}

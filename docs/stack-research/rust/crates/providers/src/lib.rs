//! One trait per kind of provider call, and one file per provider once there are real ones.

use okavango_core::{Country, IdNumber, Status};
use std::future::Future;

#[derive(Debug)]
pub struct Unavailable;

pub trait Provider: Send + Sync + 'static {
    /// Never retried automatically: a retry can create a second paid check.
    fn verify(
        &self,
        country: Country,
        id_number: &IdNumber,
    ) -> impl Future<Output = Result<Status, Unavailable>> + Send;
}

/// Stands in for a sandbox. It makes no network call.
pub struct Fake;

impl Provider for Fake {
    fn verify(
        &self,
        _country: Country,
        id_number: &IdNumber,
    ) -> impl Future<Output = Result<Status, Unavailable>> + Send {
        let clear = id_number.expose().ends_with('0');
        std::future::ready(Ok(if clear { Status::Clear } else { Status::Review }))
    }
}

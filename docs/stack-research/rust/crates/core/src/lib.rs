//! The rules, with no web server and no network. Everything here is testable on its own.

use std::fmt;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Country {
    SouthAfrica,
    Uganda,
}

/// A national ID number that has passed its country's format check.
///
/// The field is private, so the only way to get one is [`IdNumber::parse`].
/// It has no `Display`, and `Debug` hides the value, so it cannot be logged by accident.
pub struct IdNumber(String);

/// The caller's own label for a check. A different type from [`IdNumber`],
/// so the compiler rejects the two being swapped.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Reference(String);

/// Carries no input, so an error can never repeat an ID number.
#[derive(Debug, PartialEq, Eq)]
pub enum Invalid {
    IdNumber,
    Reference,
}

impl IdNumber {
    /// Formats follow `countries/za` and `countries/ug`. Format only: no checksum is applied.
    ///
    /// # Errors
    /// [`Invalid::IdNumber`] if the text does not match the country's format.
    pub fn parse(country: Country, text: &str) -> Result<Self, Invalid> {
        // `is_ascii_*` rejects other scripts' digits, which a regex `\d` accepts in Rust.
        let ok = match country {
            Country::SouthAfrica => text.len() == 13 && text.bytes().all(|b| b.is_ascii_digit()),
            Country::Uganda => text.len() == 14 && text.bytes().all(|b| b.is_ascii_alphanumeric()),
        };
        ok.then(|| Self(text.to_owned())).ok_or(Invalid::IdNumber)
    }

    /// The one way to read the value. Search for `expose` to review every use.
    #[must_use]
    pub fn expose(&self) -> &str {
        &self.0
    }
}

impl fmt::Debug for IdNumber {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str("IdNumber(hidden)")
    }
}

impl Reference {
    /// # Errors
    /// [`Invalid::Reference`] unless the text is 1 to 100 of `A-Z a-z 0-9 - _`.
    pub fn parse(text: &str) -> Result<Self, Invalid> {
        let ok = (1..=100).contains(&text.len())
            && text
                .bytes()
                .all(|b| b.is_ascii_alphanumeric() || b == b'-' || b == b'_');
        ok.then(|| Self(text.to_owned())).ok_or(Invalid::Reference)
    }

    #[must_use]
    pub fn as_str(&self) -> &str {
        &self.0
    }
}

/// The shared answer, whichever provider gave it.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Status {
    Clear,
    Review,
    Block,
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn accepts_the_documented_formats() {
        assert!(IdNumber::parse(Country::SouthAfrica, "0000000000000").is_ok());
        assert!(IdNumber::parse(Country::Uganda, "CM000000000000").is_ok());
    }

    #[test]
    fn rejects_near_misses() {
        for bad in [
            "",
            "000000000000",
            "00000000000000",
            "000000000000\n",
            "١٢٣٤٥٦٧٨٩٠١٢٣",
        ] {
            assert!(
                IdNumber::parse(Country::SouthAfrica, bad).is_err(),
                "{bad:?}"
            );
        }
    }

    #[test]
    fn debug_hides_the_number() {
        let id = IdNumber::parse(Country::SouthAfrica, "0000000000000").unwrap();
        assert_eq!(format!("{id:?}"), "IdNumber(hidden)");
    }
}

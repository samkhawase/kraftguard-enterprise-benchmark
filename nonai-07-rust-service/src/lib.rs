/// Greeting helper for the nonai-07-rust-service worker service.
pub fn greet(name: &str) -> String {
    format!("hello, {name} from nonai-07-rust-service")
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn greets_operator() {
        assert!(greet("ci").contains("nonai-07-rust-service"));
    }
}

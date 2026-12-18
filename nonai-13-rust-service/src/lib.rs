/// Greeting helper for the nonai-13-rust-service worker service.
pub fn greet(name: &str) -> String {
    format!("hello, {name} from nonai-13-rust-service")
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn greets_operator() {
        assert!(greet("ci").contains("nonai-13-rust-service"));
    }
}

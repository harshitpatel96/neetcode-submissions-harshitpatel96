use std::collections::HashMap;

impl Solution {
    pub fn is_valid(s: String) -> bool {
        let pairs = HashMap::from([(')', '('), (']', '['), ('}', '{')]);
        let mut stack: Vec<char> = Vec::new();

        for c in s.chars() {
            if let Some(&open) = pairs.get(&c) {
                if stack.pop() != Some(open) {
                    return false;
                }
            } else {
                stack.push(c);
            }
        }
        stack.is_empty()
    }
}
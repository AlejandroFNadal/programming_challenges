use std::sync::atomic::AtomicUsize;
use std::sync::atomic::Ordering;

fn eternal_recursion() {
    let page = [0; 4096];
    eternal_recursion();
}
fn main() {
    eternal_recursion();
}

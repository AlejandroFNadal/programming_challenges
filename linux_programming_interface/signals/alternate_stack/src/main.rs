use std::sync::atomic::AtomicUsize;
use std::sync::atomic::Ordering;

use libc;

static EARLY_ADDRESS: AtomicUsize = AtomicUsize::new(0);

fn eternal_recursion() {
    let page = [0; 4096];
    eternal_recursion();
}
fn main() {
    println!("Address of EARLY_ADDRESS: {:p}", &EARLY_ADDRESS);
    unsafe {
        let x = 0u8;
        EARLY_ADDRESS.store(&x as *const _ as usize, Ordering::Relaxed);

        eternal_recursion();
    }
}

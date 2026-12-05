use libc::SIGINT;
use libc::{c_void, sigaction, siginfo_t, write};
use std::ptr;

use libc::STDOUT_FILENO;

// according to manpage -- signal handler when using sigaction
// void     (*sa_sigaction)(int, siginfo_t *, void *);
// for now just consuming the elements so that the interaction is clean
extern "C" fn segmentation_fault_handler(
    _sig: u8,
    _signal_info: *const siginfo_t,
    _mystery: *const c_void,
) {
    unsafe {
        write(STDOUT_FILENO, "potato".as_ptr() as *const libc::c_void, 7);
    }
}
/*
fn eternal_recursion() {
    let page = [0; 4096];
    eternal_recursion();
}
*/
fn main() {
    unsafe {
        let mut sigaction_struct: libc::sigaction = std::mem::zeroed();
        sigaction_struct.sa_sigaction = segmentation_fault_handler as usize;
        sigaction(SIGINT, &sigaction_struct, ptr::null_mut());
    }
    //eternal_recursion();
    loop {}
}

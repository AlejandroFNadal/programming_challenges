use libc::{SA_ONSTACK, SA_SIGINFO, SIGINT, SIGSEGV, sigaltstack, stack_t};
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

fn eternal_recursion() {
    let page = [0; 4096];
    eternal_recursion()
}

// Notes
//
// int sigaltstack(const stack_t *_Nullable restrict ss,
//                       stack_t *_Nullable restrict old_ss);

fn main() {
    unsafe {
        let mut sigaction_struct: libc::sigaction = std::mem::zeroed();
        sigaction_struct.sa_sigaction = segmentation_fault_handler as usize;
        sigaction_struct.sa_flags = SA_ONSTACK;

        let stack_memory = Box::new(vec![0u8; 4096]);
        let leaked_memory = stack_memory.leak();
        let stack_struct: stack_t = stack_t {
            ss_sp: leaked_memory.as_ptr() as *mut c_void,
            ss_flags: 0,
            ss_size: 4096,
        };
        sigaltstack(&stack_struct, ptr::null_mut());
        libc::sigemptyset(&mut sigaction_struct.sa_mask);
        sigaction(SIGSEGV, &sigaction_struct, ptr::null_mut());
    }
    eternal_recursion();
}

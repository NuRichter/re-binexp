/*
 * challenge: 04_rop_chain
 * technique: ROP chain → execve('/bin/sh', NULL, NULL) via syscall
 * goal:      Build a ROP chain using gadgets from the binary itself
 *
 * mitigations:
 *   - NX enabled
 *   - No canary
 *   - No PIE
 *   - Full RELRO (GOT not writable — must use ROP syscall)
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

/* Extra gadget-rich function to give ROPpers something to work with */
void gadget_farm() {
    __asm__ volatile (
        "pop %rdi; ret\n"
        "pop %rsi; pop %r15; ret\n"
        "pop %rdx; ret\n"
        "pop %rax; ret\n"
        "syscall; ret\n"
        "xor %rax, %rax; ret\n"
        "mov %rdi, (%rsi); ret\n"
    );
}

void setup() {
    setvbuf(stdin,  NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
}

void vuln() {
    char buf[32];
    printf("Enter ROP payload: ");
    read(0, buf, 512);   /* ← 512 bytes into 32-byte buffer */
}

int main(void) {
    setup();
    puts("=== Challenge 04: ROP Chain ===");
    puts("Full RELRO active. Build a syscall chain.\n");
    vuln();
    return 0;
}

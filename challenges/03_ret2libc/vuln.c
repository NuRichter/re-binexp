/*
 * challenge: 03_ret2libc
 * technique: Return-to-libc (NX bypass)
 * goal:      Leak libc → calculate system() → get shell
 *
 * mitigations:
 *   - NX enabled   (no shellcode on stack)
 *   - No canary
 *   - No PIE
 *   - Partial RELRO
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

void setup() {
    setvbuf(stdin,  NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}

void vuln() {
    char buf[64];
    printf("> ");
    read(0, buf, 256);    /* ← reads 256 bytes into 64-byte buffer */
}

int main(void) {
    setup();
    puts("=== Challenge 03: ret2libc ===");
    puts("NX is ON. Defeat it with ret2libc.\n");
    vuln();
    return 0;
}

/*
 * challenge: 01_buffer_overflow
 * technique: Classic stack-based buffer overflow
 * goal:      Overwrite return address to call win()
 *
 * compile:   make
 * solve:     python3 solve.py
 *
 * mitigations disabled:
 *   - No stack canary (-fno-stack-protector)
 *   - NX disabled    (-z execstack)
 *   - No PIE         (-no-pie)
 *   - No ASLR        (via Makefile)
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void win() {
    puts("[+] You reached win()! Here's your flag:");
    system("cat flag.txt");
}

void vuln() {
    char buf[64];
    printf("Enter input: ");
    fflush(stdout);
    gets(buf);   /* ← vulnerable: no bounds check */
    printf("You said: %s\n", buf);
}

int main(int argc, char *argv[]) {
    puts("=== Challenge 01: Classic Buffer Overflow ===");
    puts("Overflow the buffer to hijack execution.\n");
    vuln();
    puts("Goodbye!");
    return 0;
}

/*
 * challenge: 08_aslr_bypass
 * technique: PIE leak → compute base → ROP with real addresses
 * goal:      Leak a binary address to defeat PIE/ASLR
 *
 * mitigations:
 *   - ASLR enabled (system-wide)
 *   - PIE enabled  (binary base randomized)
 *   - NX enabled
 *   - Stack canary enabled
 *   - Full RELRO
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void setup() {
    setvbuf(stdin,  NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
}

void win() {
    puts("[+] ASLR/PIE defeated!");
    system("cat flag.txt");
}

void vuln() {
    char buf[64];

    /* Intentional leak: print a stack pointer that contains a code address */
    unsigned long *ptr = (unsigned long *)buf;
    printf("Hint: %p\n", (void *)vuln);   /* leak of vuln() — PIE address */

    printf("> ");
    fflush(stdout);
    read(0, buf, 256);   /* overflow */
}

int main(void) {
    setup();
    puts("=== Challenge 08: ASLR/PIE Bypass ===\n");
    vuln();
    return 0;
}

/*
 * challenge: 07_canary_bypass
 * technique: Canary leak via format string → bypass canary → overflow
 * goal:      Leak canary, keep it intact in overflow payload
 *
 * mitigations:
 *   - Stack canary ENABLED
 *   - NX enabled
 *   - No PIE
 *   - Partial RELRO
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void setup() {
    setvbuf(stdin,  NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
}

void win() {
    puts("[+] Canary bypassed!");
    system("cat flag.txt");
}

void vuln() {
    char fmt[64];
    char buf[64];

    /* Step 1: format string leak — use this to extract canary */
    printf("Format: ");
    fgets(fmt, sizeof(fmt), stdin);
    printf(fmt);    /* ← format string bug */

    /* Step 2: stack overflow */
    printf("Overflow: ");
    read(0, buf, 256);   /* ← overflow */
}

int main(void) {
    setup();
    puts("=== Challenge 07: Canary Bypass ===\n");
    vuln();
    return 0;
}

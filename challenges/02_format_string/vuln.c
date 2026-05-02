/*
 * challenge: 02_format_string
 * technique: Format string vulnerability
 * goal:      Leak canary/stack values, then overwrite GOT
 *
 * mitigations:
 *   - Partial RELRO (GOT is writable)
 *   - No stack canary
 *   - NX enabled
 *   - No PIE
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void win() {
    puts("[+] win() reached!");
    system("cat flag.txt");
}

void vuln() {
    char buf[128];
    printf("Enter format string: ");
    fflush(stdout);
    fgets(buf, sizeof(buf), stdin);
    buf[strcspn(buf, "\n")] = 0;   /* strip newline */

    /* ← BUG: printf(buf) instead of printf("%s", buf) */
    printf(buf);
    printf("\n");
}

int main(void) {
    puts("=== Challenge 02: Format String ===");
    puts("Abuse the printf format string.\n");

    for (int i = 0; i < 3; i++) {
        printf("[Round %d] ", i + 1);
        vuln();
    }

    puts("Goodbye!");
    return 0;
}

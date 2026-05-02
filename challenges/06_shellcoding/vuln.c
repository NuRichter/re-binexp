/*
 * challenge: 06_shellcoding
 * technique: Custom shellcode injection
 * goal:      Write x86-64 shellcode that spawns /bin/sh
 *
 * mitigations:
 *   - NX DISABLED  (stack is executable)
 *   - No canary
 *   - No PIE
 *   - ASLR disabled for this challenge
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>

void setup() {
    setvbuf(stdin,  NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
}

void vuln() {
    /* Executable buffer on heap */
    void *exec_buf = mmap(NULL, 0x1000,
                          PROT_READ | PROT_WRITE | PROT_EXEC,
                          MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);

    if (exec_buf == MAP_FAILED) {
        perror("mmap");
        exit(1);
    }

    printf("Send shellcode (max 256 bytes): ");
    fflush(stdout);
    int n = read(0, exec_buf, 256);

    printf("[*] Executing %d bytes of shellcode @ %p\n", n, exec_buf);
    fflush(stdout);

    /* Jump to shellcode */
    ((void(*)())exec_buf)();
}

int main(void) {
    setup();
    puts("=== Challenge 06: Shellcoding ===");
    puts("NX is OFF. Your shellcode will execute directly.\n");
    vuln();
    return 0;
}

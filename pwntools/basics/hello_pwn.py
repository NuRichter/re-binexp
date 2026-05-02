#!/usr/bin/env python3
"""
hello_pwn.py — First pwntools script
Demonstrates basic process interaction and tube operations.
"""

from pwn import *

# ── Context ──────────────────────────────────────────────────────────────────
context.arch     = 'amd64'
context.os       = 'linux'
context.log_level = 'info'     # change to 'debug' for verbose

# ── ELF / Binary Info ────────────────────────────────────────────────────────
# elf = ELF('./vuln')
# log.info(f"Entry: {hex(elf.entry)}")
# log.info(f"PIE enabled: {elf.pie}")

# ── Simple process interaction ────────────────────────────────────────────────
def main():
    # Spawn /bin/sh as a demo target
    p = process('/bin/sh')

    # Send a command
    p.sendline(b'echo "Hello from pwntools!"')

    # Read output
    output = p.recvline()
    log.success(f"Output: {output.decode().strip()}")

    # Close cleanly
    p.close()

if __name__ == '__main__':
    main()

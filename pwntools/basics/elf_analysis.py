#!/usr/bin/env python3
"""
elf_analysis.py — Analyze ELF binary properties with pwntools.
Usage: python3 elf_analysis.py <binary>
"""

import sys
from pwn import *

def analyze(binary_path: str):
    elf = ELF(binary_path, checksec=False)

    print("\n" + "="*60)
    print(f"  ELF Analysis: {binary_path}")
    print("="*60)

    # Architecture
    print(f"\n[*] Architecture : {elf.arch} ({elf.bits}-bit)")
    print(f"[*] Endianness   : {elf.endian}")
    print(f"[*] Entry Point  : {hex(elf.entry)}")

    # Security mitigations
    print("\n[*] Security Mitigations:")
    print(f"    RELRO   : {'Full' if elf.relro == 'Full' else 'Partial' if elf.relro else 'None'}")
    print(f"    Canary  : {'Yes' if elf.canary else 'No'}")
    print(f"    NX      : {'Yes' if elf.nx else 'No'}")
    print(f"    PIE     : {'Yes' if elf.pie else 'No'}")

    # Sections
    print("\n[*] Sections:")
    for name, sec in elf.sections.items():
        if sec.data():
            print(f"    {name:<20} @ {hex(sec.header.sh_addr)} (size={sec.header.sh_size})")

    # Interesting symbols
    print("\n[*] Functions (symbols):")
    for name, sym in elf.symbols.items():
        if sym and name not in ('', '_init', '_fini'):
            print(f"    {name:<30} @ {hex(sym)}")

    # PLT entries
    print("\n[*] PLT entries:")
    for name, addr in elf.plt.items():
        print(f"    plt[{name}]  @ {hex(addr)}")

    # GOT entries
    print("\n[*] GOT entries:")
    for name, addr in elf.got.items():
        print(f"    got[{name}]  @ {hex(addr)}")

    # Strings of interest
    print("\n[*] Interesting strings:")
    for keyword in [b'/bin/sh', b'/bin/bash', b'flag', b'system', b'exec']:
        for addr in elf.search(keyword):
            print(f"    '{keyword.decode()}' @ {hex(addr)}")

    print("\n" + "="*60 + "\n")


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <binary>")
        sys.exit(1)
    analyze(sys.argv[1])

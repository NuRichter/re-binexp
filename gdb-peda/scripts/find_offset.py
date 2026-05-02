#!/usr/bin/env python3
"""
find_offset.py — Automatically find buffer overflow offset using
a cyclic pattern and GDB core dump.

Usage:
    python3 find_offset.py ./vuln [input_prompt]
"""

import subprocess
import sys
import os
import struct
from pwn import *

def find_offset(binary: str, prompt: bytes = b'> ', size: int = 300) -> int:
    context.binary = ELF(binary, checksec=False)
    context.log_level = 'warning'

    # Enable core dumps
    import resource
    resource.setrlimit(resource.RLIMIT_CORE, (resource.RLIM_INFINITY, resource.RLIM_INFINITY))
    os.makedirs('/tmp/cores', exist_ok=True)

    pattern = cyclic(size)

    p = process(binary, env={'PWD': '/tmp/cores'})
    try:
        p.recvuntil(prompt, timeout=2)
    except Exception:
        pass

    p.sendline(pattern)

    try:
        p.wait(timeout=3)
    except Exception:
        pass

    # Try core dump first
    core_files = [f for f in os.listdir('/tmp/cores') if f.startswith('core')]
    if core_files:
        core_path = f'/tmp/cores/{core_files[-1]}'
        core = Coredump(core_path)

        if context.bits == 64:
            crash_val = core.rsp
            try:
                data = core.read(crash_val, 4)
                offset = cyclic_find(data)
                if offset >= 0:
                    log.success(f"[64-bit] Offset to RIP: {offset}")
                    return offset
            except Exception:
                pass
            try:
                offset = cyclic_find(core.rip & 0xffffffff)
                log.success(f"[64-bit via RIP] Offset: {offset}")
                return offset
            except Exception:
                pass
        else:
            try:
                offset = cyclic_find(core.eip)
                log.success(f"[32-bit] Offset to EIP: {offset}")
                return offset
            except Exception:
                pass

    log.warning("Could not auto-detect from core dump.")
    log.info("Run manually:")
    log.info(f"  gdb {binary}")
    log.info(f"  (gdb) r <<< $(python3 -c \"from pwn import *; print(cyclic({size}).decode())\")")
    log.info(f"  (gdb) x/gx $rsp   # or p $eip for 32-bit")
    log.info(f"  python3 -c \"from pwn import *; print(cyclic_find(0x<value>))\"")
    return -1


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <binary> [prompt_bytes]")
        sys.exit(1)

    binary = sys.argv[1]
    prompt = sys.argv[2].encode() if len(sys.argv) > 2 else b'> '

    offset = find_offset(binary, prompt)
    if offset >= 0:
        print(f"\n[+] OFFSET = {offset}")
    else:
        print("\n[-] Could not determine offset automatically.")

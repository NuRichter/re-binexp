#!/usr/bin/env python3
"""
useful_snippets.py — IDAPython snippets for common CTF RE tasks.
Run inside IDA via: File → Script File → select this file
"""

# ── 1. Find all dangerous function calls ─────────────────────────────────────
def find_dangerous_calls():
    """Find all calls to dangerous libc functions."""
    import idautils, idc

    DANGEROUS = [
        'gets', 'fgets', 'scanf', 'sscanf',
        'strcpy', 'strncpy', 'strcat', 'strncat',
        'sprintf', 'snprintf', 'vsprintf',
        'memcpy', 'memmove',
        'system', 'popen', 'exec', 'execve',
        'printf'   # fmt string vuln
    ]

    print("=" * 60)
    print("Dangerous Function Calls")
    print("=" * 60)

    for func_name in DANGEROUS:
        # Search for both direct symbol and PLT variant
        for search_name in [func_name, f'__{func_name}', f'imp.{func_name}']:
            for name, addr in idautils.Names():
                if func_name in name.lower():
                    refs = list(idautils.CodeRefsTo(addr, 0))
                    if refs:
                        print(f"\n⚠️  {name} @ {hex(addr)}")
                        for ref in refs[:10]:
                            fn_name = idc.get_func_name(ref)
                            print(f"    ← {hex(ref)} in {fn_name}")

# ── 2. Extract all readable strings with cross-refs ──────────────────────────
def dump_strings_with_xrefs(min_len: int = 6):
    """Dump strings and where they're referenced."""
    import idautils, idc

    print("\nStrings with XRefs:")
    print("-" * 50)
    for s in idautils.Strings():
        if len(str(s)) < min_len:
            continue
        refs = list(idautils.DataRefsTo(s.ea))
        if refs:
            val = str(s)
            print(f"\n{hex(s.ea)}: {val!r}")
            for ref in refs[:5]:
                fn = idc.get_func_name(ref)
                print(f"  ← {hex(ref)} ({fn})")

# ── 3. Detect crypto patterns ─────────────────────────────────────────────────
def detect_crypto():
    """Look for common crypto constants in binary data."""
    import idc, idaapi

    CONSTANTS = {
        "AES S-box":       b'\x63\x7c\x77\x7b\xf2\x6b\x6f',
        "SHA-256 K[0]":    b'\x98\x2f\x8a\x42',
        "MD5 T[1]":        b'\x78\xa4\x6a\xd7',
        "CRC32 poly":      b'\x20\x83\xb8\xed',
    }

    print("\nCrypto Constant Detection:")
    print("-" * 50)
    for name, pattern in CONSTANTS.items():
        ea = idaapi.find_binary(0, idaapi.BADADDR,
                                ' '.join(f'{b:02X}' for b in pattern), 16,
                                idc.SEARCH_DOWN)
        if ea != idaapi.BADADDR:
            print(f"  [+] {name} found @ {hex(ea)}")

# ── 4. Force-decompile all functions ─────────────────────────────────────────
def batch_decompile(output_file: str = "/tmp/decompiled.c"):
    """Decompile all functions and save to file."""
    import idautils, idc
    try:
        import ida_hexrays as hr
    except ImportError:
        print("Hex-Rays decompiler not available (IDA Free limitation)")
        return

    with open(output_file, 'w') as f:
        for func_ea in idautils.Functions():
            name = idc.get_func_name(func_ea)
            try:
                cf = hr.decompile(func_ea)
                f.write(f"\n// ── {name} @ {hex(func_ea)} ──\n")
                f.write(str(cf))
                f.write("\n")
            except Exception as e:
                f.write(f"\n// FAILED to decompile {name}: {e}\n")

    print(f"[+] Decompiled to {output_file}")

# ── Run all ───────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    find_dangerous_calls()
    dump_strings_with_xrefs()
    detect_crypto()

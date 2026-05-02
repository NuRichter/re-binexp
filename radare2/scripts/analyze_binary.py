#!/usr/bin/env python3
"""
analyze_binary.py — Automated binary analysis using r2pipe.

Requirements:
    pip install r2pipe
    (radare2 must be installed)

Usage:
    python3 analyze_binary.py ./vuln
"""

import sys
import json
import subprocess
from typing import Optional

try:
    import r2pipe
except ImportError:
    print("[-] r2pipe not installed. Run: pip install r2pipe")
    sys.exit(1)


class BinaryAnalyzer:
    def __init__(self, binary: str):
        self.binary = binary
        self.r2 = r2pipe.open(binary, flags=['-2'])
        self._analyze()

    def _analyze(self):
        print(f"[*] Analyzing {self.binary}...")
        self.r2.cmd('aaa')
        print("[+] Analysis complete.")

    def info(self):
        """Print binary metadata."""
        data = json.loads(self.r2.cmd('ij'))
        core = data.get('core', {})
        bin_ = data.get('bin', {})

        print("\n" + "="*60)
        print("  Binary Info")
        print("="*60)
        print(f"  File    : {core.get('file', '?')}")
        print(f"  Format  : {core.get('format', '?')}")
        print(f"  Arch    : {bin_.get('arch', '?')} ({bin_.get('bits', '?')}-bit)")
        print(f"  OS      : {bin_.get('os', '?')}")
        print(f"  Endian  : {bin_.get('endian', '?')}")
        print(f"  Language: {bin_.get('lang', 'unknown')}")
        print(f"  Stripped: {bin_.get('stripped', '?')}")
        print(f"  PIE     : {bin_.get('pic', '?')}")
        print(f"  Canary  : {bin_.get('canary', '?')}")
        print(f"  NX      : {bin_.get('nx', '?')}")
        print(f"  RELRO   : {bin_.get('relro', 'none')}")

    def functions(self, limit: int = 30):
        """List functions."""
        funcs = json.loads(self.r2.cmd('aflj'))
        print(f"\n[*] Functions ({len(funcs)} total, showing {min(limit, len(funcs))}):")
        for f in funcs[:limit]:
            is_import = 'imp.' in f['name']
            tag = ' [import]' if is_import else ''
            print(f"  {f['name']:<40} @ {hex(f['offset'])}  size={f['size']}{tag}")

    def strings(self, min_len: int = 5):
        """Find interesting strings."""
        try:
            strs = json.loads(self.r2.cmd('izzj'))
        except Exception:
            strs = []

        interesting = [
            s for s in strs
            if len(s.get('string', '')) >= min_len
        ]

        print(f"\n[*] Strings ({len(interesting)} found with length ≥ {min_len}):")
        for s in interesting:
            addr = hex(s.get('vaddr', 0))
            val  = s.get('string', '').replace('\n', '\\n')[:80]
            print(f"  {addr}  {val}")

    def imports(self):
        """List library imports."""
        try:
            imps = json.loads(self.r2.cmd('iij'))
        except Exception:
            imps = []

        # Dangerous functions to highlight
        dangerous = {
            'gets', 'strcpy', 'strcat', 'sprintf', 'scanf',
            'printf', 'system', 'popen', 'exec', 'execve',
            'memcpy', 'strncpy', 'strncat'
        }

        print(f"\n[*] Imports ({len(imps)} total):")
        for imp in imps:
            name = imp.get('name', '?')
            flag = ' ⚠️  DANGEROUS' if name in dangerous else ''
            print(f"  {name}{flag}")

    def vuln_scan(self):
        """Heuristic scan for common vulnerability patterns."""
        print("\n[*] Vulnerability Heuristics:")

        dangerous_funcs = ['gets', 'strcpy', 'sprintf', 'scanf', 'strcat', 'system']
        refs = {}

        for fn in dangerous_funcs:
            result = self.r2.cmd(f'/r sym.imp.{fn}').strip()
            if result and 'ERROR' not in result:
                refs[fn] = result

        if refs:
            for fn, ref in refs.items():
                print(f"\n  ⚠️  {fn}() called:")
                for line in ref.split('\n')[:5]:
                    if line.strip():
                        print(f"    {line.strip()}")
        else:
            print("  No obvious dangerous functions found (may be stripped).")

    def disassemble(self, symbol: str = 'main'):
        """Disassemble a function."""
        print(f"\n[*] Disassembly of {symbol}:")
        out = self.r2.cmd(f'pdf @ {symbol}')
        print(out)

    def close(self):
        self.r2.quit()


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <binary> [function_to_disasm]")
        sys.exit(1)

    binary = sys.argv[1]
    target_func = sys.argv[2] if len(sys.argv) > 2 else None

    analyzer = BinaryAnalyzer(binary)
    analyzer.info()
    analyzer.imports()
    analyzer.strings()
    analyzer.functions()
    analyzer.vuln_scan()

    if target_func:
        analyzer.disassemble(target_func)

    analyzer.close()


if __name__ == '__main__':
    main()

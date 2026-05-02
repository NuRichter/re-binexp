# Reverse Engineering Cheatsheet

> Tools, techniques, and patterns for static and dynamic binary analysis.

---

## Quick Triage (First 5 Minutes)

```bash
file ./target                          # ELF/PE/Mach-O, arch, stripped?
strings ./target | less                # Readable text, hints, flags
strings ./target | grep -iE 'password|key|flag|correct|wrong'
xxd ./target | head -20               # Magic bytes / file header
readelf -a ./target 2>/dev/null        # ELF header, sections, symbols
objdump -d ./target | head -100        # Entry point disassembly
ltrace ./target                        # Library call trace
strace ./target                        # Syscall trace
```

---

## Ghidra Workflow

```
1. File → Import File
2. Auto-analyze (accept defaults)
3. Symbol Tree → Functions → find main
4. Rename everything you understand (L)
5. Retype variables (Y / T)
6. Follow xrefs to user input functions
7. Find the comparison / validation logic
```

### Common Patterns

```c
/* String comparison check */
if (strcmp(input, "s3cr3t_p4ss") == 0)

/* XOR decryption */
for (i = 0; i < len; i++) buf[i] ^= key[i % keylen];

/* Base64 encoded flag */
char *enc = "ZmxhZ3t...";
base64_decode(enc);

/* Hash check */
sha256(input) == expected_hash
```

---

## Dynamic Analysis Patterns

### Breakpoint at comparison

```gdb
# Find comparison instruction in Ghidra → set bp in GDB
break *0x401234
run
# When hit:
x/s $rdi          # first arg (often user input)
x/s $rsi          # second arg (often expected value)
p $rax            # return value of strcmp (0 = equal)
```

### Skip checks with GDB

```gdb
# Force function to return 1 (success)
break *check_password
commands
  set $rax = 1
  return
end

# Or: jump over the conditional branch
break *0x401234
commands
  set $rip = 0x401250    # skip over bad branch
  continue
end
```

### LD_PRELOAD hook to bypass functions

```c
/* bypass.c */
#include <string.h>
int strcmp(const char *a, const char *b) { return 0; }
int strncmp(const char *a, const char *b, size_t n) { return 0; }
int memcmp(const void *a, const void *b, size_t n) { return 0; }
```

```bash
gcc -shared -fPIC -o bypass.so bypass.c
LD_PRELOAD=./bypass.so ./target
```

---

## Crypto Patterns in Binaries

### XOR
```python
# Brute-force single-byte XOR key
ciphertext = bytes.fromhex("...")
for key in range(256):
    plain = bytes([b ^ key for b in ciphertext])
    if b'flag' in plain.lower() or all(32 <= c < 127 for c in plain):
        print(f"key={key}: {plain}")
```

### ROT / Caesar
```python
import string
def rot(s, n): return s.translate(str.maketrans(
    string.ascii_letters,
    string.ascii_lowercase[n:] + string.ascii_lowercase[:n] +
    string.ascii_uppercase[n:] + string.ascii_uppercase[:n]))
```

### Base32/Base64
```python
import base64
base64.b64decode("ZmxhZ3s...")
base64.b32decode("MFXHIZLS...")
```

---

## Anti-Reversing Techniques

| Technique | Detection | Bypass |
|-----------|-----------|--------|
| `ptrace(PTRACE_TRACEME)` | Code scan / strace | Patch to `xor eax,eax; ret` |
| `RDTSC` timing check | Look for `rdtsc` instruction | NOP or patch threshold |
| Packer (UPX, custom) | `file` shows "packed" | `upx -d ./target` or manual unpack |
| Self-modifying code | `mprotect` + write | Dump memory after decryption |
| String obfuscation | No plaintext strings | Dynamic analysis / breakpoint on strcmp |
| Anti-disassembly | Junk bytes, jmp tricks | Step through in debugger |
| VM-based obfuscation | Custom bytecode dispatcher | Identify VM loop, write disassembler |

---

## Useful Python RE Scripts

### Recursive XOR decoder
```python
def xor_decode(data: bytes, key: bytes) -> bytes:
    return bytes([data[i] ^ key[i % len(key)] for i in range(len(data))])
```

### Find all strings with entropy
```python
import math, re
def entropy(s):
    from collections import Counter
    counts = Counter(s)
    length = len(s)
    return -sum((c/length) * math.log2(c/length) for c in counts.values())

with open('./target', 'rb') as f:
    data = f.read()
# High entropy (>7.0) sections → likely encrypted/compressed
```

### Dump memory with GDB + pwntools
```python
from pwn import *
p = gdb.debug('./target', gdbscript='''
    break *0x401234
    continue
    dump binary memory /tmp/dump.bin 0x402000 0x403000
    continue
''')
p.wait()
with open('/tmp/dump.bin', 'rb') as f:
    data = f.read()
```

---

## CTF Flag Hunting

```bash
# Run with different inputs and watch output
for i in $(seq 0 127); do
    echo -ne "\x$(printf '%02x' $i)" | ./target 2>&1 | grep -i flag
done

# Watch memory changes
strace -e trace=read,write ./target 2>&1 | grep -A2 "flag"

# Environment variable flags
for var in FLAG KEY SECRET PASSWORD; do
    $var=test ./target
done
```

# 🟢 Ghidra

> Free, open-source reverse engineering suite by the NSA.  
> Ideal for static analysis, decompilation, and scripting large binaries.

## Installation

```bash
# Download from https://ghidra-sre.org/
# Requires Java 17+

# Extract and run
unzip ghidra_*.zip
cd ghidra_*/
./ghidraRun
```

---

## Workflow: Analyzing a CTF Binary

### 1. Create / Open Project
- File → New Project → Non-Shared Project
- File → Import File → select binary
- Auto-analysis: Accept defaults and wait

### 2. Key Windows
| Window | Purpose |
|--------|---------|
| Program Trees | Binary sections |
| Symbol Tree | Functions, labels, imports |
| Data Type Manager | Struct / type definitions |
| Listing | Disassembly view |
| Decompiler | C-like pseudocode |

### 3. Navigation
```
G              → Go to address
Ctrl+E         → Edit function signature
Ctrl+L         → Go to label / symbol
F              → Search for text
Alt+←/→        → Navigate history
```

### 4. Rename & Retype (Essential for RE)
```
L              → Rename symbol/function
T              → Change variable type
Ctrl+Shift+G   → Edit structure
```

### 5. Cross-references
```
Ctrl+Shift+F   → Find all references to symbol
Right-click → References → Show References To
```

---

## Useful Ghidra Scripts (Java / Python)

See `scripts/` directory:
- `export_functions.py` — Export all function names + addresses to JSON
- `find_crypto.py` — Find common crypto constants (AES s-box, MD5, etc.)
- `rename_syscalls.py` — Auto-label syscall numbers in stripped binaries
- `find_strings.py` — Dump all referenced strings with cross-refs

### Running a Script
1. Window → Script Manager
2. Click the green ▶ or right-click → Run Script
3. Or: Script Manager → New Script → Python

---

## Tips for CTF

### Quickly finding `main` in stripped binaries
1. Look at entry point (usually `_start`)
2. `_start` calls `__libc_start_main(main_ptr, ...)`
3. First argument = `main` address

### Recovering function signatures
- Right-click function → Edit Function Signature
- Use `int`, `char *`, `size_t` etc.
- Helps decompiler produce better output

### Identifying cryptographic constants
- Search → Memory → search for known constants:
  - AES S-box: `0x63, 0x7c, 0x77, 0x7b`
  - SHA256 K: `0x428a2f98`
  - MD5 T[1]: `0xd76aa478`

### Patching bytes (NOP out checks)
1. Right-click instruction → Patch Instruction
2. Or use Script to batch-NOP

### Exporting patched binary
- File → Export Program → Original File (with overrides)

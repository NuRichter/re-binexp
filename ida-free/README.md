# 🟣 IDA Free

> IDA Pro's free version — the industry-standard disassembler for binary analysis.
> Free version supports x86/x64 ELF/PE; paid versions support more architectures.

## Download

- https://hex-rays.com/ida-free/

---

## Essential Keyboard Shortcuts

### Navigation
| Shortcut | Action |
|----------|--------|
| `G` | Jump to address |
| `N` | Rename symbol |
| `Escape` | Go back |
| `Enter` | Follow xref / jump |
| `Ctrl+Enter` | Follow in new window |
| `Ctrl+P` | Open function by name |
| `Ctrl+L` | Jump to label |
| `Space` | Toggle graph / listing view |
| `Tab` | Switch disassembly ↔ decompiler |

### Analysis
| Shortcut | Action |
|----------|--------|
| `P` | Create function at cursor |
| `C` | Convert to code |
| `D` | Convert to data |
| `A` | Convert to string |
| `U` | Undefine |
| `Y` | Change type / signature |
| `Alt+Q` | Enter struct type manually |

### Search
| Shortcut | Action |
|----------|--------|
| `Alt+T` | Search text |
| `Alt+B` | Search byte sequence |
| `Ctrl+F` | Find in decompiler |
| `X` | Cross-references to current name |
| `Ctrl+X` | Cross-references from current name |

### Decompiler (Hex-Rays)
| Shortcut | Action |
|----------|--------|
| `F5` | Open decompiler for current function |
| `N` | Rename variable |
| `Y` | Change variable type |
| `/` | Add comment |
| `;` | Add comment (listing) |
| `Ctrl+Shift+F5` | Refresh decompiler view |

---

## Workflow for CTF Binaries

### 1. Entry point analysis
- IDA automatically marks `start` → `_libc_start_main(main, ...)`
- Double-click first argument to jump to `main`

### 2. Rename & retype aggressively
- Rename every variable and function as you understand it
- Use `Y` to fix function signatures
- This dramatically improves readability

### 3. Cross-references (xrefs)
- Press `X` on any function/variable to see all callers
- Critical for finding where user input flows

### 4. Finding the vulnerability
1. Start from `main`
2. Follow user input: `read`, `gets`, `scanf`, `fgets`
3. Trace where the buffer goes
4. Check size mismatches

### 5. Patching NOP
- In IDA Pro: Edit → Patch Program → Change Byte
- In IDA Free: Limited patching; use r2 or hex editor instead

---

## IDAPython Scripts

### Find all calls to dangerous functions
```python
import idautils
import idc

DANGEROUS = ['gets', 'strcpy', 'strcat', 'sprintf', 'scanf', 'system']

for func_name in DANGEROUS:
    for name, addr in idautils.Names():
        if func_name in name:
            print(f"\n[*] {name} @ {hex(addr)}")
            for ref in idautils.CodeRefsTo(addr, 0):
                print(f"    Called from: {hex(ref)} in {idc.get_func_name(ref)}")
```

### Dump all strings with xrefs
```python
import idautils
import idc

for s in idautils.Strings():
    refs = list(idautils.DataRefsTo(s.ea))
    if refs:
        print(f"{hex(s.ea)}: {str(s)!r}")
        for ref in refs:
            print(f"  ← {hex(ref)} ({idc.get_func_name(ref)})")
```

### Auto-rename functions by common patterns
```python
import idautils
import idc

for func_ea in idautils.Functions():
    name = idc.get_func_name(func_ea)
    # If function is small (likely a wrapper), check what it calls
    if name.startswith('sub_'):
        size = idc.get_func_attr(func_ea, idc.FUNCATTR_SIZE)
        if size < 30:
            for ins in idautils.FuncItems(func_ea):
                if idc.print_insn_mnem(ins) == 'call':
                    target = idc.get_operand_value(ins, 0)
                    target_name = idc.get_func_name(target)
                    if not target_name.startswith('sub_'):
                        new_name = f"wrap_{target_name}"
                        idc.set_name(func_ea, new_name)
                        print(f"Renamed {name} → {new_name}")
                        break
```

---

## Tips

- **FLIRT signatures**: Apply known library signatures to match functions in stripped binaries
  - File → Load File → FLIRT Signature File
  - Community signatures: https://github.com/Maktm/FLIRTDB

- **Type libraries**: Apply `libc`, `glibc`, `win32` type libraries for better struct recognition

- **Lumina**: IDA's crowd-sourced function identification (requires account)

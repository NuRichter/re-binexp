# 🔵 Radare2

> The open-source reverse engineering framework — powerful, scriptable, and CLI-native.

## Installation

```bash
# Via git (latest)
git clone https://github.com/radareorg/radare2.git
cd radare2
sys/install.sh

# Via package manager
sudo apt install radare2           # Debian/Ubuntu
brew install radare2               # macOS

# With Cutter (GUI frontend)
# Download from: https://cutter.re/
```

---

## Quick Command Reference

### Opening Binaries

```bash
r2 ./vuln                          # Open binary
r2 -d ./vuln                       # Open in debug mode
r2 -A ./vuln                       # Open + run full analysis
r2 -w ./vuln                       # Open in write mode (patching)
r2 -c 'aaa; pdf @ main' ./vuln     # One-liner analysis
r2 -q -c 'aaa; aflj' ./vuln        # Quiet mode, JSON output
```

### Analysis

```
aa         → Analyze all (basic)
aaa        → Analyze all (recursive, thorough)
aab        → Analyze all blocks
aaf        → Analyze all functions
aar        → Analyze all references
aac        → Analyze function calls
```

### Navigation & Listing

```
s main            → Seek to main
s 0x400abc        → Seek to address
s+0x10            → Seek forward 16 bytes
s-                → Previous location

pdf               → Print disassembly of current function
pd 20             → Print 20 disassembly lines
pdc               → Print decompiled C (requires r2dec/r2ghidra)
px 64             → Print 64 bytes (hexdump)
ps @ 0x401234     → Print string at address
```

### Functions

```
afl               → List all functions
afl | grep main   → Filter function list
afn newname       → Rename current function
afv               → List local variables
afi               → Function info
```

### Strings & Search

```
iz                → Strings in data section
izz               → All strings in binary
/ hello           → Search for ASCII string
/x deadbeef       → Search for hex bytes
/r 0x400abc       → Find cross-references to address
```

### Flags & Labels

```
f                 → List all flags
f sym.main        → Show flag address
fs              → List flag spaces
fs strings        → Switch to strings namespace
```

### Debugging Mode (`r2 -d ./vuln`)

```
dc                → Continue execution
ds                → Step (single instruction)
dso               → Step over (skip calls)
db 0x400abc       → Set breakpoint at address
db sym.vuln       → Break at function
dbi               → List breakpoints
dr                → Show registers
drr               → Show registers with derefs
dbt               → Backtrace
dm                → Memory map
dmp              → Memory permissions
```

### Writing / Patching

```
wa nop            → Assemble NOP at cursor
wx 9090           → Write raw bytes (NOPs)
wv 0xdeadbeef     → Write 4-byte value
r2 -w -c 'wa jmp 0x4005c0 @ 0x4004a0; wq' ./vuln
```

### Scripting with r2pipe

```python
import r2pipe

r2 = r2pipe.open('./vuln', flags=['-2'])   # -2 = quiet stderr
r2.cmd('aaa')

# Get function list as JSON
import json
funcs = json.loads(r2.cmd('aflj'))
for f in funcs:
    print(f['name'], hex(f['offset']))

# Disassemble main
print(r2.cmd('pdf @ main'))

r2.quit()
```

### Useful One-liners

```bash
# List all functions with addresses
r2 -qc 'aaa; aflj' ./vuln | python3 -m json.tool

# Find all calls to strcpy/gets/scanf
r2 -qc 'aaa; /r sym.imp.gets' ./vuln

# Dump strings with addresses
r2 -qc 'izj' ./vuln | python3 -c "import sys,json; [print(hex(x['vaddr']), x['string']) for x in json.load(sys.stdin)]"

# Check protections
r2 -qc 'i~canary,pic,nx,relro' ./vuln
```

---

## Visual Mode

```
V    → Enter visual mode (hex)
Vp   → Visual disassembly mode
VV   → Visual graph mode (function call graph)
q    → Quit visual mode
```

In visual mode:
```
hjkl  → Navigate (vim-like)
p/P   → Cycle print modes
:     → Enter command
/     → Search
```

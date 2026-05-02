# 🟡 GDB + PEDA

> GDB (GNU Debugger) enhanced with PEDA (Python Exploit Development Assistance).

## Installation

```bash
# PEDA
git clone https://github.com/longld/peda.git ~/peda
echo "source ~/peda/peda.py" >> ~/.gdbinit

# pwndbg (alternative, more modern)
git clone https://github.com/pwndbg/pwndbg ~/pwndbg
cd ~/pwndbg && ./setup.sh

# GEF (also popular)
bash -c "$(curl -fsSL https://gef.blah.cat/sh)"
```

---

## Quick Reference Cheatsheet

### Starting GDB

```bash
gdb ./vuln                    # Open binary
gdb ./vuln core               # Open with core dump
gdb -p 1234                   # Attach to PID
gdb --args ./vuln arg1 arg2   # Pass args
r2 -d ./vuln                  # via radare2 (for comparison)
```

### Basic Commands

| Command | Short | Description |
|---------|-------|-------------|
| `run` | `r` | Start execution |
| `run < input.txt` | | Run with stdin from file |
| `continue` | `c` | Continue execution |
| `next` | `n` | Step over |
| `step` | `s` | Step into |
| `nexti` | `ni` | Step over (instruction level) |
| `stepi` | `si` | Step into (instruction level) |
| `finish` | | Run until function returns |
| `quit` | `q` | Exit GDB |

### Breakpoints

```gdb
break main                    # Break at function
break *0x400abc               # Break at address
break vuln.c:42               # Break at source line
info breakpoints              # List breakpoints
delete 2                      # Delete breakpoint #2
disable 1                     # Disable breakpoint #1
watch *0x601080               # Watchpoint (memory write)
rwatch *0x601080              # Watchpoint (memory read)
```

### Examining Memory

```gdb
x/10gx $rsp                   # 10 × 8-byte hex from RSP
x/20wx 0x601000               # 20 × 4-byte hex from address
x/s 0x400700                  # Print string at address
x/i $rip                      # Disassemble instruction at RIP
x/10i main                    # Disassemble 10 instrs from main

# PEDA enhanced
pdisas main                   # PEDA disassemble
telescope $rsp 20             # Chain-dereference stack values
```

### Registers

```gdb
info registers                # All registers
p $rax                        # Print RAX
p/x $rip                      # Print RIP as hex
set $rax = 0                  # Set register value
```

### Stack Analysis

```gdb
info frame                    # Current stack frame
backtrace                     # Stack backtrace (bt)
frame 2                       # Switch to frame #2

# PEDA
telescope $rsp 30             # Visualize stack with dereferences
```

### PEDA Specific Commands

```gdb
checksec                      # Show binary mitigations
pattern create 200            # Create cyclic pattern
pattern offset 0x61616168     # Find offset from crash value
searchmem /bin/sh             # Search memory for string
find /bin/sh                  # Find pattern in mapped memory
ropgadget                     # Show ROP gadgets
dumpargs                      # Show function arguments
procinfo                      # Show process info
vmmap                         # Show memory map
```

### Useful GDB Scripting

```gdb
# .gdbinit snippet
set disassembly-flavor intel
set pagination off
set follow-fork-mode child

# On break, auto-show context
define hook-stop
  context
end
```

### Bypassing ASLR for Debugging

```bash
# Disable ASLR system-wide (requires root)
echo 0 | sudo tee /proc/sys/kernel/randomize_va_space

# Per-process (inside GDB)
set disable-randomization on
```

### Core Dump Analysis

```bash
ulimit -c unlimited           # Enable core dumps
./vuln                        # Run until crash
gdb ./vuln core               # Open core dump

# In GDB
where                         # Show crash location
info registers                # Check registers at crash
x/20gx $rsp                   # Stack around crash
```

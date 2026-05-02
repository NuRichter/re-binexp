# 🔴 Pwntools

> The CTF hacker's Swiss army knife for binary exploitation.

## Installation

```bash
pip install pwntools
# or
pip3 install --upgrade pwntools
```

## Directory Structure

```
pwntools/
├── basics/
│   ├── hello_pwn.py          # First pwntools script
│   ├── process_tubes.py      # Working with processes
│   ├── socket_tubes.py       # Remote connections
│   ├── elf_analysis.py       # ELF parsing & symbol lookup
│   └── shellcraft_demo.py    # Shellcode generation
├── exploits/
│   ├── buffer_overflow.py    # Classic stack overflow
│   ├── ret2libc.py           # Return-to-libc exploit
│   ├── rop_chain.py          # ROP gadget chaining
│   ├── format_string.py      # Format string exploits
│   └── heap_exploit.py       # Heap-based exploits
└── templates/
    ├── local_exploit.py      # Template for local binary
    ├── remote_exploit.py     # Template for remote CTF
    └── gdb_debug.py          # Template with GDB attach
```

## Quick Reference

### Process vs Remote

```python
from pwn import *

# Local process
p = process('./vuln')

# Remote connection
p = remote('ctf.challenge.com', 1337)

# With GDB attached
p = gdb.debug('./vuln', gdbscript='break main')
```

### ELF Operations

```python
elf = ELF('./vuln')

# Get function address
main_addr  = elf.sym['main']
puts_addr  = elf.sym['puts']
plt_puts   = elf.plt['puts']
got_puts   = elf.got['puts']

# Find strings
for addr, s in elf.search(b'/bin/sh'):
    print(hex(addr), s)
```

### Sending / Receiving

```python
p.sendline(b'hello')          # Send + newline
p.send(b'hello')              # Send only
p.recvline()                  # Receive one line
p.recvuntil(b'> ')            # Receive until delimiter
p.recv(1024)                  # Receive up to N bytes
p.interactive()               # Drop to interactive shell
```

### Packing

```python
p32(0xdeadbeef)               # 4-byte little-endian
p64(0xdeadbeefcafebabe)       # 8-byte little-endian
u32(b'\xef\xbe\xad\xde')      # Unpack 4 bytes
u64(b'\xbe\xba\xfe\xca...')   # Unpack 8 bytes
```

### Cyclic Pattern (Finding Offset)

```python
# Generate pattern
pattern = cyclic(200)
p.sendline(pattern)

# Find offset from crash address
offset = cyclic_find(0x6161616b)   # from EIP/RIP value
print(f"Offset: {offset}")
```

### ROP

```python
from pwn import ROP

elf = ELF('./vuln')
rop = ROP(elf)

rop.call('puts', [elf.got['puts']])
rop.call('main')

chain = rop.chain()
```

### Shellcode

```python
context.arch = 'amd64'
context.os   = 'linux'

shellcode = asm(shellcraft.sh())
shellcode = asm(shellcraft.linux.sh())   # explicit Linux
```

### Logging

```python
context.log_level = 'debug'   # Verbose
log.info("Leaked address: " + hex(leak))
log.success("Got shell!")
log.failure("Exploit failed")
```

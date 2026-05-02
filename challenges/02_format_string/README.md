# Challenge 02 — Format String

**Difficulty:** ⭐⭐ Medium  
**Category:** Binary Exploitation  
**Technique:** Format String → GOT Overwrite

---

## Description

The program passes user input directly to `printf()` without a format string specifier. This allows reading from the stack and writing to arbitrary memory addresses.

---

## Vulnerability

```c
printf(buf);   // BUG: should be printf("%s", buf);
```

With control over the format string, an attacker can:
- **Read** arbitrary memory: `%N$p`, `%N$s`
- **Write** arbitrary values: `%N$n` (writes count of chars printed)

---

## Exploit Strategy

### Reading stack values
```
%1$p.%2$p.%3$p...    → Print stack as pointers
%6$s                  → Print string at address on stack
```

### Writing (GOT overwrite)
`fmtstr_payload()` from pwntools generates a payload that writes `win_addr` into `GOT[exit]`. The next call to `exit()` will jump to `win()` instead.

---

## Step-by-step

1. **Probe** — send `AAAA.%6$p` → look for `0x41414141` to confirm offset
2. **Overwrite** — `fmtstr_payload(6, {got_exit: win_addr})`
3. **Trigger** — program eventually calls `exit()` → `win()` runs

---

## Key Concepts

- Format string argument indexing: `%N$...`
- `%n` writes the number of bytes printed so far
- GOT (Global Offset Table) stores resolved library addresses
- Partial RELRO = GOT is still writable

---

## Solution

```bash
make solve
```

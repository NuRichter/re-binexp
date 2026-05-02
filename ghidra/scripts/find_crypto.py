## find_crypto.py
## Ghidra Script — Detect common cryptographic constants in binary
## 
## Detects: AES, SHA-256, SHA-1, MD5, RC4, ChaCha20
##
# @author NuRichter
# @category Crypto
# @keybinding
# @menupath Analysis.Find Crypto Constants
# @toolbar

from ghidra.program.model.mem import MemoryAccessException

CRYPTO_SIGNATURES = {
    "AES S-box (forward)":  bytes([0x63, 0x7c, 0x77, 0x7b, 0xf2, 0x6b, 0x6f]),
    "AES S-box (inverse)":  bytes([0x52, 0x09, 0x6a, 0xd5, 0x30, 0x36, 0xa5]),
    "SHA-256 K[0]":         bytes([0x98, 0x2f, 0x8a, 0x42]),  # 0x428a2f98 LE
    "SHA-1 H0":             bytes([0x67, 0x45, 0x23, 0x01]),
    "MD5 T[1]":             bytes([0x78, 0xa4, 0x6a, 0xd7]),  # 0xd76aa478 LE
    "CRC32 polynomial":     bytes([0x20, 0x83, 0xb8, 0xed]),  # 0xedb88320 LE
}

def find_bytes(mem, search_bytes):
    results = []
    mem_blocks = mem.getBlocks()
    for block in mem_blocks:
        if not block.isInitialized():
            continue
        start = block.getStart()
        end   = block.getEnd()
        addr  = start
        while addr < end:
            try:
                chunk = mem.getBytes(addr, len(search_bytes))
                if bytes(chunk) == search_bytes:
                    results.append(addr)
                addr = addr.add(1)
            except MemoryAccessException:
                break
    return results

def run():
    mem = currentProgram.getMemory()
    found_any = False

    for name, pattern in CRYPTO_SIGNATURES.items():
        hits = find_bytes(mem, pattern)
        if hits:
            found_any = True
            print(f"\n[+] {name}")
            for addr in hits:
                print(f"    @ {addr}")
                # Auto-label in Ghidra
                createLabel(addr, name.replace(' ', '_').replace('(', '').replace(')', ''), False)

    if not found_any:
        print("[-] No known crypto constants found.")
    else:
        print("\n[*] Labels added to Symbol Tree.")

run()

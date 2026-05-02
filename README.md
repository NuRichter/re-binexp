# 🔬 Reverse Engineering · Binary Exploitation

> A comprehensive toolkit, cheatsheet collection, and challenge lab for RE/BinExp enthusiasts.

```
 ██████╗ ███████╗    ██████╗ ██╗███╗   ██╗███████╗██╗  ██╗██████╗ 
 ██╔══██╗██╔════╝    ██╔══██╗██║████╗  ██║██╔════╝╚██╗██╔╝██╔══██╗
 ██████╔╝█████╗      ██████╔╝██║██╔██╗ ██║█████╗   ╚███╔╝ ██████╔╝
 ██╔══██╗██╔══╝      ██╔══██╗██║██║╚██╗██║██╔══╝   ██╔██╗ ██╔═══╝ 
 ██║  ██║███████╗    ██████╔╝██║██║ ╚████║███████╗██╔╝ ██╗██║     
 ╚═╝  ╚═╝╚══════╝    ╚═════╝ ╚═╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝╚═╝     
```

![RE/BinExp](https://img.shields.io/badge/Reverse%20Engineering-Binary%20Exploitation-red?style=for-the-badge&logo=gnu&logoColor=white)
![PWN](https://img.shields.io/badge/CTF-PWN-orange?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

---

## 🧰 Toolchain

| Tool | Purpose | Category |
|------|---------|----------|
| [🔴 Pwntools](./pwntools/) | Exploit development framework | Exploitation |
| [🟡 GDB + PEDA](./gdb-peda/) | Dynamic analysis & debugging | Debugging |
| [🟢 Ghidra](./ghidra/) | Static analysis / decompiler | Reversing |
| [🔵 Radare2](./radare2/) | Multi-purpose binary analysis | Reversing |
| [🟣 IDA Free](./ida-free/) | Disassembly & decompilation | Reversing |
| [🐳 CTF Docker](./ctf-docker/) | Isolated CTF environments | Infrastructure |

---

## 📁 Repository Structure

```
re-binexp/
├── 📂 pwntools/           # Exploit scripts & pwntools templates
├── 📂 gdb-peda/           # GDB configs, scripts, & PEDA tips
├── 📂 ghidra/             # Ghidra scripts & analysis workflows
├── 📂 radare2/            # r2 scripts & pipelines
├── 📂 ida-free/           # IDA Free tips & scripts
├── 📂 ctf-docker/         # Docker environments for CTF
├── 📂 challenges/         # Practice binaries with solutions
│   ├── 01_buffer_overflow/
│   ├── 02_format_string/
│   ├── 03_ret2libc/
│   ├── 04_rop_chain/
│   ├── 05_heap_exploitation/
│   ├── 06_shellcoding/
│   ├── 07_canary_bypass/
│   └── 08_aslr_bypass/
└── 📂 resources/          # Cheatsheets, references, writeups
```

---

## 🚀 Quick Start

### 1. Setup Environment

```bash
# Clone repository
git clone https://github.com/NuRichter/re-binexp.git
cd re-binexp

# Install all tools via Docker (recommended)
cd ctf-docker
docker-compose up -d

# OR install manually
chmod +x resources/install_tools.sh
./resources/install_tools.sh
```

### 2. Start a Challenge

```bash
cd challenges/01_buffer_overflow
make          # Compile vulnerable binary
make solve    # Run exploit
```

---

## 📚 Topics Covered

### Binary Exploitation
- [x] Stack Buffer Overflow
- [x] Format String Vulnerability  
- [x] Return-to-libc (ret2libc)
- [x] ROP Chain Construction
- [x] Heap Exploitation (UAF, Double Free, Tcache)
- [x] Stack Canary Bypass
- [x] ASLR/PIE Bypass
- [x] RELRO Bypass
- [x] Shellcode Writing (x86/x64)

### Reverse Engineering
- [x] Static Analysis (Ghidra, IDA)
- [x] Dynamic Analysis (GDB + PEDA)
- [x] Anti-debug Detection & Bypass
- [x] Unpacking & Deobfuscation
- [x] Radare2 Scripting

---

## 🏆 Challenge Index

| # | Name | Category | Technique | Difficulty |
|---|------|---------|-----------|------------|
| 01 | Classic Overflow | BinExp | Buffer Overflow | ⭐ |
| 02 | Format Me | BinExp | Format String | ⭐⭐ |
| 03 | Back to Libc | BinExp | ret2libc | ⭐⭐ |
| 04 | ROP Star | BinExp | ROP Chain | ⭐⭐⭐ |
| 05 | Heap Havoc | BinExp | Heap Exploit | ⭐⭐⭐ |
| 06 | Shell Artist | BinExp | Shellcoding | ⭐⭐ |
| 07 | Canary Cracker | BinExp | Canary Bypass | ⭐⭐⭐ |
| 08 | Slide Past ASLR | BinExp | ASLR Bypass | ⭐⭐⭐⭐ |

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first.

See [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines.

---

## ⚠️ Disclaimer

> This repository is for **educational purposes only**. All tools and techniques are intended to be used in legal CTF competitions, authorized penetration testing, and personal learning environments. The author is not responsible for any misuse.

---

## 📜 License

[MIT License](./LICENSE) — © 2026 NuRichter

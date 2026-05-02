#!/usr/bin/env bash
# install_tools.sh — Install all RE/BinExp tools on Ubuntu/Debian
# Usage: chmod +x install_tools.sh && ./install_tools.sh

set -euo pipefail

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

info()    { echo -e "${GREEN}[+]${NC} $*"; }
warning() { echo -e "${YELLOW}[!]${NC} $*"; }
error()   { echo -e "${RED}[-]${NC} $*"; }

# ── Check OS ─────────────────────────────────────────────────────────────────
if [[ ! -f /etc/debian_version ]]; then
    warning "This script is designed for Ubuntu/Debian. Proceed with caution."
fi

# ── System packages ───────────────────────────────────────────────────────────
info "Installing system packages..."
sudo apt-get update -qq
sudo apt-get install -y \
    build-essential gcc g++ gcc-multilib g++-multilib \
    gdb gdb-multiarch nasm \
    python3 python3-pip python3-dev \
    ltrace strace binutils file xxd \
    git curl wget vim tmux \
    netcat-openbsd socat ruby \
    libc6-dbg libc6:i386 libstdc++6:i386 \
    checksec

# ── Pwntools ─────────────────────────────────────────────────────────────────
info "Installing pwntools..."
pip3 install --upgrade pip
pip3 install pwntools ROPgadget ropper capstone keystone-engine \
             unicorn pycryptodome r2pipe

# ── GDB PEDA ─────────────────────────────────────────────────────────────────
info "Installing GDB PEDA..."
if [[ ! -d ~/peda ]]; then
    git clone https://github.com/longld/peda.git ~/peda
    echo "source ~/peda/peda.py" >> ~/.gdbinit
    info "PEDA installed."
else
    warning "PEDA already installed at ~/peda"
fi

# ── GDB settings ─────────────────────────────────────────────────────────────
info "Configuring GDB..."
{
    echo "set disassembly-flavor intel"
    echo "set pagination off"
    echo "set disable-randomization on"
} >> ~/.gdbinit

# ── Radare2 ──────────────────────────────────────────────────────────────────
info "Installing radare2..."
if ! command -v r2 &>/dev/null; then
    sudo apt-get install -y radare2
else
    warning "radare2 already installed: $(r2 -v | head -1)"
fi

# ── one_gadget ───────────────────────────────────────────────────────────────
info "Installing one_gadget..."
if ! command -v one_gadget &>/dev/null; then
    gem install one_gadget
else
    warning "one_gadget already installed"
fi

# ── ROPgadget ────────────────────────────────────────────────────────────────
info "Verifying ROPgadget..."
if ! command -v ROPgadget &>/dev/null; then
    pip3 install ROPgadget
fi

# ── pwndbg (optional, full-featured alternative to PEDA) ─────────────────────
read -r -p "[?] Install pwndbg as well? (replaces PEDA in .gdbinit) [y/N] " PWNDBG
if [[ "${PWNDBG,,}" == "y" ]]; then
    info "Installing pwndbg..."
    if [[ ! -d ~/pwndbg ]]; then
        git clone https://github.com/pwndbg/pwndbg ~/pwndbg
        cd ~/pwndbg && ./setup.sh
        cd -
    else
        warning "pwndbg already installed at ~/pwndbg"
    fi
fi

# ── Verify installations ──────────────────────────────────────────────────────
echo ""
info "=== Installation Summary ==="
declare -A tools=(
    ["python3"]="python3 --version"
    ["pwntools"]="python3 -c 'import pwn; print(pwn.__version__)'"
    ["gdb"]="gdb --version | head -1"
    ["r2"]="r2 -v 2>/dev/null | head -1"
    ["ROPgadget"]="ROPgadget --version"
    ["checksec"]="checksec --version 2>/dev/null || echo 'installed'"
    ["one_gadget"]="one_gadget --version 2>/dev/null || echo 'installed'"
)

for tool in "${!tools[@]}"; do
    if eval "${tools[$tool]}" &>/dev/null; then
        info "  ✓ $tool"
    else
        error "  ✗ $tool — installation may have failed"
    fi
done

echo ""
info "Done! Restart your terminal for all changes to take effect."
info "For Ghidra and IDA Free, download manually from their official sites."

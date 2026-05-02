# CTF Pwn Environment — Ubuntu 22.04 + pwntools + GDB + PEDA
# Based on: ubuntu:22.04
#
# Tools included:
#   - pwntools (Python 3)
#   - GDB with PEDA, pwndbg, GEF
#   - ROPgadget, ropper
#   - checksec
#   - one_gadget
#   - libc-database
#   - radare2
#   - ltrace, strace
#   - nasm (assembler)

FROM ubuntu:22.04

LABEL maintainer="NuRichter"
LABEL description="CTF Binary Exploitation Environment"

ARG DEBIAN_FRONTEND=noninteractive
ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8

# ── System packages ───────────────────────────────────────────────────────────
RUN apt-get update && apt-get install -y \
    # Build tools
    build-essential \
    gcc \
    g++ \
    gcc-multilib \
    g++-multilib \
    gdb \
    gdb-multiarch \
    nasm \
    # Python
    python3 \
    python3-pip \
    python3-dev \
    # Analysis
    ltrace \
    strace \
    binutils \
    elfutils \
    file \
    xxd \
    hexdump \
    readelf \
    objdump \
    # Utilities
    git \
    curl \
    wget \
    vim \
    tmux \
    netcat-openbsd \
    socat \
    # Libs (32-bit support)
    libc6-dbg \
    libc6:i386 \
    libstdc++6:i386 \
    # Misc
    locales \
    openssh-client \
    && rm -rf /var/lib/apt/lists/*

# ── Python packages ───────────────────────────────────────────────────────────
RUN pip3 install --upgrade pip && \
    pip3 install \
        pwntools \
        ROPgadget \
        ropper \
        capstone \
        keystone-engine \
        unicorn \
        angr \
        z3-solver \
        pycryptodome \
        requests

# ── Checksec ─────────────────────────────────────────────────────────────────
RUN apt-get update && apt-get install -y checksec && \
    rm -rf /var/lib/apt/lists/*

# ── GDB PEDA ─────────────────────────────────────────────────────────────────
RUN git clone https://github.com/longld/peda.git /opt/peda && \
    echo "source /opt/peda/peda.py" >> /root/.gdbinit

# ── pwndbg ───────────────────────────────────────────────────────────────────
RUN git clone https://github.com/pwndbg/pwndbg /opt/pwndbg && \
    cd /opt/pwndbg && \
    ./setup.sh

# ── Radare2 ──────────────────────────────────────────────────────────────────
RUN apt-get update && apt-get install -y radare2 && \
    rm -rf /var/lib/apt/lists/*

# ── one_gadget ───────────────────────────────────────────────────────────────
RUN apt-get update && apt-get install -y ruby && \
    gem install one_gadget && \
    rm -rf /var/lib/apt/lists/*

# ── GDB settings ─────────────────────────────────────────────────────────────
RUN echo "set disassembly-flavor intel" >> /root/.gdbinit && \
    echo "set pagination off"           >> /root/.gdbinit && \
    echo "set disable-randomization on" >> /root/.gdbinit

# ── tmux config ──────────────────────────────────────────────────────────────
COPY configs/tmux.conf /root/.tmux.conf

# ── Working directory ─────────────────────────────────────────────────────────
WORKDIR /pwn

# ── Entrypoint ────────────────────────────────────────────────────────────────
CMD ["/bin/bash"]

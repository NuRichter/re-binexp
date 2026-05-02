# 🐳 CTF Docker

> Reproducible, isolated environments for binary exploitation and CTF challenges.

## Included Environments

| Environment | Description |
|-------------|-------------|
| `pwn-base` | Full pwntools + gdb + peda environment |
| `libc-lab` | Multiple libc versions for ret2libc practice |
| `challenge` | Isolated environment to serve a CTF challenge |

---

## Quick Start

```bash
# Build and start all environments
docker-compose up -d

# Open a shell in the main pwn environment
docker exec -it ctf-pwn bash

# Open a shell with a specific challenge
docker exec -it ctf-challenge bash
```

---

## Files

```
ctf-docker/
├── Dockerfile              # Main pwntools/GDB environment
├── docker-compose.yml      # Multi-container setup
├── configs/
│   ├── gdbinit             # GDB config for container
│   └── tmux.conf           # Tmux config for split panes
└── envs/
    ├── libc-2.27/          # Ubuntu 18.04 libc environment
    ├── libc-2.31/          # Ubuntu 20.04 libc environment
    └── libc-2.35/          # Ubuntu 22.04 libc environment
```

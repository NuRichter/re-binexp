# Contributing to RE/BinExp

Thank you for contributing! Here are the guidelines:

## Adding a Challenge

1. Create a directory under `challenges/` with a number prefix: `09_your_challenge/`
2. Include:
   - `vuln.c` — vulnerable C source
   - `Makefile` — with `all`, `solve`, and `clean` targets
   - `solve.py` — pwntools exploit script
   - `README.md` — description, vulnerability, and walkthrough

## Adding a Script

- Pwntools scripts → `pwntools/exploits/` or `pwntools/templates/`
- GDB scripts → `gdb-peda/scripts/`
- Ghidra scripts → `ghidra/scripts/`
- Radare2 scripts → `radare2/scripts/`

## Code Style

- Python: follow PEP8, use type hints where possible
- C: compile cleanly with `-Wall -Wextra`
- Scripts: include a comment header explaining purpose

## Pull Request Process

1. Fork the repo
2. Create a feature branch: `git checkout -b feat/your-feature`
3. Commit with clear messages
4. Push and open a PR

## Reporting Issues

Use the GitHub Issues templates provided.

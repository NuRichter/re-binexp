# Challenge 01 — Buffer Overflow
# Makefile

CC      := gcc
CFLAGS  := -m64 \
            -fno-stack-protector \
            -z execstack \
            -no-pie \
            -w \
            -g

BINARY  := vuln
SOURCE  := vuln.c

.PHONY: all clean solve checksec

all: $(BINARY) flag.txt

$(BINARY): $(SOURCE)
	$(CC) $(CFLAGS) -o $@ $<
	@echo "[+] Built: $(BINARY)"
	@echo "[!] Mitigations intentionally disabled for practice."

flag.txt:
	@echo "flag{buff3r_0v3rfl0w_m4st3r}" > flag.txt

checksec: $(BINARY)
	checksec --file=$(BINARY)

solve: all
	python3 solve.py

gdb: all
	gdb -q $(BINARY)

clean:
	rm -f $(BINARY) flag.txt core

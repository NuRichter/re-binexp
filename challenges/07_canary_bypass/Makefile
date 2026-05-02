# Challenge 07 — 07_canary_bypass
CC     := gcc
CFLAGS := -m64 -fstack-protector-all -no-pie -w -g
BINARY := vuln
SOURCE := vuln.c

.PHONY: all clean solve checksec

all: $(BINARY) flag.txt

$(BINARY): $(SOURCE)
	$(CC) $(CFLAGS) -o $@ $<

flag.txt:
	@echo "flag{c4n4ry_l34k3d_byp4ss}" > flag.txt

checksec: $(BINARY)
	checksec --file=$(BINARY)

solve: all
	python3 solve.py

gdb: all
	gdb -q $(BINARY)

clean:
	rm -f $(BINARY) flag.txt core

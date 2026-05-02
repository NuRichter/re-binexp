# Challenge 08 — 08_aslr_bypass
CC     := gcc
CFLAGS := -m64 -fstack-protector-all -pie -fpie -w -g
BINARY := vuln
SOURCE := vuln.c

.PHONY: all clean solve checksec

all: $(BINARY) flag.txt

$(BINARY): $(SOURCE)
	$(CC) $(CFLAGS) -o $@ $<

flag.txt:
	@echo "flag{4slr_p13_d3f34t3d}" > flag.txt

checksec: $(BINARY)
	checksec --file=$(BINARY)

solve: all
	python3 solve.py

gdb: all
	gdb -q $(BINARY)

clean:
	rm -f $(BINARY) flag.txt core

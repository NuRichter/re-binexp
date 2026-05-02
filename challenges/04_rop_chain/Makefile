# Challenge 04 — 04_rop_chain
CC     := gcc
CFLAGS := -m64 -fno-stack-protector -Wl,-z,relro,-z,now -no-pie -w -g
BINARY := vuln
SOURCE := vuln.c

.PHONY: all clean solve checksec

all: $(BINARY) flag.txt

$(BINARY): $(SOURCE)
	$(CC) $(CFLAGS) -o $@ $<

flag.txt:
	@echo "flag{r0p_ch41n_g4dg3ts}" > flag.txt

checksec: $(BINARY)
	checksec --file=$(BINARY)

solve: all
	python3 solve.py

gdb: all
	gdb -q $(BINARY)

clean:
	rm -f $(BINARY) flag.txt core

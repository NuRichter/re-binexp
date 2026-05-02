# Challenge 03 — ret2libc
CC     := gcc
CFLAGS := -m64 -fno-stack-protector -no-pie -w -g
BINARY := vuln
SOURCE := vuln.c

.PHONY: all clean solve checksec

all: $(BINARY) flag.txt

$(BINARY): $(SOURCE)
	$(CC) $(CFLAGS) -o $@ $<
	@echo "[+] Built: $(BINARY)"

flag.txt:
	@echo "flag{r3t2l1bc_n0_sh3llc0d3}" > flag.txt

checksec: $(BINARY)
	checksec --file=$(BINARY)

solve: all
	python3 solve.py

clean:
	rm -f $(BINARY) flag.txt core

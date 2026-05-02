# Challenge 02 — Format String
CC      := gcc
CFLAGS  := -m64 -fno-stack-protector -no-pie -w -g
BINARY  := vuln
SOURCE  := vuln.c

.PHONY: all clean solve checksec

all: $(BINARY) flag.txt

$(BINARY): $(SOURCE)
	$(CC) $(CFLAGS) -o $@ $<
	@echo "[+] Built: $(BINARY)"

flag.txt:
	@echo "flag{f0rm4t_5tr1ng_l34k}" > flag.txt

checksec: $(BINARY)
	checksec --file=$(BINARY)

solve: all
	python3 solve.py

gdb: all
	gdb -q $(BINARY)

clean:
	rm -f $(BINARY) flag.txt core

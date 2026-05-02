# Challenge 06 — 06_shellcoding
CC     := gcc
CFLAGS := -m64 -fno-stack-protector -z execstack -no-pie -w -g
BINARY := vuln
SOURCE := vuln.c

.PHONY: all clean solve checksec

all: $(BINARY) flag.txt

$(BINARY): $(SOURCE)
	$(CC) $(CFLAGS) -o $@ $<

flag.txt:
	@echo "flag{sh3llc0d3_3x3cut10n}" > flag.txt

checksec: $(BINARY)
	checksec --file=$(BINARY)

solve: all
	python3 solve.py

gdb: all
	gdb -q $(BINARY)

clean:
	rm -f $(BINARY) flag.txt core

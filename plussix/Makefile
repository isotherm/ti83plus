KEY ?= build/rabbitsign-2.1/keys/0104.key
SIGN = rabbitsign $(if $(wildcard $(KEY)),-k $(KEY))
export PATH := $(CURDIR)/build/usr/bin:$(PATH)
all: build/PlusSix.8xk

build/PlusSix.bin: plussix.asm build/core.bin
	mkdir -p build
	pasmo --bin $< $@ build/PlusSix.sym

build/PlusSix.8xk: build/PlusSix.bin
	$(SIGN) -b -g -o $@ $<
	$(SIGN) -c $@

build/Probe.bin: plussix.asm probe.inc build/core.bin
	pasmo --bin --equ PROBE=1 $< $@ build/Probe.sym

build/Probe.8xk: build/Probe.bin
	$(SIGN) -b -g -o $@ $<
	$(SIGN) -c $@

.PHONY: all test
.DELETE_ON_ERROR:
test: all build/Probe.8xk
	python3 check_math.py
	python3 bit5.py
	python3 test.py

build/core.bin: arithmetic.c limbs.h pack.py
	mkdir -p build
	sdcc -mz80 --reserve-regs-iy --opt-code-size --no-std-crt0 --code-loc 0x4400 -o build/core.ihx arithmetic.c
	python3 pack.py

.PHONY: cabamap
cabamap:
	python3 cabamap.py

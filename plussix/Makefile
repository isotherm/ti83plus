KEY ?= build/rabbitsign-2.1/keys/0104.key
SIGN = rabbitsign $(if $(wildcard $(KEY)),-k $(KEY))
export PATH := $(CURDIR)/build/usr/bin:$(PATH)
all: build/PlusSix.8xk

build/PlusSix.bin: src/plussix.asm src/gate.inc build/desk.bin build/poly.bin build/core.bin
	mkdir -p build
	pasmo --bin $< $@ build/PlusSix.sym

build/PlusSix.8xk: build/PlusSix.bin
	$(SIGN) -b -g -o $@ $<
	$(SIGN) -c $@

build/Probe.bin: src/plussix.asm src/gate.inc build/desk.bin build/poly.bin tests/probe.inc build/core.bin
	pasmo --bin --equ PROBE=1 $< $@ build/Probe.sym

build/Probe.8xk: build/Probe.bin
	$(SIGN) -b -g -o $@ $<
	$(SIGN) -c $@

.PHONY: all test
.DELETE_ON_ERROR:
test: all build/Probe.8xk
	python3 tests/check_math.py
	python3 tests/check_poly.py
	python3 research/bit5.py
	python3 tests/test.py
	python3 tests/desk.py

build/core.bin: src/arithmetic.c src/limbs.h tools/pack.py
	mkdir -p build
	sdcc -mz80 --reserve-regs-iy --opt-code-size --no-std-crt0 --code-loc 0x4400 -o build/core.ihx src/arithmetic.c
	python3 tools/pack.py

.PHONY: cabamap
cabamap:
	python3 research/cabamap.py

build/%.bin: src/%.c src/desk.h tools/bank.py
	mkdir -p build
	sdcc -mz80 --reserve-regs-iy --opt-code-size --no-std-crt0 --code-loc 0x4003 -o build/$*.ihx $<
	python3 tools/bank.py $*
build/poly.bin: src/calculus.h src/advanced.h
build/desk.bin: src/graph.h

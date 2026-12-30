KEY ?= build/rabbitsign-2.1/keys/0104.key
SIGN = rabbitsign $(if $(wildcard $(KEY)),-k $(KEY))
export PATH := $(CURDIR)/build/usr/bin:$(PATH)
all: build/Exact.8xk

build/Exact.bin: exact.asm
	mkdir -p build
	pasmo --bin $< $@ build/Exact.sym

build/Exact.8xk: build/Exact.bin
	$(SIGN) -b -g -o $@ $<
	$(SIGN) -c $@

build/Probe.bin: exact.asm probe.inc
	pasmo --bin --equ PROBE=1 $< $@ build/Probe.sym

build/Probe.8xk: build/Probe.bin
	$(SIGN) -b -g -o $@ $<
	$(SIGN) -c $@

.PHONY: all test
.DELETE_ON_ERROR:
test: all build/Probe.8xk
	python3 test.py

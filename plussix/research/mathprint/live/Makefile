# Run from plussix. Keep the standard build and pinned research package intact.
export PATH := $(CURDIR)/build/usr/bin:$(PATH)
D := research/mathprint/live
B := build/mp
FLAGS := -mz80 --reserve-regs-iy --opt-code-size --max-allocs-per-node 2000
KEY ?= build/rabbitsign-2.1/keys/0104.key

all: $(B)/P6MP.8xk
$(B)/adapter.bin: $(D)/adapter.c src/surds.c src/checked.h src/desk.h src/partials.h src/coeff.h tools/bank.py
	mkdir -p $(B)
	sdcc $(FLAGS) -Isrc -c -o $(B)/adapter.rel $<
	sdcc $(FLAGS) --no-std-crt0 --code-loc 0x4003 -o $(B)/adapter.ihx $(B)/adapter.rel
	python3 tools/bank.py mp/adapter
$(B)/P6MP.8xk: $(D)/app.asm $(B)/adapter.bin
	pasmo --bin $< $(B)/P6MP.bin $(B)/P6MP.sym
	rabbitsign -b -g -k $(KEY) -o $@ $(B)/P6MP.bin
	rabbitsign -k $(KEY) -c $@
.DELETE_ON_ERROR:

.PHONY: test
test: all
	PYTHONPATH=tests python3 $(D)/test.py
	PYTHONPATH=tests python3 $(D)/boundary.py

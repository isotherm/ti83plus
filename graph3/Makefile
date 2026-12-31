# Use the local PlusSix signing tools when available.
export PATH := $(CURDIR)/../plussix/build/usr/bin:$(PATH)
RABBITSIGN ?= rabbitsign
KEY ?= $(wildcard ../plussix/build/rabbitsign-2.1/keys/0104.key)
SIGN = $(RABBITSIGN) $(if $(KEY),-k "$(KEY)")
CZ80 := ../cz80
ASM := $(CZ80)/build/cz80
TABLE := $(CZ80)/tasm80.tab
INCLUDES := $(CZ80)/include

.PHONY: all test size exercise clean FORCE
.DELETE_ON_ERROR:
all: build/Graph3.8xk build/Graph3.sym

# Let the assembler's Makefile decide whether its binary needs rebuilding.
$(ASM): FORCE
	$(MAKE) -C $(CZ80)

build/Graph3.bin build/Graph3.sym &: $(ASM) $(TABLE) $(INCLUDES)/app.inc $(INCLUDES)/ti83plus.inc \
                  $(wildcard src/*.asm src/*/*.asm) Makefile
	mkdir -p build
	$(ASM) -s build/Graph3.sym $(TABLE) $(INCLUDES) src/graph3.asm build/Graph3.bin

build/Graph3.8xk: build/Graph3.bin $(KEY)
	$(SIGN) -b -g -o $@ $<
	$(SIGN) -c $@

size: all
	python3 tools/verify.py

test: all
	$(SIGN) -c build/Graph3.8xk
	tail -c +129 build/Graph3.bin | sha256sum -c release.sha256
	python3 tools/verify.py --release

TILEM ?= ../bcall-reference/.cache/tilem-2.0/emu
ROM ?= ../bcall-reference/.cache/ti83plus.rom

build/runner: tests/runner.c ../plussix/tests/tilem_shims.h $(TILEM)/libtilemcore.a
	mkdir -p build
	$(CC) -O2 -I$(TILEM) $< $(TILEM)/libtilemcore.a -lm -o $@

exercise: all build/runner
	$(SIGN) -c build/Graph3.8xk
	python3 -B tests/exercise.py "$(ROM)"

clean:
	rm -rf build

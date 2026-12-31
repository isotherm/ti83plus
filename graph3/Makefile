# Use the local PlusSix signing tools when available.
export PATH := $(CURDIR)/../plussix/build/usr/bin:$(PATH)
RABBITSIGN ?= rabbitsign
KEY ?= $(wildcard ../plussix/build/rabbitsign-2.1/keys/0104.key)
SIGN = $(RABBITSIGN) $(if $(KEY),-k "$(KEY)")
CZ80 := ../cz80
ASM := $(CZ80)/build/cz80
TABLE := $(CZ80)/tasm80.tab
INCLUDES := $(CZ80)/include

.PHONY: all test clean FORCE
.DELETE_ON_ERROR:
all: build/Graph3.8xk

# Let the assembler's Makefile decide whether its binary needs rebuilding.
$(ASM): FORCE
	$(MAKE) -C $(CZ80)

build/Graph3.bin: $(ASM) $(TABLE) $(INCLUDES)/app.inc $(INCLUDES)/ti83plus.inc \
                  $(wildcard src/*.asm src/*/*.asm) Makefile
	mkdir -p build
	$(ASM) $(TABLE) $(INCLUDES) src/graph3.asm $@

build/Graph3.8xk: build/Graph3.bin $(KEY)
	$(SIGN) -b -g -o $@ $<
	$(SIGN) -c $@

test: all
	$(SIGN) -c build/Graph3.8xk
	tail -c +129 build/Graph3.bin | sha256sum -c release.sha256
	python3 tools/verify.py build/Graph3.bin build/Graph3.8xk

clean:
	rm -rf build

KEY ?= build/rabbitsign-2.1/keys/0104.key
SIGN = rabbitsign $(if $(wildcard $(KEY)),-k $(KEY))
export PATH := $(CURDIR)/build/usr/bin:$(PATH)
all: build/PlusSix.8xk

build/contexts.bin: src/contexts.asm src/graph_ui.inc src/field.inc src/basic.inc src/gate.inc build/core.bin
	mkdir -p build
	pasmo --bin $< $@ build/contexts.sym

build/PlusSix.bin: src/plussix.asm src/graph.inc src/scroll.asm tools/append.py build/contexts.bin src/entry.inc src/field.inc src/menu.inc src/gate.inc build/surds.bin build/language.bin build/calculus.bin build/poly.bin build/desk.bin build/advanced.bin build/core.bin
	mkdir -p build
	pasmo --bin $< $@ build/PlusSix.sym
	python3 tools/append.py $@

build/PlusSix.8xk: build/PlusSix.bin
	$(SIGN) -b -g -o $@ $<
	$(SIGN) -c $@

build/Probe.bin: src/plussix.asm src/graph.inc src/scroll.asm tools/append.py build/contexts.bin src/entry.inc src/field.inc src/menu.inc src/gate.inc build/surds.bin build/language.bin build/calculus.bin build/poly.bin build/desk.bin tests/probe.inc build/core.bin
	pasmo --bin --equ PROBE=1 $< $@ build/Probe.sym
	python3 tools/append.py $@

build/Probe.8xk: build/Probe.bin
	$(SIGN) -b -g -o $@ $<
	$(SIGN) -c $@

.PHONY: all test
.DELETE_ON_ERROR:
test: all build/Probe.8xk
	python3 tests/check_kernels.py
	python3 tests/check_advanced.py
	python3 tests/check_math.py --linked
	python3 research/bcd/bench.py --release
	python3 tests/check_poly.py --linked
	python3 tests/check_calculus.py
	python3 tests/check_surds.py --linked
	python3 research/bit5.py
	python3 research/home.py
	python3 tests/test.py
	python3 tests/desk.py
	python3 tests/home.py
	python3 tests/results.py
	python3 tests/scroll.py
	python3 tests/contexts.py
	python3 tests/entry.py
	python3 tests/basic.py
	python3 research/tokens.py
	python3 tests/algebra.py
	python3 tests/history.py

build/core.bin: build/multiply.rel build/arithmetic.rel tools/pack.py
	mkdir -p build
	sdcc -mz80 --reserve-regs-iy --opt-code-size --no-std-crt0 --code-loc 0x4400 -o build/core.ihx build/multiply.rel build/arithmetic.rel
	python3 tools/pack.py

.PHONY: cabamap
cabamap:
	python3 research/cabamap.py

ZFLAGS = -mz80 --reserve-regs-iy --opt-code-size
build/%.rel: src/%.c src/desk.h
	mkdir -p build
	sdcc $(ZFLAGS) -c -o $@ $<

build/calculus.rel: src/curve.h src/links.h src/linked_functions.h src/polynomial.h src/calculus.h src/checked.h src/methods.h src/quotients.h src/endpoints.h
build/calculus.rel: ZFLAGS += --max-allocs-per-node 1600
build/poly.rel: src/trace.h src/graph_expr.h src/polynomial.h src/calculus.h src/advanced.h src/higher.h
# Bound SDCC register allocation time on the Home submission parser.
build/desk.rel: ZFLAGS += --max-allocs-per-node 1500
build/desk.rel: src/glyphs.h src/names.h src/graph.h src/typeset.h src/viewport.h src/scroll.h src/matrix_view.h src/journal.h src/home.h
build/poly.rel build/surds.rel build/calculus.rel: src/checked.h src/coeff.h
build/language.rel: src/prepare.h src/names.h src/journal.h src/glyphs.h src/export.h src/calls.h
build/language.rel: ZFLAGS += --max-allocs-per-node 1500
build/surds.rel: src/partials.h src/analysis.h src/curve.h src/compile.h
build/surds.rel: ZFLAGS += --max-allocs-per-node 2000
build/advanced.rel: src/polynomial.h src/checked.h src/coeff.h src/systems.h src/operands.h src/extra_integrals.h src/equation_slot.h
build/advanced.rel: ZFLAGS += --max-allocs-per-node 1200
build/advanced.bin build/desk.bin build/poly.bin build/surds.bin build/language.bin build/calculus.bin: build/%.bin: build/%.rel tools/bank.py
	sdcc $(ZFLAGS) --no-std-crt0 --code-loc 0x4003 -o build/$*.ihx $<
	python3 tools/bank.py $*

.PHONY: compatibility test-119 verify
compatibility: all
	python3 tests/compat.py

test-119: all build/Probe.8xk
	PLUS_OS=119 python3 research/home.py
	PLUS_OS=119 python3 tests/test.py
	PLUS_OS=119 python3 tests/desk.py
	PLUS_OS=119 python3 tests/home.py
	PLUS_OS=119 python3 tests/results.py
	PLUS_OS=119 python3 tests/scroll.py
	PLUS_OS=119 python3 tests/contexts.py
	PLUS_OS=119 python3 tests/entry.py
	PLUS_OS=119 python3 tests/basic.py
	PLUS_OS=119 python3 research/tokens.py
	PLUS_OS=119 python3 tests/algebra.py
	PLUS_OS=119 python3 tests/history.py
	PLUS_OS=119 python3 tests/compat.py

# Test groups share log names and the TilEm runner. Run them serially.
verify:
	$(MAKE) test
	$(MAKE) compatibility
	$(MAKE) test-119
	$(MAKE) cabamap

build/multiply.rel: src/multiply.asm tools/quarters.py
	mkdir -p build
	python3 tools/quarters.py
	sdasz80 -plosgff $@ $<

build/arithmetic.rel: src/limbs.h src/packed.h src/multiply.h
build/language.rel: src/journal.c

.PHONY: run
run: all
	python3 tools/launch.py

.PHONY: benchmark
benchmark: all
	python3 tests/benchmark.py
	python3 tests/history_bench.py

# Emulator-only prototype. Never link this into the release by default.
.PHONY: test-mathprint
test-mathprint:
	$(MAKE) -f research/mathprint/live/Makefile test

.PHONY: device-speed
device-speed:
	mkdir -p build
	$(CC) -O2 -I../bcall-reference/.cache/tilem-2.0/emu tests/device_speed.c ../bcall-reference/.cache/tilem-2.0/emu/libtilemcore.a -lm -o build/device-speed
	PLUS_OS=116 PYTHONPATH=tests python3 -c 'import emu, subprocess; subprocess.run(["build/device-speed"], input=emu.base[:16384], check=True)'

.PHONY: test-devices
test-devices: all
	$(CC) -O2 -I../bcall-reference/.cache/tilem-2.0/emu tests/devices.c ../bcall-reference/.cache/tilem-2.0/emu/libtilemcore.a -lm -o build/device-runner
	PLUS_OS=116 python3 tests/devices.py

.PHONY: device-firmware device-captures
device-firmware:
	mkdir -p build
	python3 tests/devices.py --fetch

device-captures: test-devices
	sh tests/device-captures.sh

# One shared evaluator, two Home front ends. The internal Flash name
# stays PlusSix so the two hook implementations cannot coexist.
.PHONY: mp
mp: build/PlusSixMP.8xk

build/mp-language.bin: src/language.c src/mp_input.h src/journal.c src/desk.h src/prepare.h src/names.h src/journal.h src/glyphs.h src/export.h src/calls.h tools/bank.py
	mkdir -p build
	sdcc $(ZFLAGS) --max-allocs-per-node 1500 -DNATIVE_MP -c -o build/mp-language.rel $<
	sdcc $(ZFLAGS) --no-std-crt0 --code-loc 0x4003 -o build/mp-language.ihx build/mp-language.rel
	python3 tools/bank.py mp-language

build/mp-contexts.bin: src/contexts.asm src/graph_ui.inc src/basic.inc src/gate.inc build/core.bin
	pasmo --bin --equ NATIVE_MP=1 $< $@ build/mp-contexts.sym

build/PlusSixMP.bin: src/plussix.asm src/graph.inc src/mp_home.inc src/menu.inc src/gate.inc tools/append.py build/mp-contexts.bin build/surds.bin build/mp-language.bin build/calculus.bin build/poly.bin build/advanced.bin build/core.bin
	pasmo --bin --equ NATIVE_MP=1 $< $@ build/PlusSixMP.sym
	python3 tools/append.py $@ build/mp-language.bin

build/PlusSixMP.8xk: build/PlusSixMP.bin
	$(SIGN) -b -g -o $@ $<
	$(SIGN) -c $@

.PHONY: test-mp
test-mp: all mp build/mp-runner
	python3 tests/mp.py

build/mp-runner: tests/mp_runner.c
build/realtime: tests/realtime.c
build/mp-runner build/realtime: tests/tilem_shims.h
	mkdir -p build
	$(CC) -O2 -I../bcall-reference/.cache/tilem-2.0/emu $(filter %.c,$^) ../bcall-reference/.cache/tilem-2.0/emu/libtilemcore.a -lm -o $@

.PHONY: run-mp
run-mp: mp build/mp-runner
	python3 tools/launch_mp.py

.PHONY: test-graph graph-demo
test-graph: all mp build/mp-runner
	python3 tests/graph.py

graph-demo: test-graph
	python3 tests/graph_demo.py

.PHONY: test-trace trace-demo
test-trace: all mp build/mp-runner
	python3 tests/trace.py

trace-demo: test-trace
	python3 tests/graph_demo.py --trace

.PHONY: test-calc
test-calc: all mp build/mp-runner
	python3 tests/calc.py

.PHONY: calc-demo
calc-demo: test-calc
	python3 tests/graph_demo.py --calc

.PHONY: home-demo
home-demo: all
	python3 tests/home_demo.py

.PHONY: realtime-demo
realtime-demo: all build/realtime
	python3 tests/realtime.py

.PHONY: test-advanced advanced-demo
test-advanced: all mp build/mp-runner
	python3 tests/check_kernels.py
	python3 tests/check_advanced.py
	PLUS_REPLAY=1 python3 tests/advanced.py

advanced-demo: all build/realtime build/mp-runner
	python3 tests/realtime.py --advanced

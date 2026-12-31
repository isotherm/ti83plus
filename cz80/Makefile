CXXFLAGS ?= -O2
.PHONY: all clean
.DELETE_ON_ERROR:
all: build/cz80

build/cz80: src/Assembler.cpp src/main.cpp src/Assembler.h src/native.hpp Makefile
	mkdir -p build
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) -std=c++17 src/Assembler.cpp src/main.cpp $(LDFLAGS) $(LDLIBS) -o $@

clean:
	rm -rf build

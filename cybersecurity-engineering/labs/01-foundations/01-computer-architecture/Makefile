CXX ?= clang++
CXXFLAGS ?= -std=c++20 -Wall -Wextra -Wpedantic -O0 -g
SRC := src/inspect_layout.cpp
BIN := build/inspect_layout

.PHONY: all test clean

all: $(BIN)

$(BIN): $(SRC)
	mkdir -p build
	$(CXX) $(CXXFLAGS) -o $(BIN) $(SRC)

test: $(BIN)
	python3 tests/check_output.py $(BIN)

clean:
	rm -rf build

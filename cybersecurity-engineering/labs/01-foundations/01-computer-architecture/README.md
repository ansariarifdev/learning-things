# Lab: local data layout

## Scope and authorization

Target: this repository's `inspect_layout` program, built and run by you on a machine you control. The program does not open a network socket and does not write user files. See [authorization boundaries](../../../docs/shared/authorization.md).

## Topology and prerequisites

- One host.
- A C++20 compiler. Apple clang 21.0.0 was used on Darwin arm64.
- Python 3.9 or newer for the checker.
- CMake 3.20 or newer is optional. It was not installed on the authoring host.

Required knowledge: [CSE-01-U01-L01](../../../docs/01-foundations/01-computer-architecture/01-representation.md).

## Setup and isolation

```bash
cd labs/01-foundations/01-computer-architecture
make test
```

No VM is required. Do not point the checker at an unrelated binary.

## Objectives and success criteria

- The program prints endianness, integer widths, page size, and `Sample` layout.
- `python3 tests/check_output.py build/inspect_layout` prints `ok` and exits 0.
- You can explain each padding byte in `Sample`.

## Procedure and observations

1. Build with `make`.
2. Run `./build/inspect_layout` and save the output in your notes.
3. Run `make test`.
4. Run `file build/inspect_layout` and record the architecture line.
5. Recompile with `make clean && make CXXFLAGS='-std=c++20 -Wall -Wextra -Wpedantic -O2'`.
6. Run `make test` again. The numeric fields must still pass.

The authoring host produced `endian=little`, `pointer_bytes=8`, and `page_size=16384`. Your page size may be 4096. The checker accepts any power-of-two page size of at least 4096.

## Evidence and interpretation

Keep the program output and the `file` line. `sample_value_offset=4` means three padding bytes follow `tag` on this ABI. A different ABI can still be correct if the checker passes.

## Remediation and retest

If you change `Sample`, update the checker only when the new layout is the layout you intend to teach. Do not loosen the checker to hide a compiler warning.

## Cleanup and reset

`make clean` removes `build/`. Nothing else was changed.

## Validation record

Execution on the authoring host is recorded in [validation/01-foundations/01-computer-architecture.md](../../../validation/01-foundations/01-computer-architecture.md).

## Solutions

Exercise sketches live in [solutions/exercises.md](solutions/exercises.md). Read them after you write your own prediction.

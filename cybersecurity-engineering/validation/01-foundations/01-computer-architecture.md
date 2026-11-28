# Validation: CSE-01-U01

Date: 2026-11-28

Host: Darwin 27.2.0 arm64. `c++ --version` reported Apple clang 21.0.0 (clang-2100.4.1.1), target arm64-apple-darwin27.2.0. The Makefile used `c++` because `CXX` was already set in the environment. Python 3.9.6. CMake was not installed, so `CMakeLists.txt` was not configured.

## Commands that ran

```text
make test
file build/inspect_layout
otool -hv build/inspect_layout
make clean
make CXXFLAGS='-std=c++20 -Wall -Wextra -Wpedantic -O2' test
```

Working directory: `labs/01-foundations/01-computer-architecture`.

## Observed results

Both the `-O0 -g` build and the `-O2` build printed:

```text
endian=little
int_bytes=4
long_bytes=8
pointer_bytes=8
page_size=16384
sample_tag_offset=0
sample_value_offset=4
sample_size=8
u32_0x01020304_mem=04,03,02,01
```

`tests/check_output.py` printed `ok` and exited 0 for both builds. The compiler emitted no warnings.

`file` reported `Mach-O 64-bit executable arm64`.

`otool -hv` reported `MH_MAGIC_64`, `ARM64`, filetype `EXECUTE`, flags including `PIE`.

## Not run

- CMake configuration.
- An LLDB transcript.
- An x86-64 cross build.
- `sysctl hw.memsize` (blocked in the sandbox with `Operation not permitted`). Page size came from `sysconf` inside the program and matches an earlier `getconf PAGE_SIZE` of 16384.

## Status

| ID | Status | Reason |
| --- | --- | --- |
| CSE-01-U01-L01 | tested | Lesson claims match the executed report. |
| CSE-01-U01-L02 | technically_reviewed | Mechanisms checked against the ABI manuals cited. No debugger session was recorded, so this is not tested. |
| CSE-01-U01-L03 | technically_reviewed | `file` and `otool -hv` were run. A full disassembly lesson was not executed. |
| CSE-01-U01-LAB | tested | `make test` passed at `-O0` and `-O2`. |

Do not treat this unit as complete in the package sense. Later foundations units are still planned.

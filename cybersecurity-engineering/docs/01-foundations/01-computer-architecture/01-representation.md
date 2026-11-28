---
title: Data representation, endianness, and alignment
id: CSE-01-U01-L01
difficulty: 1
prerequisites: []
status: tested
last_verified: 2026-11-28
estimated_hours: 3
package: CSE-01
unit: CSE-01-U01
---

# Data representation, endianness, and alignment

## Learning objectives

- Explain how unsigned integers, signed integers, and pointers are stored as bytes.
- Predict padding inside a C struct from alignment rules.
- Read the lab program's output and tie each line to the ABI on this host.

## Prerequisites

None. Later architecture lessons assume this one. Security work that misreads a length or a pointer usually starts here.

## Concepts and internal mechanisms

A byte is the addressable unit. On this host a byte is 8 bits, an `int` is 4 bytes, a `long` is 8 bytes, and a pointer is 8 bytes. Those widths are properties of the ABI, not of "C" in the abstract. The same source compiled for a 32-bit ABI would report different pointer and `long` widths.

An unsigned integer's value is a weighted sum of its bytes. Endianness chooses the order. Little-endian stores the least significant byte at the lowest address. The 32-bit value `0x01020304` occupies, from the lowest address, the bytes `04 03 02 01`. Big-endian stores `01 02 03 04`. Network protocols commonly use big-endian for multi-byte fields, which is why a host conversion is required at the protocol boundary even when the host is little-endian.

Two's complement represents a signed integer. The high bit is the sign bit, and negation is the two's complement of the bit pattern. A cast between signed and unsigned does not change the bits; it changes the interpretation. That difference is a frequent source of length checks that pass for a negative value and then treat the same bits as a huge unsigned size. The integer unit in the vulnerability-research package returns to this failure mode.

Alignment restricts the addresses an object may occupy. A type's preferred alignment is often its size, up to the ABI's maximum. If `int` requires 4-byte alignment, a compiler cannot place an `int` at an arbitrary offset after a `char`. It inserts padding bytes so the `int` address is a multiple of 4. Padding is not part of the programmer's data, but it is part of `sizeof`. Copying a struct with `memcpy` of `sizeof` copies the padding. Comparing structs with `memcmp` can fail because padding bytes are not required to be equal.

```text
struct Sample { char tag; int value; };

offset 0: tag
offset 1: padding
offset 2: padding
offset 3: padding
offset 4: value (4 bytes)
sizeof is 8 on the AAPCS64 / Apple ARM64 ABI used here
```

The lab prints `offsetof` results so this diagram can be checked rather than trusted.

## Architecture

```mermaid
flowchart LR
  src[C or C++ source] --> compiler[clang ABI lowering]
  compiler --> obj[Bytes in memory]
  obj --> load[Load or store]
  load --> reg[Register value]
```

The compiler, not the CPU description in a textbook, decides padding. Inspect the binary you built.

## Security boundaries and failure modes

- A length read from the wire in network byte order and used without conversion is the wrong integer.
- A check written on a signed length can accept a negative value that later becomes a large allocation size.
- `sizeof` includes padding. Using a hand-counted field sum instead of `sizeof` truncates a copy. Using `sizeof` when the protocol only defines the fields sends padding to another machine.
- Uninitialized padding can leak previous stack or heap contents into a hash, a log, or a network message.

## Assessment methodology and decision points

Follow [assessment methodology](../../shared/assessment-methodology.md). For representation bugs the useful question is: which interpretation of these bytes does the code apply, and which interpretation did the producer intend?

Prefer a unit test that pins endianness explicitly with shifts or `memcpy` into an unsigned char array. Do not infer endianness from a debugger screenshot of one run without recording the type.

## Tools and command reference

### `getconf PAGE_SIZE`

| Item | Detail |
| --- | --- |
| Purpose | Print the operating system's page size. |
| Platform | macOS and other POSIX systems with `getconf`. |
| Privileges | None. Read-only. |
| Syntax | `getconf PAGE_SIZE` |
| Observed on 2026-11-28 | `16384` on Darwin arm64. |
| Interpretation | Apple silicon uses 16 KiB pages. Many Linux x86-64 systems use 4096. Code that assumes 4096 is wrong on this host. |
| Side effects | None. |
| Troubleshooting | If `getconf` is missing, the lab program calls `sysconf(_SC_PAGESIZE)` instead. |

### Lab program

The program is read-only with respect to user files. It writes a text report to standard output. Build and run instructions are in the [lab](../../../labs/01-foundations/01-computer-architecture/README.md).

Observed run on Apple clang 21.0.0, arm64, 2026-11-28:

```text
endian=little
int_bytes=4
long_bytes=8
pointer_bytes=8
page_size=16384
sample_tag_offset=0
sample_value_offset=4
sample_size=8
u32_0x01020304_le=04,03,02,01
```

This block is an observation, not a specification for every computer.

## Practical lab

Complete [labs/01-foundations/01-computer-architecture](../../../labs/01-foundations/01-computer-architecture/README.md). The checks in `tests/check_output.py` were executed on this host. See the [validation record](../../../validation/01-foundations/01-computer-architecture.md).

## Source code and tests

- `labs/01-foundations/01-computer-architecture/src/inspect_layout.cpp`
- `labs/01-foundations/01-computer-architecture/tests/check_output.py`

## Root cause and controlled proof of concept

There is no vulnerability to exploit in the inspector. The failure mode to reproduce is a mistaken layout assumption. Exercise 2 asks for a struct whose `sizeof` is larger than the sum of its field sizes, which is the evidence that padding exists.

## Detection, remediation, and regression tests

- Detect unexpected layout with `static_assert` on `offsetof` and `sizeof` when a protocol requires a fixed layout. Do not `static_assert` a host-dependent layout and then send that struct to the network.
- For on-wire formats, serialize fields explicitly. Do not cast a struct pointer to a byte pointer and transmit it.
- Keep the lab test in the tree so a future ABI change fails the test instead of failing a student silently.

## Common mistakes and advanced notes

- Assuming Windows, Linux, and macOS share an endianness. All three are little-endian on current desktop hardware, and that coincidence is not a standard.
- Assuming `long` is 4 bytes because it is 4 bytes on LLP64 (Windows). This macOS ABI is LP64, so `long` is 8 bytes.
- Treating padding as stable secret-free bytes.

## Exercises

1. Change `Sample` so `value` comes before `tag`. Predict `sizeof` before you compile. Record the prediction and the output.
2. Add a `char`, a `double`, and a `char` in that order. Explain every padding gap.
3. Write four bytes to a file in big-endian order for the value 300 without using the host's native store. A solution sketch is in the lab `solutions/` directory.

## References

- C++ standard, object representation and alignment. Working draft index: https://isocpp.org/std/the-standard
- Apple, Writing ARM64 code for Apple platforms: https://developer.apple.com/documentation/xcode/writing-arm64-code-for-apple-platforms
- Glossary entries: [endianness](../../glossary.md), [alignment](../../glossary.md)

## Navigation

- Next: [Instruction execution and observable machine state](02-execution.md)
- Package: [Computer science foundations](../index.md)

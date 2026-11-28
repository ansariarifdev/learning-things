---
title: Instruction execution and observable machine state
id: CSE-01-U01-L02
difficulty: 1
prerequisites:
  - CSE-01-U01-L01
status: technically_reviewed
last_verified: 2026-11-28
estimated_hours: 3
package: CSE-01
unit: CSE-01-U01
---

# Instruction execution and observable machine state

## Learning objectives

- Describe a CPU as a device that updates registers and memory according to instructions.
- Separate architectural state from microarchitectural state.
- Explain why a single observed crash is not yet a root cause.

## Prerequisites

[Data representation, endianness, and alignment](01-representation.md).

## Concepts and internal mechanisms

A program counter names the next instruction. The processor fetches those bytes, decodes them into an operation, reads operands from registers or memory, and writes a result. Branches change the program counter to something other than the next sequential instruction. Calls save a return address so a later return can restore it.

Architectural state is the state the ISA promises software can observe: general-purpose registers, the program counter, condition flags, and memory as the memory model defines it. Compilers target that contract. Microarchitectural state includes caches, predictors, and reorder buffers. It affects timing. It is not a second, documented register file a C program can read portably. Side channels exist because timing and shared caches are observable, but a foundations lesson does not turn that into an attack procedure. The point here is to avoid confusing a cache with a variable.

A process does not execute by itself. The operating system loads the program, creates an address space, and transfers control to the entry point. While the process runs in user mode, a system call or an exception is the controlled path into the kernel. The next unit covers that boundary. This lesson only needs the consequence: a user-mode store changes the process's memory, and a privileged operation is refused or mediated.

Pipelines overlap fetch, decode, and execute. That overlap is why a textbook diagram of "one instruction at a time" is a programming model, not a cycle-accurate picture. Exceptions and precise faults are defined so that software can still reason about a faulting instruction. When a sanitizer or a debugger stops on a line, it is reporting a point in that programming model.

## Architecture

```mermaid
flowchart TD
  mem[Memory: instructions and data] --> fetch[Fetch at program counter]
  fetch --> decode[Decode]
  decode --> exec[Execute]
  exec --> reg[Registers]
  exec --> mem
  exec --> pc[Next program counter]
```

## Security boundaries and failure modes

- Control data and ordinary data share memory. A write that was intended to change a length can change a return address if it crosses the object the compiler laid out. Whether that is exploitable depends on mitigations and on the exact write. Do not skip from "adjacent" to "attacker runs code."
- Undefined behavior lets a compiler delete checks it can prove are only reached by undefined executions. The C and C++ unit treats this as a programming defect, not as a puzzle to bypass.
- Observing that a binary "still works" with a broken check is not evidence the check was unnecessary. It is evidence that the inputs you tried did not reach the fault.

## Assessment methodology and decision points

When a program misbehaves, record three observations before naming a bug:

1. The input.
2. The instruction or source line where execution diverged from the intended state.
3. The register or memory value that is wrong.

If you cannot name all three, you have a symptom. Debuggers exist to collect them. Guessing a vulnerability class from a crash message alone produces false positives.

## Tools and command reference

### `clang++ -std=c++20 -g`

| Item | Detail |
| --- | --- |
| Purpose | Compile a local C++ translation unit with debug information. |
| Platform | This host: Apple clang 21.0.0. The flag is accepted by current clang and GCC. |
| Privileges | None, when writing into a directory you own. |
| Syntax | `clang++ -std=c++20 -Wall -Wextra -Wpedantic -g -O0 -o inspect_layout src/inspect_layout.cpp` |
| Flags | `-std=c++20` selects the language dialect. `-Wall -Wextra -Wpedantic` enable warning sets. `-g` emits debug info. `-O0` limits optimization so a debugger maps instructions back to source more directly. `-O0` is for inspection, not for production performance. |
| Side effects | Creates or replaces the output file. |
| Troubleshooting | A missing header is a compile error, not a runtime vulnerability. Read the first error. |

### `lldb`

LLDB is the debugger that ships with Xcode command line tools. A later macOS unit uses it on this same binary. This lesson does not pretend a debug session was recorded: none was required to validate the layout program. When you break on `main`, expect the program counter to point at the process entry path the loader chose, then at your function once you continue to a breakpoint on it. If `lldb` is absent, install the Xcode command line tools rather than switching tools mid-note.

`lldb` can change process state if you write registers or memory. A read of registers is inspection. A write is a modification. Say which one you did.

## Practical lab

Use the same lab as the previous lesson. After the report looks right, recompile with `-O2` and confirm the report's numeric fields stay the same. Optimization may change instruction order. It must not change the printed sizes if the program is free of undefined behavior.

## Source code and tests

The inspector is the concrete machine state this unit can check without a debugger transcript. Tests cover the report, not a disassembly snapshot, because disassembly text moves when the compiler moves.

## Root cause and controlled proof of concept

Not applicable as an exploit. The reasoning pattern is the deliverable: symptom, offending state, cause.

## Detection, remediation, and regression tests

- Enable warnings and keep the build log.
- Prefer sanitizers once the programming package introduces them, instead of diagnosing memory corruption from a wild branch.
- Re-run `tests/check_output.py` after changing optimization flags.

## Common mistakes and advanced notes

- Treating a decompiler's variable names as ground truth. They are guesses.
- Assuming one instruction equals one source line. Inlining and `-O2` break that assumption on purpose.
- Reading timing differences as architectural state.

## Exercises

1. List the architectural state you would need in a bug report for a wrong `sample_value_offset`.
2. Explain, without a tool dump, why `-O2` can delete a local variable that is computed but never used.
3. Identify one fact in the lab report that is architectural (width, endianness) and one fact that is an operating-system parameter (page size).

## References

- Intel 64 and IA-32 Architectures Software Developer's Manual, volume 1, for the programming model: https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html
- Arm Architecture Reference Manual for A-profile (registration may be required): https://developer.arm.com/documentation/ddi0487/latest/
- Apple, Writing ARM64 code for Apple platforms: https://developer.apple.com/documentation/xcode/writing-arm64-code-for-apple-platforms

## Navigation

- Previous: [Data representation, endianness, and alignment](01-representation.md)
- Next: [x86-64 and AArch64 as inspection targets](03-isa-comparison.md)

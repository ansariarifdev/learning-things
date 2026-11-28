---
title: x86-64 and AArch64 as inspection targets
id: CSE-01-U01-L03
difficulty: 2
prerequisites:
  - CSE-01-U01-L02
status: technically_reviewed
last_verified: 2026-11-28
estimated_hours: 3
package: CSE-01
unit: CSE-01-U01
---

# x86-64 and AArch64 as inspection targets

## Learning objectives

- Name the registers a simple function uses for arguments and a return value on Apple ARM64.
- Contrast that convention with the System V AMD64 convention without pretending this host executed an x86-64 binary.
- Decide which ISA manual applies before reading a disassembly.

## Prerequisites

[Instruction execution and observable machine state](02-execution.md).

## Concepts and internal mechanisms

An instruction set architecture is the contract between software and hardware: instruction encodings, registers, and the memory model. A calling convention is a further contract between functions. The hardware does not check that you put the first integer argument in the agreed register. The callee simply reads that register. A mismatch looks like a wrong argument, not like a CPU fault.

On the Apple platforms AArch64 convention, integer and pointer arguments are passed in `x0` through `x7`, and a 64-bit integer result is returned in `x0`. `x29` is commonly the frame pointer and `x30` holds the link register, which is the return address for a `bl` (branch with link). `sp` is the stack pointer. There is no separate flags register in the same role as x86 `EFLAGS`; condition flags live in `NZCV` and conditional branches consume them.

The System V AMD64 ABI, used by Linux and by many Unix-like x86-64 systems, passes integer arguments in `rdi`, `rsi`, `rdx`, `rcx`, `r8`, and `r9`, and returns an integer in `rax`. The call instruction pushes the return address onto the stack. Windows x64 uses a different register assignment. "64-bit" does not identify a calling convention.

This authoring host is `arm64`. An x86-64 disassembly in a write-up about this machine is an illustration unless it names a cross compiler and a binary that was actually produced. The lab does not claim an x86-64 run.

Fixed-width AArch64 instructions are 4 bytes. x86-64 instructions are variable length. That difference matters when you compute the address of the next instruction by hand. It does not matter for the C layout facts in the previous lesson, which are above the ISA encoding.

## Architecture

```text
Apple ARM64 call, integer arguments
  caller: x0 = first, x1 = second, bl callee
  callee: reads x0, x1; returns value in x0; ret uses x30

System V AMD64 call, integer arguments
  caller: rdi = first, rsi = second, call callee
  callee: reads rdi, rsi; returns value in rax; ret pops the stack
```

## Security boundaries and failure modes

- A proof or a crash dump from Linux x86-64 cannot be copied onto this Mac and treated as the same offsets. Pointer width might match while calling convention, page size, and allocator do not.
- Shellcode and return-oriented programming depend on these encodings. This curriculum does not teach those techniques. The required skill is to recognize which contract a binary uses so a later patch or debugger session is aimed at the right machine.
- Apple silicon can run translated x86-64 code through Rosetta. A process running under translation is not evidence that the hardware ISA is x86-64. Check the binary's architecture before reading registers.

## Assessment methodology and decision points

Before annotating assembly:

1. Record the file's architecture (`file` or `lipo -info` for universal binaries).
2. Record the toolchain and flags.
3. Select the matching ABI document.
4. Only then name registers.

If the binary is universal, say which slice you inspected.

## Tools and command reference

### `file`

| Item | Detail |
| --- | --- |
| Purpose | Report a file's type, including Mach-O architecture. |
| Platform | macOS. |
| Privileges | Read access to the file. |
| Syntax | `file inspect_layout` |
| Interpretation | Expect `Mach-O 64-bit executable arm64` for the lab built on this host. |
| Side effects | None. |
| Troubleshooting | `cannot open` means the binary was not built or the path is wrong. |

### `otool -hv`

| Item | Detail |
| --- | --- |
| Purpose | Print the Mach-O header, including `cputype`. |
| Platform | macOS. |
| Privileges | Read access. |
| Syntax | `otool -hv inspect_layout` |
| Flags | `-h` is the Mach header. `-v` prints symbolic names. |
| Side effects | None. |
| Troubleshooting | `otool` is provided by the Xcode command line tools. It does not disassemble a Linux ELF file usefully. |

A full disassembly session is part of the macOS and reverse-engineering packages. This lesson stops at identifying the machine.

## Practical lab

Build the layout inspector, run `file` on it, and write one sentence naming the ISA and the ABI document you would open next. Do not disassemble an untrusted binary you downloaded.

## Source code and tests

The automated test checks numeric layout, not the `file` text, because `file` wording can change. Your lab notes should still include the `file` line you observed.

## Common mistakes and advanced notes

- Using Intel syntax notes to read Apple `objdump` output, which defaults to a different syntax on some builds. Read the tool's header line.
- Forgetting the red zone and shadow space differences when you compare stack traces across ABIs. You do not need those details until you inspect a stack frame in the reverse-engineering package.
- Treating Rosetta's process as native arm64.

## Exercises

1. From memory, state where a function compiled for this Mac receives its first pointer argument.
2. Explain why a Windows x64 crash dump is a third convention, not a minor variant of System V.
3. Name one fact about the lab binary you can check with `file` and one fact you still need a debugger to see.

## References

- Apple, Writing ARM64 code for Apple platforms: https://developer.apple.com/documentation/xcode/writing-arm64-code-for-apple-platforms
- System V AMD64 ABI: https://gitlab.com/x86-psABIs/x86-64-ABI
- Microsoft x64 calling convention: https://learn.microsoft.com/en-us/cpp/build/x64-calling-convention

## Navigation

- Previous: [Instruction execution and observable machine state](02-execution.md)
- Package: [Computer science foundations](../index.md)

---
title: Glossary
id: CSE-GLOSSARY
status: technically_reviewed
last_verified: 2026-11-28
---

# Glossary

Terms are defined as this curriculum uses them. Later packages should add entries here instead of redefining them in every lesson.

## Address space
The set of virtual addresses a process can name. A virtual address is translated before it selects a physical frame.

## Alignment
A requirement that an object's address be a multiple of some integer, often its size or the ABI's preferred alignment. Compilers insert padding to satisfy alignment.

## Authorization
A decision that a subject may perform an action on an object. Authentication establishes who is asking. Transport security does not make that decision.

## Endianness
The order of bytes used to store a multi-byte integer. Little-endian stores the least significant byte at the lowest address.

## Trust boundary
A place where data or control passes between principals with different privileges or different reasons to be trusted.

## Undefined behavior
Program behavior the language standard does not define. A compiler may assume it does not happen. Observing a particular result once does not make that result reliable.

## Invariant
A property the program must maintain. A security defect is often a broken invariant: a length is honored, a tenant identifier matches the caller, a digest comparison covers every byte.

## Proof, in this curriculum
Evidence that an invariant fails on an owned target, plus the patched behavior. A proof is not a reusable exploit.

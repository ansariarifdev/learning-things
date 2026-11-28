---
title: Authorization boundaries
id: CSE-SHARED-AUTH
difficulty: 1
prerequisites: []
status: technically_reviewed
last_verified: 2026-11-28
---

# Authorization boundaries

Every exercise in this curriculum is limited to systems the student owns, systems an owner has authorized in writing, or intentionally vulnerable software isolated for training. Synthetic data replaces real personal data, credentials, and customer records.

## Allowed targets

- The local host, when the exercise is read-only or the change is reversible and documented.
- Loopback listeners started for the lab.
- Virtual machines and containers on an isolated host-only network.
- Fixture files checked into this repository.
- A third-party program only when its published policy names the asset and the test.

## Out of scope

- Systems you do not own and have not been authorized to test.
- Deployable malware, credential theft, covert persistence, and concealment.
- Procedures whose purpose is to compromise an unrelated system.
- Disabling platform protections such as SIP on a machine you use for daily work, solely to make a lab easier.

A proof in this curriculum shows that an invariant failed in an owned toy, then shows a patch and a regression test. It does not continue into control-flow hijacking, shellcode, or a reusable exploit.

## Before each lab

1. Write the target allowlist.
2. State whether the commands only read state or also change it.
3. Record how to restore the starting state.
4. Stop if a command would leave the allowlist.

## References

- NIST SP 800-115, Technical Guide to Information Security Testing and Assessment: https://csrc.nist.gov/publications/detail/sp/800-115/final
- PTES, http://www.pentest-standard.org/index.php/Main_Page

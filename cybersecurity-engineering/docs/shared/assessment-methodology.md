---
title: Assessment methodology
id: CSE-SHARED-METHOD
difficulty: 2
prerequisites: []
status: technically_reviewed
last_verified: 2026-11-28
---

# Assessment methodology

Use this sequence for every vulnerability class. Later lessons link here instead of repeating it.

1. Describe the target architecture, including components and data flows.
2. Mark trust boundaries. A boundary exists where data or control crosses between principals that do not fully trust each other.
3. Confirm authorization and scope. See [authorization boundaries](authorization.md).
4. Map the attack surface that sits on those boundaries.
5. Write hypotheses that an observation could falsify.
6. Choose the least invasive method that can test the hypothesis.
7. Collect observations and separate them from expectations.
8. Discard false positives. A missing hardening header is not, by itself, evidence of impact.
9. Reproduce the weakness only inside the authorized environment.
10. Name the root cause. A crash, a wrong status code, or a surprising log line is a symptom.
11. Build the smallest proof that demonstrates the broken invariant. Stop there.
12. State realistic impact. Do not upgrade a local crash into code execution without evidence.
13. Record evidence a reviewer can check.
14. Recommend a remediation that fits the architecture.
15. Retest after the change, including a case that should still succeed.

## Choosing a method

| Situation | Prefer | Avoid |
| --- | --- | --- |
| You can read the source | Trace the check in source, then confirm with a test | Scanning that only renames the same defect |
| You can change the build | Sanitizers, assertions, and unit tests | A proof that needs a disabled mitigation |
| You have only a binary you compiled | Debugger plus a small input fixture | Assuming decompiler output is exact |
| The defect is a configuration | Diff the setting and show the resulting behavior | Exploiting the service to prove the setting exists |
| The target is production or shared | Stop, or use a read-only method the owner allowed | Any state-changing test |

## Decision record

For each hypothesis, keep four lines: hypothesis, method, observation, conclusion. A negative result stays in the record.

## Reporting

Use [the report template](../../templates/report.md). Severity needs a rationale tied to the demonstrated impact, not only a calculator default.

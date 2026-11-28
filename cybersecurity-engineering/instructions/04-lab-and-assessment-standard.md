# Laboratory and assessment standard
Use host-only networks, snapshots, synthetic accounts, no public exposure, and explicit target allowlists. Document setup, dependencies, resource needs, reset and cleanup. For each assessment: scope → architecture → hypotheses → controlled tests → evidence → root cause → impact → remediation → retest. Stop at minimal proof; avoid unnecessary access to data. Include defender telemetry and rollback.

For an Apple Silicon Mac, prefer ARM64 Linux VMs and containers where supported. Use separate x86-64 environments for architecture-specific binaries and Windows Server labs; do not assume ARM Windows substitutes for every enterprise scenario.

Assess independent capability with unseen lab tasks, troubleshooting, source review and reports. Suggested rubric: methodology 25%, technical correctness 25%, reproducibility 20%, evidence and impact 15%, remediation 15%.

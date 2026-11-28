# Progress tracker

Updated: 2026-11-28

Source of truth for item statuses: `tools/curriculum_data.py` rendered into `CURRICULUM-MANIFEST.yaml`.

## Summary

- Total packages: 16
- Total units: 179
- Total lessons: 335
- Total labs: 179
- Currently generated units: 1 (`CSE-01-U01`)

## Package status

| Package | Title | Units | Status | Notes |
| --- | --- | --- | --- | --- |
| CSE-01 | Computer science foundations | 8 | in_progress | `CSE-01-U01` done (`tested`/`technically_reviewed`); `U02`–`U08` pending |
| CSE-02 | Security programming | 9 | planned | Prerequisites: `CSE-01` |
| CSE-03 | Network security | 11 | planned | Prerequisites: `CSE-01` |
| CSE-04 | Linux security | 11 | planned | Prerequisites: `CSE-01`, `CSE-02` |
| CSE-05 | Windows and Active Directory security | 11 | planned | Prerequisites: `CSE-01`, `CSE-02` |
| CSE-06 | macOS security | 11 | planned | Prerequisites: `CSE-01`, `CSE-02` |
| CSE-07 | Web application security | 13 | planned | Prerequisites: `CSE-01` |
| CSE-08 | API and complex backend security | 12 | planned | Prerequisites: `CSE-01`, `CSE-07` |
| CSE-09 | Reverse engineering | 10 | planned | Prerequisites: `CSE-01`, `CSE-02` |
| CSE-10 | Vulnerability research | 14 | planned | Prerequisites: `CSE-02`, `CSE-04`, `CSE-09` |
| CSE-11 | AI, LLM, and agent security | 15 | planned | Prerequisites: `CSE-02`, `CSE-08` |
| CSE-12 | Cloud and infrastructure security | 12 | planned | Prerequisites: `CSE-03`, `CSE-04` |
| CSE-13 | Authorized adversary simulation and detection | 11 | planned | Prerequisites: `CSE-03`, `CSE-04`, `CSE-05`, `CSE-07` |
| CSE-14 | Bug bounty and disclosure | 11 | planned | Prerequisites: `CSE-07` |
| CSE-15 | Security tools and automation | 11 | planned | Prerequisites: `CSE-02` |
| CSE-16 | Integrated practical assessments | 9 | planned | Prerequisites: `CSE-03`, `CSE-04`, `CSE-07`, `CSE-14` |

## Next executable task

Complete `CSE-01` (`CSE-01-U02` through `CSE-01-U08`), validate all labs on the local macOS arm64 host, and update manifest/indexes.

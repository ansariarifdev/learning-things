# Implementation plan

Updated: 2026-11-28

The curriculum map is `CURRICULUM-MANIFEST.yaml` (16 packages, 179 units, 335 lessons), generated from `tools/curriculum_data.py`.

## Phase status

| Phase | Work | State |
| --- | --- | --- |
| 1 | Repository audit and manifest | Done for the initial map |
| 2 | Directory architecture and navigation | Done: `docs/`, `labs/`, `validation/`, generated indexes |
| 3 | Foundation packages | In progress. CSE-01-U01 written and partly tested |
| 4 | Security specialization packages | Not started. IDs and titles exist |
| 5 | Advanced research packages | Not started |
| 6 | Laboratories and projects | One lab tested. The rest are specified only |
| 7 | Assessments and capstones | Capstone briefs are named. They are not written |
| 8 | Technical validation | Link check passed. Only CSE-01-U01 has an execution record |
| 9 | Final documentation audit | Not started |

## Generation order

Follow package prerequisites in the manifest. Inside a package, follow unit order.

Next unit: **CSE-01-U02**, virtual memory and OS internals. Prerequisites: CSE-01-U01 lessons exist. The lab should call `mmap` or an equivalent, print page size, and record stack versus heap addresses across two runs. Test only invariants that survive ASLR. Do not mark it tested until `make test` or the equivalent has been run.

Then CSE-01-U03 through CSE-01-U08, then CSE-02. Platform packages that need Windows, a Linux VM, Ghidra, Burp, or a cloud account stay `blocked` on this Mac until that dependency exists. Write the mechanism lesson anyway, and record the missing environment in `validation/`.

## Rules that bind later sessions

- Edit lesson structure in `tools/curriculum_data.py`, then run `tools/render_curriculum.py`.
- Hand-write lesson bodies. Do not generate placeholder pages and mark them complete.
- Update `PROGRESS.md`, `VALIDATION-REPORT.md`, and `SESSION-HANDOFF.md` before stopping.
- Run `python3 tools/check_links.py` after adding links.
- Keep D-002. Vulnerability labs ship a failing test, a fix, and a passing test.

## Effort

The manifest's `effort_hours` fields are planning estimates, not measurements of time already spent.

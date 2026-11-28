# Architectural decisions

## D-001 — Output locations

- Date: 2026-11-28
- Previous approach: specifications only, no `docs/` tree.
- New approach: lessons under `cybersecurity-engineering/docs/`, labs under `labs/`, execution records under `validation/`, tracking files at the package root.
- Reason: matches `instructions/01-architecture.md`.
- Benefits: stable paths for links.
- Affected files: `docs/`, `labs/`, `validation/`.
- Disadvantages: none expected.
- Migration: none.
- Validation: `tools/check_links.py` passed after generation.

## D-002 — Offensive scope

- Date: 2026-11-28
- Previous approach: package text asks for controlled proofs, red-team simulation, and exploit research.
- New approach: teach mechanisms, root cause, detection, patching, and regression tests on owned toys. Do not add weaponized exploits, shellcode, credential theft, covert persistence, or procedures for unowned systems. A proof shows a broken invariant and the fix.
- Reason: preserves the learning objective inside the authorization boundary already stated in the master instructions and in `AGENTS.md`.
- Benefits: labs can be compiled and tested safely.
- Affected files: lesson titles in `tools/curriculum_data.py`, especially packages 10 and 13.
- Disadvantages: students who wanted ready-made exploit chains will not find them here.
- Migration: future units must follow this decision rather than reintroducing those procedures.
- Validation: reviewed against the unit titles. No exploit code was added.

## D-003 — Continue without per-unit approval

- Date: 2026-11-28
- Previous approach: `START-PROMPT.md` and the old workflow step said to wait for approval before expanding a package.
- New approach: the request to finish the project, plus master instructions section 16, authorizes continuous generation. Quality gates remain.
- Reason: contradictory stop conditions would stall the curriculum.
- Affected files: `AGENTS.md`, `instructions/03-generation-workflow.md`.
- Disadvantages: a bad unit can propagate until the next audit. Mitigation: validation status stays honest.
- Migration: `START-PROMPT.md` is retained as historical kit text. Agents should follow `AGENTS.md` and `SESSION-HANDOFF.md`.
- Validation: documentation review only.

## D-004 — Manifest source

- Date: 2026-11-28
- Previous approach: no manifest.
- New approach: `tools/curriculum_data.py` is the editable structure. `tools/render_curriculum.py` writes `CURRICULUM-MANIFEST.yaml`, `docs/index.md`, and package indexes.
- Reason: 16 packages, 179 units, and 335 lessons cannot be kept consistent by hand.
- Benefits: stable IDs and link text stay aligned.
- Disadvantages: hand edits to generated indexes will be overwritten. Edit the data file or the hand-written lessons instead.
- Migration: rerun `python3 tools/render_curriculum.py` after status changes.
- Validation: renderer ran on 2026-11-28.

## D-005 — Lesson grain

- Date: 2026-11-28
- Previous approach: package files name units only.
- New approach: most units have two specifically named lessons. Broader units have more. Capstones are briefs without walkthrough solutions.
- Reason: one generic page per unit would hide the mechanism, and an empty file per imagined subsection would be a false completion.
- Benefits: the manifest is a real map.
- Disadvantages: some units will need splitting after they are written.
- Migration: add lessons in `curriculum_data.py` when a unit is generated, then render again.

## D-006 — Build system on this host

- Date: 2026-11-28
- Previous approach: CMake is required for substantial C++ projects.
- New approach: commit `CMakeLists.txt` and a Makefile. This host has no `cmake`, so the executed path is `make test` with Apple clang 21.
- Reason: an unrun CMake file cannot be marked tested.
- Benefits: the lab ran.
- Disadvantages: Makefile and CMake flags can drift. The next host with CMake should run `ctest` and record it.
- Validation: `make test` passed at `-O0` and `-O2`. See `validation/01-foundations/01-computer-architecture.md`.

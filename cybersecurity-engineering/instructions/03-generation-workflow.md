# Generation and validation workflow
1. Read global rules and package spec; inspect existing files.
2. Generate a unit/lesson manifest with dependencies and measurable outcomes.
3. Review for gaps and duplicate topics. Continue to the next eligible unit without a per-unit approval stop when end-to-end generation was requested. Record the decision in DECISIONS.md.
4. Generate one unit using templates, including labs and separate solutions.
5. Compile and test code in an isolated environment when available; check links, commands and references.
6. Record actual test results, versions and unverified items. Never invent successful execution.
7. Update navigation, manifest and changelog. Commit one reviewed unit at a time.

Statuses: planned, drafted, reviewed, tested, blocked. Reviewed does not imply executed. A blocked lab must name the missing environment or dependency. No automatic progression past failed quality gates.

# Research backlog

Items requiring offline/external verification, missing platform environments, or live tool installation before they can move from `technically_reviewed`/`blocked` to `tested`.

## Environment and toolchain gaps (Darwin arm64 authoring host)

1. **CMake / CTest (`CSE-02-U07`, all C++ `CMakeLists.txt` labs)**: `cmake` is not installed on the authoring host. Makefiles and direct `clang++` builds are tested; `ctest` remains unverified until CMake is installed.
2. **Linux kernel internals & systemd (`CSE-04-U06`, `CSE-04-U07`, `CSE-04-U11`)**: Requires an isolated Linux VM/container (`systemd`, `unshare`, `seccomp`, `auditd`, `readelf`).
3. **Windows & Active Directory (`CSE-05-*`, `CSE-02-U04-L02`, `CSE-15-U04`, `CSE-16-U03`)**: Requires Windows Server / Windows 11 guest VM with PowerShell, Sysinternals, ETW/Sysmon, and synthetic AD domain.
4. **Cross-architecture x86-64 ELF & WinDbg (`CSE-09-U01-L02`, `CSE-09-U06-L02`)**: Authoring host is `arm64-apple-darwin`.
5. **Ghidra & Burp Suite (`CSE-09-U07`, `CSE-15-U02`, `CSE-15-U03`)**: Not installed on host.
6. **libFuzzer (`CSE-02-U09`, `CSE-03-U10`, `CSE-10-U10`, `CSE-15-U07`)**: Apple CommandLineTools clang does not ship `libclang_rt.fuzzer`. Pure-Python or C++20 deterministic fuzz runners can be executed, while libFuzzer coverage-guided fuzzing requires LLVM clang.
7. **Docker daemon & Kubernetes (`CSE-12-U05`, `CSE-12-U06`)**: Docker daemon is stopped; `kind`/`minikube` absent.
8. **External URL verification (`docs/references.md`)**: Sandbox has no network access; external RFC/OWASP/NIST/vendor URLs are cited from known primary documentation domains and marked unverified for live HTTP reachability.

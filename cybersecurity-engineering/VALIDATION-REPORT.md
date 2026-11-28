# Validation report

Updated: 2026-11-28

## Authoring host environment

| Component | Observed value |
| --- | --- |
| OS | Darwin 27.2.0 (macOS 27.2.1), arm64 |
| Compiler | Apple clang 21.0.0 (`arm64-apple-darwin27.2.0`) |
| Debugger | `lldb-2103.0.34.407` |
| Python | `3.9.6` |
| SQLite | `3.54.0` |
| TLS CLI | `LibreSSL 3.3.6` |
| Node.js | `v22.16.0` |
| Go / Rust | Installed (`go`, `rustc`) |
| CMake | Not installed |
| Docker daemon | Not running (CLI present, daemon down) |
| External tools missing | `ghidra`, `radare2`, `nmap`, `burp`, `libFuzzer`, Linux/Windows VMs |

## Unit validation index

| Unit | Status summary | Record |
| --- | --- | --- |
| CSE-01-U01 | `L01`: tested, `L02`: technically_reviewed, `L03`: technically_reviewed, `LAB`: tested | [validation/01-foundations/01-computer-architecture.md](validation/01-foundations/01-computer-architecture.md) |

## Link validation

- `python3 tools/check_links.py`: passed (45 relative links checked prior to generation expansion).

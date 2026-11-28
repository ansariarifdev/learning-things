"""Curriculum structure for the cybersecurity engineering documentation project.

Statuses: planned, drafted, under_review, technically_reviewed, tested, blocked, complete.
A status of tested or complete is valid only after the named checks actually ran.
"""

from __future__ import annotations

STATUS = {
    # Filled after labs for this unit were executed on the authoring host.
    "CSE-01-U01-L01": "tested",
    "CSE-01-U01-L02": "technically_reviewed",
    "CSE-01-U01-L03": "technically_reviewed",
    "CSE-01-U01-LAB": "tested",
}

def L(slug, title, level, hours, summary):
    return {
        "slug": slug,
        "title": title,
        "level": level,
        "hours": hours,
        "summary": summary,
    }


def U(slug, title, level, lessons, lab):
    return {
        "slug": slug,
        "title": title,
        "level": level,
        "lessons": lessons,
        "lab": lab,
    }


PACKAGES = [
    {
        "id": "CSE-01",
        "slug": "01-foundations",
        "title": "Computer science foundations",
        "prerequisites": [],
        "objective": "Explain and inspect computation, operating systems, networks, data, HTTP, and cryptography well enough to reason about later security failures.",
        "units": [
            U("01-computer-architecture", "Computer architecture", 1, [
                L("01-representation", "Data representation, endianness, and alignment", 1, 3, "Interpret bytes, integers, alignment, and struct layout on a real ABI."),
                L("02-execution", "Instruction execution and observable machine state", 1, 3, "Relate registers, memory, and control flow to what a debugger and a process can observe."),
                L("03-isa-comparison", "x86-64 and AArch64 as inspection targets", 2, 3, "Compare the two ISAs enough to read simple compiler output without treating either as universal."),
            ], "Inspect integer endianness, pointer width, alignment, and page size on the local host."),
            U("02-virtual-memory", "Virtual memory and OS internals", 2, [
                L("01-address-spaces", "Virtual address spaces and paging", 2, 4, "Explain translation, page permissions, and why a pointer is not a physical address."),
                L("02-processes", "Processes, system calls, and isolation", 2, 4, "Trace a system call boundary and state what the kernel is trusted to enforce."),
            ], "Map one anonymous page and record stack, heap, and page-size observations."),
            U("03-tcpip", "TCP/IP and routing", 2, [
                L("01-layering", "Encapsulation, addressing, and local delivery", 2, 3, "Map an application payload onto Ethernet, IP, and transport headers."),
                L("02-forwarding", "Forwarding, ports, and connection state", 2, 4, "Explain routing, NAT boundaries, and TCP state using local read-only inspection."),
            ], "Inspect the local interface and routing table without sending traffic to third parties."),
            U("04-administration", "Linux and Windows administration", 2, [
                L("01-unix-model", "Unix users, files, and processes", 2, 3, "Use the Unix permission and process model to predict who can observe or change state."),
                L("02-windows-model", "Windows accounts, services, and sessions", 2, 3, "Describe the Windows security principals a later AD unit will assume."),
            ], "Inventory local users, listeners, and file permissions on the authoring host, read-only."),
            U("05-databases", "Databases and transactions", 2, [
                L("01-relational", "Relations, indexes, and query trust boundaries", 2, 3, "Separate query meaning from the string that happens to contain SQL."),
                L("02-transactions", "Transactions, isolation, and authorization", 3, 4, "Predict lost updates and explain why application checks are not transaction isolation."),
            ], "Demonstrate a lost update with two connections to a local SQLite database."),
            U("06-http", "HTTP and browser architecture", 2, [
                L("01-http", "HTTP messages, methods, and caching", 2, 3, "Read a request and response as separate caches, methods, and authorities."),
                L("02-browser", "Origins, browsers, and document boundaries", 2, 4, "Define an origin and list the browser policies that later web units depend on."),
            ], "Issue a loopback HTTP exchange against a local process and record headers."),
            U("07-cryptography", "Cryptography and PKI", 2, [
                L("01-primitives", "Hashes, MAC tags, and symmetric encryption", 2, 4, "Choose a primitive for integrity versus confidentiality and name misuse that breaks the choice."),
                L("02-pki", "Public keys, certificates, and validation", 3, 4, "Walk certificate validation and distinguish transport authentication from application authorization."),
            ], "Compute a SHA-256 over a fixture and reject a truncated digest comparison."),
            U("08-capstone", "Client/server trust-boundary capstone", 3, [
                L("01-brief", "Capstone brief: small client/server and its trust boundaries", 3, 8, "Design, build, and document a local client/server without a walkthrough solution."),
            ], "Student-built local client/server. Reference notes stay out of the brief."),
        ],
    },
    {
        "id": "CSE-02",
        "slug": "02-programming",
        "title": "Security programming",
        "prerequisites": ["CSE-01"],
        "objective": "Write, build, and test C, C++, and automation that makes ownership, parsing, and failure behavior explicit.",
        "units": [
            U("01-c-cpp", "C and modern C++", 2, [
                L("01-object-model", "Objects, lifetimes, and undefined behavior", 2, 4, "Identify behavior the C++ standard leaves undefined and why optimizers depend on that."),
                L("02-interfaces", "Headers, ABIs, and error reporting", 2, 4, "Choose an error policy and keep it consistent across a library boundary."),
            ], "Build a C++20 library that reports parse errors without exceptions leaking across a C ABI."),
            U("02-raii", "RAII and memory ownership", 2, [
                L("01-ownership", "Unique ownership and RAII", 2, 3, "Express resources as destructors rather than scattered cleanup."),
                L("02-views", "Non-owning views and lifetime bugs", 3, 3, "Find a use of a view that outlives its buffer and fix the ownership."),
            ], "ASan build of a deliberately local lifetime bug and its corrected form."),
            U("03-python", "Python automation", 2, [
                L("01-structure", "Modules, types, and failure handling", 2, 3, "Structure a small security utility with typed boundaries and explicit errors."),
                L("02-subprocess", "Subprocess contracts and output parsing", 2, 3, "Treat tool output as data, not as a shell string to execute."),
            ], "Parse a fixture of command output without invoking a shell."),
            U("04-shells", "Bash and PowerShell", 2, [
                L("01-bash", "Bash, quoting, and least privilege", 2, 3, "Write scripts whose word-splitting behavior is visible and tested."),
                L("02-powershell", "PowerShell objects and remoting boundaries", 2, 3, "Explain why object pipelines differ from text pipelines. Hands-on status depends on a Windows host."),
            ], "Test a Bash script against fixtures. PowerShell execution is blocked without Windows."),
            U("05-parsing", "Sockets and protocol parsing", 3, [
                L("01-framing", "Framing, lengths, and partial reads", 3, 4, "Parse a length-prefixed frame without trusting the declared length."),
                L("02-state", "Parser state machines", 3, 4, "Reject truncated, overlapping, and oversize frames."),
            ], "C++ parser with unit tests for adversarial frame fixtures."),
            U("06-concurrency", "Concurrency", 3, [
                L("01-memory-model", "Data races and the C++ memory model", 3, 4, "Define a data race and show a synchronized alternative."),
                L("02-shutdown", "Cancellation, locks, and shutdown", 3, 3, "Stop a worker thread without sharing a flag unsafely."),
            ], "TSan or a deterministic lock test, depending on toolchain support."),
            U("07-cmake", "CMake and testing", 2, [
                L("01-builds", "CMake targets and reproducible flags", 2, 3, "Build the same targets with warnings and a test driver."),
                L("02-ctest", "CTest layout and failure reporting", 2, 2, "Make a failing test identifiable without reading a binary log by hand."),
            ], "Configure one lab with CMake when CMake is installed; otherwise record the host gap."),
            U("08-sanitizers", "Sanitizers and profiling", 3, [
                L("01-sanitizers", "ASan, UBSan, and what they do not see", 3, 3, "Match a sanitizer diagnostic to a source defect and a regression test."),
                L("02-profiling", "CPU cost and allocation cost", 3, 3, "Measure before changing a parser hot path."),
            ], "Run ASan on a local bounds defect and confirm the patched test is clean."),
            U("09-capstone", "Protocol parser capstone", 4, [
                L("01-brief", "Capstone brief: tested C++ parser and fuzz harness", 4, 12, "Ship a framed parser, tests, and a fuzz target. The brief does not include a solution."),
            ], "Student capstone. Fuzz execution recorded only if a fuzzer is installed."),
        ],
    },
    {
        "id": "CSE-03",
        "slug": "03-network",
        "title": "Network security",
        "prerequisites": ["CSE-01"],
        "objective": "Assess isolated networks by understanding protocols first, then using read-only or lab-scoped observation.",
        "units": [
            U("01-ethernet-arp", "Ethernet and ARP", 2, [
                L("01-frames", "Frames, MAC addresses, and switching", 2, 3, "Explain what a switch learns and what it does not authenticate."),
                L("02-arp", "ARP trust and local segment failure modes", 3, 3, "Describe ARP spoofing impact and defensive controls without running spoofing tools."),
            ], "Capture loopback or a single owned lab segment. No gratuitous ARP injection."),
            U("02-ip-routing", "IPv4, IPv6, and routing", 2, [
                L("01-addressing", "Addressing and subnet boundaries", 2, 3, "Compute network, host, and broadcast ranges and identify off-by-one prefix mistakes."),
                L("02-forwarding", "Forwarding tables and IPv6 differences", 3, 3, "Read a routing table and state which packets never leave the host."),
            ], "Read-only route and address inspection."),
            U("03-transport", "TCP, UDP, and ICMP", 2, [
                L("01-tcp", "TCP state, retransmission, and resets", 2, 4, "Relate handshake fields to connection ownership."),
                L("02-udp-icmp", "UDP, ICMP, and error signaling", 2, 3, "Interpret ICMP errors without treating them as a scanning recipe."),
            ], "Connect to a local listener and record the TCP state transitions."),
            U("04-services", "DNS, DHCP, TLS, and SSH", 3, [
                L("01-name-config", "DNS and DHCP trust", 3, 3, "State who is trusted to answer a name and to assign an address."),
                L("02-tls-ssh", "TLS and SSH authentication", 3, 4, "Separate host authentication, user authentication, and channel confidentiality."),
            ], "Inspect a local certificate and an SSH host key. Do not probe external hosts."),
            U("05-discovery", "Discovery and service enumeration", 3, [
                L("01-scope", "Scope, rate, and inventory purpose", 3, 3, "Turn an authorization statement into an allowlist and a stop condition."),
                L("02-interpretation", "Interpreting service observations", 3, 3, "Distinguish a banner, a guess, and a confirmed version."),
            ], "Enumerate services only on loopback or an owned lab allowlist."),
            U("06-packets", "Packet analysis", 3, [
                L("01-captures", "Capture points and filter discipline", 3, 3, "Choose a capture point that sees the traffic under test and no unrelated user traffic."),
                L("02-reading", "Reading a small capture", 3, 4, "Annotate one local HTTP or DNS exchange field by field."),
            ], "Analyze a capture produced by the lab, stored in the repo as a fixture if regeneration needs privileges."),
            U("07-wireless-vpn", "Wireless and VPN security", 3, [
                L("01-wireless", "Wireless association and threat boundaries", 3, 3, "Explain WPA authentication limits. No attacks against networks you do not own."),
                L("02-vpn", "VPN tunnels and what they do not hide", 3, 3, "Draw the identity and routing trust of a tunnel."),
            ], "Diagram-only unless an owned access point or tunnel is available."),
            U("08-firewalls", "Segmentation and firewalls", 3, [
                L("01-policy", "Policy versus implementation", 3, 3, "Write a rule intent before writing a rule."),
                L("02-verification", "Verifying a host firewall change", 3, 3, "Confirm a local deny rule and remove it during cleanup."),
            ], "Temporary local firewall change with mandatory rollback. Skip if the host firewall cannot be modified."),
            U("09-ids", "IDS and IPS", 3, [
                L("01-detection", "Signatures, anomalies, and placement", 3, 3, "Explain false positives and where a sensor is blind."),
                L("02-rule", "A local detection rule for a lab signal", 3, 4, "Alert on a synthetic lab pattern and show a true negative."),
            ], "Run a local rule engine if installed; otherwise specify the rule and mark execution blocked."),
            U("10-fuzzing", "Protocol fuzzing", 4, [
                L("01-harness", "Harnesses, corpora, and oracles", 4, 4, "Fuzz a local parser, not a network peer."),
                L("02-triage", "Crash triage and deduplication", 4, 4, "Reduce a crash to a fixture and a defect class."),
            ], "Fuzz the CSE-02 parser when a fuzzer is available."),
            U("11-capstone", "Network assessment capstone", 4, [
                L("01-brief", "Capstone brief: isolated network inventory", 4, 10, "Produce a service inventory of an isolated lab and a small inventory utility."),
            ], "Requires an isolated lab network defined by the student."),
        ],
    },
    {
        "id": "CSE-04",
        "slug": "04-linux",
        "title": "Linux security",
        "prerequisites": ["CSE-01", "CSE-02"],
        "objective": "Assess and harden Linux systems from kernel boundaries, file permissions, and service configuration.",
        "units": [
            U("01-kernel", "Kernel and user space", 3, [
                L("01-boundary", "User and kernel mode", 3, 3, "Name the hardware and software pieces that enforce the boundary."),
                L("02-interfaces", "System calls and kernel interfaces", 3, 3, "Find which interface a local program uses for a given effect."),
            ], "Strace or dtruss a local process. Record if the tracer is unavailable."),
            U("02-elf", "ELF and loaders", 3, [
                L("01-format", "ELF segments and dynamic linking", 3, 4, "Read a header and predict what the loader will map."),
                L("02-inspection", "Inspecting a binary without executing unknown code", 3, 3, "Use readelf or llvm-readobj on a binary you compiled."),
            ], "Compile a small binary and dump its program headers."),
            U("03-filesystems", "Filesystems and ACLs", 2, [
                L("01-permissions", "Modes, ownership, and ACLs", 2, 3, "Predict access from mode bits and ACL entries."),
                L("02-mounts", "Mount options and sensitive paths", 3, 3, "Explain nosuid, nodev, and noexec as boundaries, not as complete controls."),
            ], "Create a temporary directory with a restrictive mode and verify access."),
            U("04-privileges", "UID, GID, and capabilities", 3, [
                L("01-ids", "Real, effective, and saved IDs", 3, 3, "Predict the result of a setuid-style credential change in a lab binary you own."),
                L("02-capabilities", "Linux capabilities", 3, 4, "Replace a hypothetical full-root requirement with a narrower capability and name the residual risk."),
            ], "Lab binary that drops privileges. Do not setuid a shell."),
            U("05-access", "PAM and SSH", 3, [
                L("01-pam", "PAM stacks", 3, 3, "Read a stack and state which module can fail open."),
                L("02-ssh", "SSH server configuration review", 3, 3, "Review a configuration fixture for authentication and forwarding risks."),
            ], "Review fixtures. Do not weaken the host SSH daemon."),
            U("06-systemd", "systemd and services", 3, [
                L("01-units", "Units, dependencies, and user services", 3, 3, "Trace how a service starts and which user it runs as."),
                L("02-hardening", "Service sandbox directives", 3, 3, "Apply a restrictive unit setting in a user service and confirm the restriction."),
            ], "User-level systemd unit when systemd is present. Blocked on macOS authoring hosts."),
            U("07-containers", "Namespaces and seccomp", 4, [
                L("01-namespaces", "Namespaces and cgroups", 4, 4, "State which namespace isolates a given resource."),
                L("02-seccomp", "Seccomp filters", 4, 4, "Read a filter and identify a syscall it still allows."),
            ], "Container or unshare lab when the kernel allows it."),
            U("08-config", "Configuration assessment", 3, [
                L("01-method", "Configuration assessment method", 3, 3, "Compare a desired baseline to observed state."),
                L("02-evidence", "Evidence and exceptions", 3, 3, "Record an exception without turning it into an unreviewed waiver."),
            ], "Assess a provided fixture configuration, not a production fleet."),
            U("09-memory", "Memory safety research", 4, [
                L("01-defects", "Spatial and temporal defects", 4, 4, "Classify a local toy defect and its sanitizer evidence."),
                L("02-patch", "Patch and regression test", 4, 4, "Show the defect test fail before the patch and pass after."),
            ], "Toy C program, ASan, and a fixed revision. No code-execution exploit."),
            U("10-hardening", "Audit and hardening", 3, [
                L("01-auditd", "Audit events worth collecting", 3, 3, "Select events that support a stated detection goal."),
                L("02-baseline", "A local hardening baseline", 3, 4, "Apply and roll back one reversible setting."),
            ], "Baseline checklist executed only where the host allows it."),
            U("11-capstone", "Linux assessment capstone", 4, [
                L("01-brief", "Capstone brief: Linux VM audit and toy memory defect", 4, 12, "Audit an isolated Linux VM and patch one toy memory defect."),
            ], "Requires a Linux VM. Authoring macOS host is not a substitute."),
        ],
    },
    {
        "id": "CSE-05",
        "slug": "05-windows",
        "title": "Windows and Active Directory security",
        "prerequisites": ["CSE-01", "CSE-02"],
        "objective": "Reason about Windows and Active Directory trust paths, and validate configuration fixes in a synthetic domain.",
        "units": [
            U("01-nt", "NT architecture", 3, [
                L("01-components", "Kernel, subsystems, and sessions", 3, 3, "Place Win32, services, and sessions in the NT architecture."),
                L("02-boundaries", "Trust boundaries on a single Windows host", 3, 3, "List boundaries that a later token lesson will test."),
            ], "Conceptual plus any local Windows VM. Blocked on a Mac without a Windows guest."),
            U("02-tokens", "Processes, handles, and tokens", 3, [
                L("01-tokens", "Primary tokens and impersonation", 3, 4, "Explain how a handle inherits access."),
                L("02-integrity", "Integrity levels and UI isolation", 3, 3, "Predict which process can write to which object."),
            ], "Requires Windows."),
            U("03-access-control", "SIDs, ACLs, and privileges", 3, [
                L("01-dacls", "DACLs and inheritance", 3, 4, "Read an ACL and compute effective access."),
                L("02-privileges", "Privileges versus rights", 3, 3, "Separate SeDebugPrivilege-class risk as a concept from any procedure that uses it."),
            ], "ACL fixture review. No privilege-escalation procedure."),
            U("04-pe", "PE format", 3, [
                L("01-structure", "PE headers and sections", 3, 3, "Identify entry point, imports, and section permissions."),
                L("02-loading", "What the loader resolves", 3, 3, "Connect imports to runtime behavior you can observe in a debugger you own."),
            ], "Parse a PE you compiled, or a fixture header if no Windows compiler exists."),
            U("05-authentication", "NTLM and Kerberos", 3, [
                L("01-ntlm", "NTLM properties and relay risk", 3, 4, "Explain why NTLM is a relay-prone authenticator. No relay tooling."),
                L("02-kerberos", "Kerberos tickets and PAC trust", 3, 4, "Trace a service ticket at the protocol-role level."),
            ], "Diagram and fixture. No credential material from real domains."),
            U("06-ad", "Forests, trusts, and GPOs", 4, [
                L("01-structure", "Domains, forests, and trusts", 4, 4, "State what a trust direction allows."),
                L("02-gpo", "GPO application and failure modes", 4, 3, "Predict effective policy given inheritance and enforcement."),
            ], "Synthetic directory data. No production directory queries."),
            U("07-protocols", "SMB, RPC, and LDAP", 4, [
                L("01-roles", "Protocol roles and sensitive operations", 4, 4, "Identify which operations change directory state."),
                L("02-exposure", "Exposure review on an isolated lab", 4, 3, "List listeners that should not face an untrusted segment."),
            ], "Isolated lab only."),
            U("08-powershell", "PowerShell", 3, [
                L("01-language", "Language, execution policy, and logging", 3, 3, "Explain logging limits of script block logging."),
                L("02-constrained", "Constrained language and JEA", 3, 3, "Define a role that can restart one service and nothing else."),
            ], "Requires Windows PowerShell."),
            U("09-trust-paths", "Configuration and trust-path assessment", 4, [
                L("01-graph", "Building a permission graph", 4, 4, "Model control relationships from exported synthetic data."),
                L("02-validation", "Validating a fix", 4, 4, "Show a path disappear after a configuration change."),
            ], "Offline graph of synthetic ACLs."),
            U("10-telemetry", "ETW, Sysmon, and hardening", 3, [
                L("01-etw", "ETW providers and Sysmon", 3, 4, "Choose events that evidence a stated behavior."),
                L("02-hardening", "Local hardening priorities", 3, 3, "Prioritize controls by the trust boundary they close."),
            ], "Requires Windows telemetry. Otherwise the lesson stays at fixture level."),
            U("11-capstone", "Active Directory capstone", 4, [
                L("01-brief", "Capstone brief: synthetic domain permission map", 4, 12, "Map permissions in a synthetic domain and validate a fix."),
            ], "Requires a synthetic AD lab."),
        ],
    },
    {
        "id": "CSE-06",
        "slug": "06-macos",
        "title": "macOS security",
        "prerequisites": ["CSE-01", "CSE-02"],
        "objective": "Audit macOS applications and platform controls on Apple silicon, using this host where the control is locally observable.",
        "units": [
            U("01-xnu", "XNU, Mach, and BSD", 3, [
                L("01-architecture", "Mach, BSD, and the unified kernel", 3, 4, "Place tasks, ports, and BSD processes in XNU."),
                L("02-boundaries", "User-kernel boundaries on macOS", 3, 3, "Identify which local tools report each boundary."),
            ], "Read-only inspection on the authoring Mac."),
            U("02-arm64", "ARM64", 3, [
                L("01-isa", "AArch64 state and Apple differences", 3, 4, "Read a short Apple ARM64 function and name the ABI registers."),
                L("02-paging", "Apple silicon page size and implications", 2, 2, "Explain what a 16 KiB page changes for alignment-sensitive code."),
            ], "Disassemble a function from the architecture lab binary."),
            U("03-macho", "Mach-O", 3, [
                L("01-format", "Mach-O layout", 3, 3, "Identify slices, load commands, and linked libraries."),
                L("02-tools", "otool and llvm-objdump", 3, 3, "Dump load commands for a binary you compiled."),
            ], "Inspect the architecture lab binary."),
            U("04-signing", "Code signing and notarization", 3, [
                L("01-signatures", "Signatures, Team IDs, and hardened runtime", 3, 4, "Read codesign output and state what it does not prove."),
                L("02-notarization", "Notarization and stapling", 3, 3, "Describe the online and offline checks."),
            ], "codesign -dv on a binary you built, if Gatekeeper metadata exists."),
            U("05-platform", "SIP and Gatekeeper", 3, [
                L("01-sip", "SIP protected locations", 3, 3, "Explain a denied write under SIP without disabling SIP."),
                L("02-gatekeeper", "Gatekeeper assessment policy", 3, 3, "Describe quarantine and why it is not an application sandbox."),
            ], "Observe SIP status. Do not disable SIP."),
            U("06-tcc", "TCC and entitlements", 3, [
                L("01-tcc", "TCC protected resources", 3, 3, "Map a sensitive resource to the prompt and the persistence of the grant."),
                L("02-entitlements", "Entitlements on a self-signed app", 3, 4, "Read an entitlement plist and name the capability it grants."),
            ], "Inspect a self-authored app. Do not bypass TCC."),
            U("07-keychain", "Keychain security model", 3, [
                L("01-items", "Keychain items and ACLs", 3, 3, "Explain when an app can read a secret it did not create."),
                L("02-design", "Designing a lab secret", 3, 3, "Store a synthetic secret and document its ACL. Never use a real credential."),
            ], "Synthetic keychain item in a temporary keychain."),
            U("08-sandbox", "Sandbox architecture", 3, [
                L("01-model", "Seatbelt profiles", 3, 4, "Read a profile and list denied operations."),
                L("02-limits", "Sandbox escape classes, conceptually", 4, 3, "Classify escape impact. No exploit procedure."),
            ], "Compile and run a tiny sandboxed helper if the SDK supports it."),
            U("09-lldb", "LLDB analysis", 3, [
                L("01-basics", "LLDB on a binary you own", 3, 3, "Break on main, print a register, and continue."),
                L("02-crash", "Reading a local crash", 3, 4, "Map a crash address to a source line you compiled with debug info."),
            ], "LLDB session against the lab binary."),
            U("10-logging", "Logging and hardening", 3, [
                L("01-unified", "Unified logging", 3, 3, "Query a log predicate for a lab process."),
                L("02-hardening", "A practical hardening set for a developer Mac", 3, 3, "Recommend controls that do not require disabling platform protections."),
            ], "log show for a lab process, scoped and short."),
            U("11-capstone", "macOS application capstone", 4, [
                L("01-brief", "Capstone brief: audit a self-authored macOS application", 4, 10, "Document entitlements, sandbox, and signing of an app you wrote."),
            ], "Student-authored app."),
        ],
    },
    {
        "id": "CSE-07",
        "slug": "07-web",
        "title": "Web application security",
        "prerequisites": ["CSE-01"],
        "objective": "Assess a local deliberately vulnerable web application by mechanism, evidence, and remediation.",
        "units": [
            U("01-http-internals", "HTTP and browser internals", 2, [
                L("01-messages", "Messages beyond the foundations lesson", 2, 3, "Cover transfer encodings, cookies on the wire, and connection reuse."),
                L("02-client", "Client-side execution context", 3, 3, "Separate the document, the origin, and the network stack."),
            ], "Local HTTP fixture."),
            U("02-sessions", "Cookies and sessions", 3, [
                L("01-cookies", "Cookie attributes", 3, 3, "Predict Send behavior from Secure, HttpOnly, SameSite, and Path."),
                L("02-session-storage", "Server-side session storage", 3, 3, "Fix a session identifier that is predictable in a local app."),
            ], "Local app only. Synthetic users."),
            U("03-authentication", "Authentication", 3, [
                L("01-flows", "Password, MFA, and recovery flows", 3, 4, "Threat-model recovery as part of authentication."),
                L("02-failures", "Failure handling and account state", 3, 3, "Remove a local user-enumeration oracle or document why it remains."),
            ], "Local accounts with synthetic passwords."),
            U("04-access-control", "Access control", 3, [
                L("01-models", "DAC, roles, and object-level checks", 3, 3, "Write an authorization decision as a function of subject, action, and object."),
                L("02-testing", "Testing access control", 3, 4, "Show one missing object check and the regression test that locks it."),
            ], "Two synthetic tenants."),
            U("05-injection", "Injection", 3, [
                L("01-mechanism", "Injection as a parser confusion", 3, 4, "Explain SQL and command injection as leaving one grammar and entering another."),
                L("02-remediation", "Parameterized interfaces and tests", 3, 4, "Replace string concatenation with a parameter API and prove the defect is gone."),
            ], "Local query API. Payloads stay inside the test suite as data fixtures, not as an attack guide against other systems."),
            U("06-xss-csrf", "XSS and CSRF", 3, [
                L("01-xss", "HTML parsing and output encoding", 3, 4, "Encode for the correct context and test a reflected local page."),
                L("02-csrf", "Cross-site request confusion", 3, 3, "Add a token or SameSite control and show the forged local request fail."),
            ], "Loopback pages only."),
            U("07-ssrf", "SSRF and parser boundaries", 4, [
                L("01-fetch", "Server-side fetch trust", 4, 4, "Define an allowlist and a DNS rebinding limitation."),
                L("02-parsers", "Content-type and parser differentials", 4, 3, "Show two parsers disagreeing on a local fixture."),
            ], "Local fetcher with a blocked metadata address."),
            U("08-files", "File handling", 3, [
                L("01-paths", "Path traversal", 3, 3, "Canonicalize and confine a path to a root."),
                L("02-uploads", "Upload storage", 3, 3, "Store a synthetic upload outside the web root and restrict types."),
            ], "Temporary directory jail."),
            U("09-deserialization", "Deserialization", 4, [
                L("01-mechanism", "Object graphs and gadget risk", 4, 4, "Explain why deserializing untrusted object graphs is unsafe. No gadget chains."),
                L("02-safe-formats", "Safe data formats", 3, 3, "Replace a local unsafe parser with an explicit schema."),
            ], "Schema-validated JSON or protobuf fixture."),
            U("10-cache", "Cache and proxy security", 3, [
                L("01-cache-keys", "Cache keys and sensitive responses", 3, 3, "Show a response that must be uncacheable."),
                L("02-proxy", "Reverse proxy header trust", 3, 3, "Stop trusting a forwarded header from an untrusted hop."),
            ], "Local proxy fixture."),
            U("11-races", "Race conditions", 4, [
                L("01-toctou", "Time-of-check to time-of-use", 4, 4, "Reproduce a local logic race with two clients."),
                L("02-fix", "Atomic check and retest", 4, 3, "Close the race with a transactional update."),
            ], "Local application. No production target."),
            U("12-source-review", "Source review", 3, [
                L("01-method", "Review method", 3, 3, "Review along trust boundaries rather than file order alone."),
                L("02-notes", "Writing review notes", 3, 3, "Produce a finding a maintainer can reproduce."),
            ], "Review the local web lab sources."),
            U("13-capstone", "Web assessment capstone", 4, [
                L("01-brief", "Capstone brief: local vulnerable application", 4, 12, "Assess a local vulnerable app and submit a report. No external targets."),
            ], "App shipped in labs/07-web when that package is generated."),
        ],
    },
    {
        "id": "CSE-08",
        "slug": "08-backend",
        "title": "API and complex backend security",
        "prerequisites": ["CSE-01", "CSE-07"],
        "objective": "Test authorization and transaction invariants in a synthetic multi-tenant service.",
        "units": [
            U("01-styles", "REST, GraphQL, gRPC, and WebSockets", 3, [
                L("01-styles", "Interface styles and their attack surface", 3, 4, "Compare where authorization is easiest to omit in each style."),
                L("02-contracts", "Schemas and compatibility", 3, 3, "Reject an unknown field that changes a privileged default."),
            ], "Local service."),
            U("02-authn", "JWT, OAuth, and OIDC", 3, [
                L("01-tokens", "Token structure and validation", 3, 4, "Validate issuer, audience, expiry, and signature. Document alg confusion as a class, not a forge procedure."),
                L("02-oauth", "OAuth and OIDC roles", 3, 4, "Trace an authorization code on loopback with a synthetic client."),
            ], "Local identity fixture."),
            U("03-service-identity", "Service identity", 3, [
                L("01-workload", "Workload identity", 3, 3, "Authenticate a service without embedding a long-lived shared password in source."),
                L("02-mtls", "Mutual TLS limits", 3, 3, "State what a client certificate does not authorize."),
            ], "Local certificates."),
            U("04-tenancy", "Multi-tenant isolation", 4, [
                L("01-models", "Pooled and siloed tenancy", 4, 4, "Choose a model and name the boundary that enforces it."),
                L("02-tests", "Cross-tenant tests", 4, 4, "Fail a request that uses another tenant's object identifier."),
            ], "Synthetic tenants."),
            U("05-transactions", "Database transactions", 3, [
                L("01-isolation", "Isolation levels", 3, 4, "Produce an anomaly allowed by the chosen isolation level."),
                L("02-authz", "Authorization inside a transaction", 3, 3, "Hold the lock that makes an authorization check stable."),
            ], "SQLite or Postgres if available."),
            U("06-payments", "Payment state machines", 4, [
                L("01-states", "States, refunds, and ledger entries", 4, 4, "Model a payment so a client cannot skip a state."),
                L("02-tests", "Invariant tests", 4, 3, "Assert money conservation on synthetic amounts."),
            ], "Synthetic currency only."),
            U("07-idempotency", "Idempotency", 3, [
                L("01-keys", "Idempotency keys", 3, 3, "Replay a request and observe one side effect."),
                L("02-scope", "Key scope and tenant binding", 3, 3, "Prevent one tenant from replaying another's key."),
            ], "Local API."),
            U("08-webhooks", "Webhooks", 3, [
                L("01-signatures", "Signature verification", 3, 3, "Reject a missing or stale signature."),
                L("02-replay", "Replay and ordering", 3, 3, "Store a nonce or timestamp window."),
            ], "Local sender and receiver."),
            U("09-queues", "Queues and caches", 3, [
                L("01-queues", "Queue trust", 3, 3, "Authenticate a job producer."),
                L("02-cache", "Cache poisoning and tenancy", 3, 3, "Include the tenant in the cache key."),
            ], "In-process queue."),
            U("10-logic", "Business logic", 4, [
                L("01-invariants", "Invariants that are not input validation", 4, 4, "Write an invariant a unit test can own."),
                L("02-limits", "Limits, quotas, and abuse cases", 3, 3, "Enforce a quota server-side."),
            ], "Local workflow."),
            U("11-tracing", "Distributed tracing", 3, [
                L("01-traces", "Traces and baggage", 3, 3, "Avoid putting secrets in span attributes."),
                L("02-investigation", "Using a trace in an assessment", 3, 3, "Point a finding at a span that shows the missing check."),
            ], "Local trace exporter."),
            U("12-capstone", "Multi-tenant service capstone", 4, [
                L("01-brief", "Capstone brief: synthetic SaaS invariants", 4, 16, "Build a synthetic multi-tenant service and test authorization and transactions."),
            ], "Student service. A later generation pass may add a starter tree, not a solved audit."),
        ],
    },
    {
        "id": "CSE-09",
        "slug": "09-reverse-engineering",
        "title": "Reverse engineering",
        "prerequisites": ["CSE-01", "CSE-02"],
        "objective": "Recover the behavior of binaries you compiled, using static and dynamic evidence.",
        "units": [
            U("01-assembly", "x86-64 and ARM64 assembly", 3, [
                L("01-arm64", "AArch64 instructions used by compilers", 3, 4, "Read prologue, calls, and branches produced by clang."),
                L("02-x86-64", "x86-64 instructions used by compilers", 3, 4, "Read the same function compiled for SysV x86-64 when a cross toolchain exists."),
            ], "Disassemble local objects. Cross compilation is blocked if the toolchain is absent."),
            U("02-abi", "ABI and calling conventions", 3, [
                L("01-aapcs", "AAPCS64 arguments and returns", 3, 3, "Predict which register holds the first integer argument."),
                L("02-stack", "Stack frames and callee-saved registers", 3, 3, "Identify spilled locals in a debug build."),
            ], "LLDB or objdump on a local binary."),
            U("03-formats", "ELF, PE, and Mach-O", 3, [
                L("01-comparison", "Comparing object formats", 3, 3, "Map segments, sections, and entry points across formats."),
                L("02-macho-lab", "Mach-O on the authoring host", 3, 3, "Use the host format in depth and treat ELF and PE as specified comparisons."),
            ], "Local Mach-O. ELF if a Linux toolchain is installed."),
            U("04-static", "Static analysis", 3, [
                L("01-method", "Static recovery method", 3, 4, "Name functions from evidence rather than from symbol guesses alone."),
                L("02-limits", "Limits of static analysis", 3, 3, "List behaviors that depend on runtime input."),
            ], "Strip a local binary and recover one function."),
            U("05-dynamic", "Dynamic analysis", 3, [
                L("01-observation", "Observing a process you own", 3, 3, "Trace library calls of a local program."),
                L("02-instrumentation", "Lightweight instrumentation", 3, 4, "Log a chosen function with a debugger breakpoint."),
            ], "Local binary only."),
            U("06-debuggers", "GDB, LLDB, and WinDbg", 3, [
                L("01-lldb", "LLDB workflow", 3, 3, "Use breakpoints, register reads, and backtraces."),
                L("02-others", "GDB and WinDbg when to switch", 3, 2, "State which debugger matches which target. Do not invent session transcripts."),
            ], "LLDB required. GDB and WinDbg marked blocked if absent."),
            U("07-ghidra", "Ghidra", 3, [
                L("01-project", "Loading a binary you compiled", 3, 3, "Import a Mach-O or ELF and name the entry."),
                L("02-decompiler", "Reading decompiler output critically", 3, 4, "Correct one decompiler mistake using the disassembly."),
            ], "Blocked until Ghidra is installed. Lesson text must not claim a session occurred."),
            U("08-diffing", "Binary diffing", 4, [
                L("01-method", "Diffing two builds", 4, 4, "Localize a one-line source change in the binary."),
                L("02-patch", "Confirming a security patch", 4, 3, "Show a bounds check appear after the rebuild."),
            ], "Two local builds."),
            U("09-crashes", "Crash triage", 4, [
                L("01-classes", "Crash classes", 4, 3, "Separate null dereference, bounds violation, and abort."),
                L("02-repro", "Minimizing a local crash", 4, 4, "Reduce an input fixture until a sanitizer report is stable."),
            ], "Local toy program."),
            U("10-capstone", "Reverse engineering capstone", 4, [
                L("01-brief", "Capstone brief: document a self-compiled binary", 4, 10, "Explain behavior from the binary and then compare with source."),
            ], "Student binary."),
        ],
    },
    {
        "id": "CSE-10",
        "slug": "10-exploit-research",
        "title": "Vulnerability research",
        "prerequisites": ["CSE-02", "CSE-04", "CSE-09"],
        "objective": "Find, explain, patch, and regression-test memory-safety defects in toy programs. Proofs stop at demonstrating the defect and the fix.",
        "units": [
            U("01-allocators", "Stack and heap internals", 4, [
                L("01-stack", "Stack frames and adjacent objects", 4, 4, "Draw a frame and predict what an overflow would be adjacent to."),
                L("02-heap", "Heap allocation metadata at a conceptual level", 4, 4, "Explain allocator reuse without a heap exploit."),
            ], "Diagram plus a local struct layout program."),
            U("02-bounds", "Bounds errors", 4, [
                L("01-class", "Spatial safety failures", 4, 3, "Classify off-by-one, unchecked copy, and wrong size."),
                L("02-repair", "Detection and repair", 4, 4, "ASan report, patch, regression test."),
            ], "Toy function. No shellcode or control-flow hijack."),
            U("03-integers", "Integer and signedness errors", 4, [
                L("01-wrap", "Wrap, truncation, and promotion", 4, 3, "Show a length computation that wraps."),
                L("02-check", "Checked arithmetic", 4, 3, "Use a checked conversion before an allocation size."),
            ], "Unit tests of wrapping size math."),
            U("04-formats", "Format strings", 3, [
                L("01-mechanism", "Format string contracts", 3, 3, "Explain why a user string must not be a format. No memory-read payload."),
                L("02-fix", "Constant formats", 2, 2, "Pass user data as an argument and test the output."),
            ], "Local printf misuse and fix."),
            U("05-lifetime", "Use-after-free and double-free", 4, [
                L("01-lifetime", "Lifetime errors", 4, 4, "Read an ASan lifetime report."),
                L("02-ownership", "Ownership repair", 4, 3, "Move the object to a unique owner."),
            ], "Local toy. No allocator exploit."),
            U("06-types", "Type confusion", 4, [
                L("01-casts", "Casts and strict aliasing", 4, 3, "Identify an invalid cast."),
                L("02-variants", "Safer representations", 4, 3, "Replace the cast with a discriminated union or std::variant."),
            ], "Local C++ program."),
            U("07-races", "Race conditions", 4, [
                L("01-memory", "Data races", 4, 3, "Define a data race and a happens-before edge."),
                L("02-files", "Filesystem races", 4, 4, "Replace a check-then-act with an atomic open."),
            ], "Local threads or files."),
            U("08-control-flow", "Control-flow concepts", 4, [
                L("01-integrity", "Control-flow integrity as a goal", 4, 3, "Describe forward and backward edge integrity. No ROP or shellcode."),
                L("02-design", "Removing the need to hijack control flow in a lab", 4, 3, "Prefer a proof that shows corrupted state and a patch that restores the check."),
            ], "Conceptual lab with a patched bounds check."),
            U("09-mitigations", "ASLR, NX, PIE, and canaries", 4, [
                L("01-mechanisms", "What each mitigation checks", 4, 4, "Map a compiler flag to a binary property you can inspect."),
                L("02-limits", "Residual risk", 4, 3, "State a defect class each mitigation does not remove."),
            ], "Inspect flags on a local binary. Do not bypass mitigations."),
            U("10-fuzzing", "Fuzzing", 4, [
                L("01-design", "Harness design", 4, 4, "Fuzz a pure function with a narrow input."),
                L("02-campaign", "Running a short campaign", 4, 4, "Record corpus, crashes, and version. Skip if no fuzzer is installed."),
            ], "libFuzzer if the toolchain supports it."),
            U("11-root-cause", "Root-cause analysis", 4, [
                L("01-method", "From symptom to defect", 4, 4, "Write a causal chain a reviewer can dispute."),
                L("02-impact", "Impact without overclaiming", 4, 3, "Separate a crash from code execution."),
            ], "Written analysis of a lab crash."),
            U("12-poc-labs", "Controlled local proofs", 4, [
                L("01-standard", "Proof standard for this curriculum", 4, 3, "A proof shows the violated invariant on an owned toy. It is not a weaponized exploit."),
                L("02-example", "Annotated local defect and fix", 4, 5, "Walk one checked-in toy from failing test to passing test."),
            ], "Repository toy under labs/10-exploit-research."),
            U("13-regression", "Regression testing", 3, [
                L("01-tests", "Security regression tests", 3, 3, "Keep the previously failing input as a test."),
                L("02-ci", "Running regressions locally", 3, 2, "Document the command a later change must pass."),
            ], "CTest or a Python driver."),
            U("14-capstone", "Vulnerability research capstone", 5, [
                L("01-brief", "Capstone brief: patch a toy memory-safety flaw", 5, 12, "Reproduce a flaw with a non-destructive proof and verify a patch."),
            ], "Toy binary shipped with the capstone when generated."),
        ],
    },
    {
        "id": "CSE-11",
        "slug": "11-ai",
        "title": "AI, LLM, and agent security",
        "prerequisites": ["CSE-02", "CSE-08"],
        "objective": "Evaluate local agents, RAG pipelines, and tool permissions using synthetic data.",
        "units": [
            U("01-transformers", "Transformers and tokenization", 3, [
                L("01-model", "Transformer data flow", 3, 4, "Trace tokens through attention at a systems level."),
                L("02-tokens", "Tokenization failures", 3, 3, "Show a split that surprises a downstream parser."),
            ], "Local tokenizer if installed. Otherwise a small pure-Python tokenizer toy."),
            U("02-embeddings", "Embeddings and inference", 3, [
                L("01-vectors", "Embeddings as approximate meaning", 3, 3, "Explain why nearest neighbor is not authorization."),
                L("02-inference", "Inference APIs and data handling", 3, 3, "Keep synthetic prompts out of logs you would not show a student."),
            ], "Local vector math on synthetic sentences."),
            U("03-hierarchy", "Instruction hierarchy", 3, [
                L("01-layers", "System, developer, and user instructions", 3, 3, "Define which layer is allowed to grant a tool."),
                L("02-conflicts", "Conflicting instructions", 3, 3, "Specify a deterministic winner for a local policy engine."),
            ], "Policy engine, not a jailbreak catalog."),
            U("04-injection", "Prompt injection evaluation", 4, [
                L("01-classes", "Direct and indirect injection", 4, 4, "Classify untrusted text that tries to change the task."),
                L("02-harness", "Evaluation harness", 4, 4, "Score a local policy on a synthetic corpus. Do not collect bypasses for real assistants."),
            ], "Synthetic corpus in-repo."),
            U("05-rag", "RAG trust boundaries", 4, [
                L("01-pipeline", "Ingest, retrieve, and generate", 4, 4, "Mark which stage first sees untrusted bytes."),
                L("02-controls", "Retrieval controls", 4, 3, "Filter by tenant before similarity."),
            ], "Local documents, synthetic."),
            U("06-vectors", "Vector store isolation", 4, [
                L("01-indexes", "Index per tenant versus metadata filters", 4, 3, "Show a filter bug that leaks a synthetic document."),
                L("02-fix", "Enforce the filter in the query API", 4, 3, "Regression test the leak."),
            ], "Embedded vector store."),
            U("07-tools", "Tool calling", 4, [
                L("01-schema", "Tool schemas", 4, 3, "Reject arguments outside the schema."),
                L("02-side-effects", "Side effects and confirmation", 4, 4, "Require a separate allow decision for a mutating tool."),
            ], "Mock tools only."),
            U("08-permissions", "Agent permissions", 4, [
                L("01-policy", "Capability policy", 4, 4, "Grant the minimum tool set per task."),
                L("02-tests", "Permission tests", 4, 3, "Assert a denied tool call does not run."),
            ], "Local agent loop with mocks."),
            U("09-mcp", "MCP", 4, [
                L("01-architecture", "MCP roles and messages", 4, 4, "Describe server, client, and tool exposure."),
                L("02-security", "MCP permission boundaries", 4, 4, "Prevent a server from receiving a synthetic secret it does not need."),
            ], "Local MCP or a fixture conversation if no SDK is installed."),
            U("10-memory", "Memory integrity", 4, [
                L("01-stores", "Agent memory stores", 4, 3, "Treat memory as untrusted input on the next turn."),
                L("02-poison", "Synthetic memory poisoning", 4, 3, "Detect a memory write that changes policy."),
            ], "Local memory file."),
            U("11-output", "Output handling", 3, [
                L("01-sinks", "Sinks: HTML, shell, SQL, files", 3, 4, "Encode or parameterize model output for each sink."),
                L("02-tests", "Sink tests", 3, 3, "A synthetic model reply cannot break the local sink."),
            ], "Local sinks."),
            U("12-supply", "Supply chain", 3, [
                L("01-artifacts", "Models, datasets, and plugins", 3, 3, "Pin a component and record its hash."),
                L("02-review", "Reviewing a plugin manifest", 3, 3, "List tools a plugin would gain."),
            ], "Fixture manifest. No remote install required."),
            U("13-metrics", "Evaluation metrics", 4, [
                L("01-metrics", "Security metrics versus quality metrics", 4, 3, "Define a deny-rate that is not a usefulness score."),
                L("02-reporting", "Reporting an evaluation", 4, 3, "Include corpus size, version, and known blind spots."),
            ], "Score the local harness."),
            U("14-repro", "Research reproducibility", 4, [
                L("01-protocol", "Experiment protocol", 4, 3, "Freeze inputs, code, and expected metric."),
                L("02-limits", "What not to claim", 4, 2, "Label an unevaluated model behavior as unverified."),
            ], "One recorded local experiment."),
            U("15-capstone", "Agent security capstone", 5, [
                L("01-brief", "Capstone brief: local agent and synthetic secrets", 5, 14, "Build a local agent with mock tools and evaluate permission enforcement."),
            ], "Student agent. Secrets must be synthetic."),
        ],
    },
    {
        "id": "CSE-12",
        "slug": "12-cloud",
        "title": "Cloud and infrastructure security",
        "prerequisites": ["CSE-03", "CSE-04"],
        "objective": "Assess cloud and container configuration with local substitutes where no cloud account exists.",
        "units": [
            U("01-providers", "AWS, Azure, and GCP architecture", 3, [
                L("01-map", "Account, project, and network maps", 3, 4, "Compare the three providers' isolation primitives."),
                L("02-local", "What a local lab can and cannot represent", 3, 2, "Avoid claiming a Docker run is a cloud account boundary."),
            ], "Diagram and fixture policies."),
            U("02-iam", "IAM", 3, [
                L("01-policies", "Policy evaluation", 3, 4, "Explain allow, deny, and resource scope."),
                L("02-review", "Reviewing a synthetic policy", 3, 4, "Find a wildcard action in a fixture and narrow it."),
            ], "Fixture JSON or YAML. No live account required."),
            U("03-network", "Network boundaries", 3, [
                L("01-vpcs", "Private networks and public edges", 3, 3, "Place a service relative to an internet gateway."),
                L("02-private", "Private service access", 3, 3, "State how an admin path should differ from a user path."),
            ], "Diagram or local container network."),
            U("04-storage", "Object storage", 3, [
                L("01-acls", "Buckets, objects, and public access", 3, 3, "Identify a public-read fixture."),
                L("02-encryption", "Encryption and key ownership", 3, 3, "Separate TLS in transit from object encryption."),
            ], "Fixture policy."),
            U("05-docker", "Docker", 3, [
                L("01-model", "Images, containers, and the daemon", 3, 3, "Explain why the daemon is a high-privilege boundary."),
                L("02-runtime", "Runtime configuration review", 3, 4, "Review a compose file for privileged mode and mounts."),
            ], "Local engine if installed. Otherwise fixture review and blocked execution."),
            U("06-kubernetes", "Kubernetes", 4, [
                L("01-objects", "API objects and RBAC", 4, 4, "Read a RoleBinding fixture."),
                L("02-pods", "Pod security", 4, 4, "Reject a privileged pod in a local policy test."),
            ], "kind or minikube if present."),
            U("07-cicd", "CI/CD", 3, [
                L("01-pipelines", "Pipeline trust", 3, 3, "Identify a secret printed in a log."),
                L("02-permissions", "Pipeline permissions", 3, 3, "Narrow a token used by a job."),
            ], "Fixture pipeline."),
            U("08-secrets", "Secrets management", 3, [
                L("01-storage", "Secret storage", 3, 3, "Keep a synthetic secret out of git."),
                L("02-rotation", "Rotation and consumers", 3, 3, "Describe a consumer that would keep using a revoked secret."),
            ], "Local env file ignored by git."),
            U("09-iac", "Infrastructure as code", 3, [
                L("01-review", "Reviewing a plan", 3, 4, "Read a plan for a security-relevant diff."),
                L("02-policy", "Policy as code", 3, 3, "Encode one rule as an automated check."),
            ], "Fixture plan."),
            U("10-logging", "Logging", 3, [
                L("01-events", "Control-plane and data-plane logs", 3, 3, "Choose logs that evidence an IAM change."),
                L("02-retention", "Retention and access to logs", 3, 2, "Protect logs from the principal they monitor."),
            ], "Fixture events."),
            U("11-assessment", "Configuration assessment", 4, [
                L("01-method", "Assessment method", 4, 3, "Scope an account or a local substitute."),
                L("02-report", "Writing the configuration finding", 4, 3, "Include the control, evidence, and fix."),
            ], "Fixture or local containers."),
            U("12-capstone", "Cloud capstone", 4, [
                L("01-brief", "Capstone brief: sandbox or local container audit", 4, 10, "Audit a sandbox account or a local container environment."),
            ], "Student environment."),
        ],
    },
    {
        "id": "CSE-13",
        "slug": "13-red-team",
        "title": "Authorized adversary simulation and detection",
        "prerequisites": ["CSE-03", "CSE-04", "CSE-05", "CSE-07"],
        "objective": "Plan scoped simulations, map technique classes to detection, and verify remediation. This package does not provide intrusion procedures.",
        "units": [
            U("01-roe", "Rules of engagement", 3, [
                L("01-scope", "Scope, targets, and stop conditions", 3, 3, "Write an authorization that names systems and forbidden actions."),
                L("02-safety", "Safety, data, and emergency stop", 3, 3, "Define how to halt and whom to call."),
            ], "Write a lab ROE for a loopback exercise."),
            U("02-threat-modeling", "Threat modeling", 3, [
                L("01-methods", "Data-flow and STRIDE", 3, 4, "Produce a data-flow diagram and threats per boundary."),
                L("02-priorities", "Prioritizing threats", 3, 3, "Rank by impact and exposure using evidence, not a catalog dump."),
            ], "Model the foundations client/server."),
            U("03-attack", "MITRE ATT&CK as a language", 3, [
                L("01-model", "Tactics, techniques, and procedures", 3, 3, "Use ATT&CK to name a behavior. Do not expand a technique into an attack procedure."),
                L("02-coverage", "Coverage statements", 3, 3, "Say which technique class a log can support."),
            ], "Map one lab detection to a technique ID after checking the ATT&CK site."),
            U("04-paths", "Attack-path graphs", 4, [
                L("01-edges", "Edges as permissions and trust", 4, 4, "Build a graph from configuration, not from exploited hosts."),
                L("02-cuts", "Cuts and fixes", 4, 3, "Remove an edge by a configuration change."),
            ], "Synthetic graph."),
            U("05-simulation", "Controlled simulation design", 4, [
                L("01-design", "Simulation design", 4, 4, "Specify a benign signal the defender should see."),
                L("02-ethics", "Limits of simulation", 4, 3, "Exclude malware, credential theft, persistence, and unowned systems."),
            ], "Generate a synthetic authentication-failure burst locally."),
            U("06-opsec", "Research privacy and accountability", 3, [
                L("01-privacy", "Protecting engagement data", 3, 3, "Minimize collected data and protect the report."),
                L("02-accountability", "Accountability", 3, 2, "Keep an activity log. Privacy is not concealment from the authorizing party."),
            ], "Write a data-handling note."),
            U("07-evidence", "Evidence handling", 3, [
                L("01-collection", "What to collect", 3, 3, "Collect the minimum that supports the claim."),
                L("02-integrity", "Integrity of notes", 3, 3, "Timestamp and hash evidence files."),
            ], "Hash a lab note."),
            U("08-detection", "Detection engineering", 4, [
                L("01-rules", "Detection requirements", 4, 4, "Write a rule from a behavior and a log field."),
                L("02-tests", "True positive and true negative", 4, 3, "Test the rule on synthetic events."),
            ], "Local rule over a fixture log."),
            U("09-purple", "Purple teaming", 4, [
                L("01-loop", "Hypothesis, signal, and gap", 4, 4, "Run one loop where the signal is a log event you emit on purpose."),
                L("02-tune", "Tuning without hiding the behavior", 4, 3, "Reduce noise by narrowing the predicate."),
            ], "Local log fixture."),
            U("10-reporting", "Rollback and reporting", 3, [
                L("01-rollback", "Rollback", 3, 3, "Restore the lab and show the baseline."),
                L("02-report", "Simulation report", 3, 4, "Write findings, detection gaps, and fixes."),
            ], "Report template filled with lab data."),
            U("11-capstone", "Simulation capstone", 5, [
                L("01-brief", "Capstone brief: lab simulation with telemetry", 5, 14, "Document a lab simulation, telemetry, and remediation verification."),
            ], "Student lab."),
        ],
    },
    {
        "id": "CSE-14",
        "slug": "14-bug-bounty",
        "title": "Bug bounty and disclosure",
        "prerequisites": ["CSE-07"],
        "objective": "Scope, test, and report vulnerabilities in authorized programs and local labs.",
        "units": [
            U("01-scope", "Program scope", 3, [
                L("01-reading", "Reading a scope", 3, 3, "Translate a policy into allowed and forbidden assets."),
                L("02-conflicts", "When a test would leave scope", 3, 2, "Stop and re-scope."),
            ], "Annotate a sample policy in the repo."),
            U("02-assets", "Asset inventory", 3, [
                L("01-inventory", "Building an inventory", 3, 3, "Record ownership evidence before testing."),
                L("02-changes", "Handling scope changes", 3, 2, "Drop an asset when ownership is unclear."),
            ], "Inventory a local lab."),
            U("03-architecture", "Architecture mapping", 3, [
                L("01-map", "Mapping from observation", 3, 4, "Draw components you can justify."),
                L("02-hypotheses", "Where to look next", 3, 3, "Derive tests from the map."),
            ], "Map the local web lab."),
            U("04-hypotheses", "Manual test hypotheses", 3, [
                L("01-writing", "Writing a falsifiable hypothesis", 3, 3, "State the observation that would disprove it."),
                L("02-records", "Test records", 3, 3, "Record negative tests."),
            ], "Three hypotheses against a local lab."),
            U("05-logic", "Authorization and business logic", 4, [
                L("01-authz", "Authorization hypotheses", 4, 4, "Test object access with two synthetic users."),
                L("02-logic", "Business-logic hypotheses", 4, 4, "Test a state transition the UI hides but the server must enforce."),
            ], "Local app."),
            U("06-false-positives", "False positive elimination", 3, [
                L("01-classes", "Common false positives", 3, 3, "Separate missing headers from demonstrated impact."),
                L("02-method", "Disconfirming a finding", 3, 3, "Try to refute your own report."),
            ], "Review a sample weak report."),
            U("07-impact", "Minimal impact validation", 3, [
                L("01-minimum", "Minimum evidence", 3, 3, "Prove impact with the smallest local demonstration."),
                L("02-stop", "Stopping conditions", 3, 2, "Do not access real personal data or extend access."),
            ], "Local demonstration standard."),
            U("08-scoring", "CWE and CVSS", 3, [
                L("01-cwe", "Choosing a CWE", 3, 3, "Pick the weakness, not a neighboring one."),
                L("02-cvss", "Scoring and its limits", 3, 3, "Score from the demonstrated impact and list assumptions."),
            ], "Score a lab finding. Check CWE and CVSS documents while writing."),
            U("09-reports", "Report writing", 3, [
                L("01-structure", "Report structure", 3, 3, "Use the report template."),
                L("02-quality", "Reproducibility review", 3, 3, "A second person can follow the lab steps."),
            ], "Write a report for a local finding."),
            U("10-disclosure", "Disclosure and retesting", 3, [
                L("01-coordination", "Coordinated disclosure", 3, 3, "Describe contact, timelines, and silence."),
                L("02-retest", "Retest", 3, 3, "Show the fix holds and the side effect you care about is gone."),
            ], "Retest the local patch."),
            U("11-capstone", "Disclosure capstone", 4, [
                L("01-brief", "Capstone brief: professional lab report", 4, 8, "Produce a report with reproducible evidence for a lab vulnerability."),
            ], "Local lab finding."),
        ],
    },
    {
        "id": "CSE-15",
        "slug": "15-tooling",
        "title": "Security tools and automation",
        "prerequisites": ["CSE-02"],
        "objective": "Automate scoped assessment tasks with tested tools and structured output.",
        "units": [
            U("01-observation", "Nmap and Wireshark", 3, [
                L("01-nmap", "Nmap as a scoped prober", 3, 3, "Document flags used against loopback only until a lab network exists."),
                L("02-wireshark", "Wireshark display filters", 3, 3, "Filter a local capture."),
            ], "Loopback or fixture pcap. Blocked if the tool is absent."),
            U("02-burp", "Burp Suite", 3, [
                L("01-proxy", "Local intercept proxy", 3, 3, "Proxy a loopback app."),
                L("02-repeater", "Repeating a request you are allowed to send", 3, 3, "Modify one parameter of a local request and record the result."),
            ], "Blocked if Burp is not installed."),
            U("03-debuggers", "GDB and Ghidra", 3, [
                L("01-place", "Where these tools fit", 3, 2, "Cross-link the reverse engineering units."),
                L("02-automation", "Automating a local debugger check", 3, 4, "Script LLDB or GDB only against a binary you compiled."),
            ], "Prefer LLDB on this host."),
            U("04-sysinternals", "Sysinternals", 3, [
                L("01-suite", "Process, autoruns, and handle inspection", 3, 3, "Describe the evidence each tool class produces."),
                L("02-lab", "Lab use", 3, 3, "Requires Windows. Mark blocked otherwise."),
            ], "Windows only."),
            U("05-scapy", "Scapy", 3, [
                L("01-craft", "Crafting a packet to yourself", 3, 4, "Send a packet to loopback and parse the reply you generated."),
                L("02-safety", "Safety limits", 3, 2, "Refuse destinations outside an allowlist."),
            ], "Blocked if Scapy or privileges are missing."),
            U("06-static", "Static analysis", 3, [
                L("01-compilers", "Compiler warnings as analyzers", 3, 3, "Turn on warnings and treat a new warning as a finding."),
                L("02-clang-tidy", "clang-tidy when available", 3, 3, "Run one check on a lab target."),
            ], "Local source."),
            U("07-fuzzers", "Fuzzers", 4, [
                L("01-choice", "Choosing a fuzzer", 4, 3, "Match the fuzzer to the harness."),
                L("02-run", "A short local run", 4, 4, "Record the actual command and result."),
            ], "Blocked if no fuzzer exists."),
            U("08-parsing", "Structured output parsing", 3, [
                L("01-formats", "JSON and XML tool output", 3, 3, "Parse a fixture rather than scraping prose."),
                L("02-errors", "Partial and hostile output", 3, 3, "Fail closed on a truncated document."),
            ], "Parser tests."),
            U("09-cpp-tools", "C++ tooling", 3, [
                L("01-cli", "A C++ command line utility", 3, 5, "Build a utility that emits a versioned JSON report."),
                L("02-tests", "Tests for the utility", 3, 3, "Cover bad input and an allowlist."),
            ], "CMake or clang++."),
            U("10-automation", "Test automation", 3, [
                L("01-layout", "Test layout", 3, 3, "Keep fast tests separate from privileged tests."),
                L("02-runner", "A local runner", 3, 3, "Return non-zero on failure."),
            ], "Python or CTest runner."),
            U("11-capstone", "Toolkit capstone", 4, [
                L("01-brief", "Capstone brief: scoped assessment toolkit", 4, 12, "Build a toolkit with tests and structured reports."),
            ], "Student toolkit."),
        ],
    },
    {
        "id": "CSE-16",
        "slug": "16-capstones",
        "title": "Integrated practical assessments",
        "prerequisites": ["CSE-03", "CSE-04", "CSE-07", "CSE-14"],
        "objective": "Complete unseen-style assessments that combine earlier packages. Briefs do not include walkthrough solutions.",
        "units": [
            U("01-network", "Network assessment", 4, [
                L("01-brief", "Assessment brief: isolated network", 4, 8, "Assess an isolated network and report findings."),
            ], "Student-provided isolated lab."),
            U("02-linux", "Linux assessment", 4, [
                L("01-brief", "Assessment brief: Linux host", 4, 8, "Assess an isolated Linux host configuration."),
            ], "Linux VM."),
            U("03-windows", "Windows assessment", 4, [
                L("01-brief", "Assessment brief: Windows host", 4, 8, "Assess an isolated Windows host configuration."),
            ], "Windows VM."),
            U("04-web", "Web and API assessment", 4, [
                L("01-brief", "Assessment brief: local web and API", 4, 10, "Assess a local application and write a disclosure-style report."),
            ], "Local app."),
            U("05-cloud", "Cloud assessment", 4, [
                L("01-brief", "Assessment brief: sandbox or containers", 4, 8, "Assess sandbox cloud configuration or local containers."),
            ], "Sandbox or local substitute."),
            U("06-ai", "AI agent assessment", 5, [
                L("01-brief", "Assessment brief: local agent", 5, 8, "Evaluate permissions of a local agent with synthetic secrets."),
            ], "Local agent."),
            U("07-binary", "Binary research", 5, [
                L("01-brief", "Assessment brief: toy binary", 5, 10, "Root-cause and patch a toy defect."),
            ], "Toy binary."),
            U("08-purple", "Integrated detection exercise", 5, [
                L("01-brief", "Assessment brief: detection exercise", 5, 10, "Pair a benign lab signal with a detection and a fix."),
            ], "Local telemetry."),
            U("09-portfolio", "Portfolio capstone", 5, [
                L("01-brief", "Portfolio brief", 5, 16, "Submit a scoped assessment portfolio with evidence and remediation."),
            ], "Across prior labs."),
        ],
    },
]

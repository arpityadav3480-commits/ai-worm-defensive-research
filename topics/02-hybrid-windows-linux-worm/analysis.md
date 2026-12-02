# Topic 2 — Hybrid Windows-Linux AI Worm  **[CONCEPTUAL]**

## 1. What is the threat?

A conceptual worm that can propagate across a **mixed estate** — Windows and Linux hosts on the same network — carrying an execution path for each OS and selecting the right one per target. The "AI" element fingerprints each host and chooses the Windows path or the Linux path (and which technique within it). Grounded in real multi-platform malware families (e.g. cross-platform botnets and Stuxnet's multi-mechanism spread).

## 2. Why "hybrid" is a distinct problem for defenders

- **Split telemetry.** Windows evidence lives in Sysmon/Security logs; Linux evidence in auditd/syslog. A worm crossing OS boundaries is easy to miss if the two are monitored separately.
- **Shared credentials.** Reused SSH keys, AD-joined Linux hosts, and service accounts let one OS's foothold unlock the other.
- **Common protocols.** SMB, SSH, and HTTP APIs exist on both; the worm leans on protocol-level reach, not OS-specific tricks.

## 3. Attack chain (specialising the shared loop)

| Stage | Windows path | Linux path | ATT&CK |
|---|---|---|---|
| Discovery | SMB/NetBIOS, AD lookups | SSH/known_hosts, ARP, service scan | T1046, T1018 |
| Target selection (AI) | Fingerprint OS, pick path | same | — |
| Access attempt | SMB + valid accounts / known CVE | SSH keys / valid accounts / service CVE | T1021.002, T1021.004, T1078 |
| Transfer self | Write to admin share (C$/ADMIN$) | scp/write to writable path | T1570, T1105 |
| Execute | Service/scheduled task | cron/systemd/shell | T1569, T1053, T1059 |

## 4. Attack vectors

- Reused/weak SSH keys and passwords across hosts.
- Exposed SMB with valid-account or unpatched-CVE access.
- AD-joined Linux (SSSD) sharing identities with Windows.
- Shared service accounts with logon rights on both OSes.

## 5. The "AI" angle, defensively

OS fingerprinting + path selection is still **discovery + credential use + remote exec**. Detection does not need to model the chooser — it needs to **correlate the same campaign across both telemetry sources**. The unique tell is one identity authenticating to *both* Windows (4624) and Linux (auditd/sshd) hosts in a tight propagation sequence.

## 6. Key observables → [iocs.md](iocs.md), [detection/](detection/)

- Same account used for SMB logon on Windows and SSH logon on Linux minutes apart.
- New service (Win) **and** new cron/systemd unit (Linux) created by a remote session in the same window.
- Lateral tool transfer over both admin shares and scp.

## 7. Grounding & sources

- Real analogues: **Stuxnet** (multi-mechanism spread) and **NotPetya** (credential-theft + SMB lateral movement across a flat estate).
- ATT&CK: [T1021.002 SMB](https://attack.mitre.org/techniques/T1021/002/), [T1021.004 SSH](https://attack.mitre.org/techniques/T1021/004/), [T1078](https://attack.mitre.org/techniques/T1078/), [T1570](https://attack.mitre.org/techniques/T1570/), [T1569](https://attack.mitre.org/techniques/T1569/), [T1053](https://attack.mitre.org/techniques/T1053/).
- Telemetry: Windows 4624/7045/4698 (Sysmon/Security) + Linux auditd/sshd. Full list in [../../docs/references.md](../../docs/references.md).
- **[CONCEPTUAL]**: cross-platform worms exist in the wild; the AI OS-fingerprint-and-choose layer is the hypothetical extension.

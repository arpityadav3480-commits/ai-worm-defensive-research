# References

Public sources grounding the conceptual analysis. Fill in as you cite them in each topic; replace placeholders with the exact URLs/documents you actually used in your video and report.

## Frameworks & standards

- MITRE ATT&CK — Enterprise matrix (attack.mitre.org). Tactics/techniques cited throughout.
- MITRE ATT&CK — Containers matrix (for Topic 1).
- CIS Benchmarks (Kubernetes, Windows, Linux) — hardening baselines referenced in mitigations.
- NIST SP 800-83 — Guide to Malware Incident Prevention and Handling.

## Real-world worms used as grounding (historical, public)

- Morris Worm (1988) — foundational self-propagation concepts.
- Stuxnet (2010) — multi-platform, targeted propagation, multiple spread mechanisms.
- WannaCry (2017) — EternalBlue / SMB (MS17-010) self-propagation.
- NotPetya (2017) — credential theft + SMB lateral movement at scale.
- Conficker (2008) — AD/account-targeting propagation, lockout side-effects.

## Detection tooling & rule formats

- Sigma (github.com/SigmaHQ/sigma) — generic signature format and existing worm/lateral-movement rules.
- YARA (virustotal.github.io/yara) — rule syntax and documentation.
- Sysmon (Microsoft Sysinternals) — Windows event sourcing for the Sigma rules.
- Kubernetes audit logging documentation — for Topic 1 detections.
- Linux auditd — for Topic 2 Linux-side detections.

## Topic-specific (add as used)

- Topic 1: container-escape CVE write-ups (e.g. runc / privileged-container research) — vendor advisories.
- Topic 3: SMB worming and Kerberos abuse write-ups — vendor threat reports.
- Topic 4: public CVE databases (NVD) and EPSS (Exploit Prediction Scoring System) — the real-world analogue of "vulnerability prioritisation."

> Citation style: list source title, author/vendor, year, and URL. Keep every claim in the report traceable to one of these — it is graded on research depth and accuracy.

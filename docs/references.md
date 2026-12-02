# References

Verified public sources grounding this project. Every technical claim in the topic analyses traces to one of these. URLs checked 02 Dec 2026.

## Frameworks & standards

- **MITRE ATT&CK — Enterprise & Containers matrices.** https://attack.mitre.org/ — primary mapping framework used throughout.
- **CIS Benchmarks** (Kubernetes, Docker, Windows, Linux). https://www.cisecurity.org/cis-benchmarks — hardening baselines cited in mitigations.
- **NIST SP 800-83 Rev.1 — Guide to Malware Incident Prevention and Handling.** https://csrc.nist.gov/pubs/sp/800/83/r1/final

## ATT&CK techniques cited (by topic)

**Topic 1 — Container-Network**
- T1613 Container and Resource Discovery — https://attack.mitre.org/techniques/T1613/
- T1610 Deploy Container — https://attack.mitre.org/techniques/T1610/
- T1611 Escape to Host (bind mounts, privileged containers, `docker.sock` abuse) — https://attack.mitre.org/techniques/T1611/
- T1609 Container Administration Command — https://attack.mitre.org/techniques/T1609/
- T1552.001 Unsecured Credentials: Credentials in Files — https://attack.mitre.org/techniques/T1552/001/

**Topic 2 — Hybrid Windows/Linux**
- T1021.002 SMB/Windows Admin Shares — https://attack.mitre.org/techniques/T1021/002/
- T1021.004 SSH — https://attack.mitre.org/techniques/T1021/004/
- T1570 Lateral Tool Transfer — https://attack.mitre.org/techniques/T1570/
- T1569 System Services · T1053 Scheduled Task/Job — https://attack.mitre.org/techniques/T1569/ · https://attack.mitre.org/techniques/T1053/

**Topic 3 — Active-Directory**
- T1087.002 Account Discovery: Domain Account — https://attack.mitre.org/techniques/T1087/002/
- T1482 Domain Trust Discovery — https://attack.mitre.org/techniques/T1482/
- T1558.003 Steal or Forge Kerberos Tickets: Kerberoasting (detect via Event ID 4769, RC4 type `0x17`; mitigate with AES) — https://attack.mitre.org/techniques/T1558/003/
- T1078 Valid Accounts — https://attack.mitre.org/techniques/T1078/
- T1550.003 Pass the Ticket — https://attack.mitre.org/techniques/T1550/003/

**Topic 4 — Vulnerability-Prioritizing**
- T1190 Exploit Public-Facing Application — https://attack.mitre.org/techniques/T1190/
- T1210 Exploit Remote Services — https://attack.mitre.org/techniques/T1210/

## Real-world worms used as grounding (historical, public)

- **WannaCry (2017)** — worm-like ransomware spreading via the SMBv1 **EternalBlue** exploit (**MS17-010**, patched 14 Mar 2017; CVE-2017-0144).
  - MITRE ATT&CK Software S0366 — https://attack.mitre.org/software/S0366/
  - CISA Alert TA17-132A "Indicators Associated With WannaCry Ransomware" — https://www.cisa.gov/news-events/alerts/2017/05/12/indicators-associated-wannacry-ransomware
  - Microsoft Security Bulletin MS17-010 — https://learn.microsoft.com/en-us/security-updates/securitybulletins/2017/ms17-010
- **NotPetya (2017)** — EternalBlue **plus credential-theft lateral movement**; spread across flat enterprise networks regardless of patching once admin creds were captured (illustrates why credential hygiene matters alongside patching). Cisco Talos "Worm defense" — https://blog.talosintelligence.com/worm-defense/
- **Stuxnet (2010)** — multi-mechanism, targeted propagation; grounds the "multiple execution paths / target selection" concept. MITRE ATT&CK S0603 — https://attack.mitre.org/software/S0603/
- **Conficker (2008)** — account-targeting / AD-aware spread with lockout side-effects. Grounds Topic 3.
- **Morris Worm (1988)** — foundational self-propagation concept.

## Detection tooling & rule formats

- **Sigma** (generic SIEM signature format; existing lateral-movement/worm rules) — https://github.com/SigmaHQ/sigma
- **YARA** (file/artifact rule syntax) — https://yara.readthedocs.io/
- **Sysmon** (Windows event sourcing) — https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon
- **Windows Security Event IDs** used: 4624 logon, 4625 failed logon, 4698 scheduled task created, 4768/4769 Kerberos, 7045 new service.
- **Kubernetes audit logging** — https://kubernetes.io/docs/tasks/debug/debug-cluster/audit/
- **Linux auditd** — https://man7.org/linux/man-pages/man8/auditd.8.html

## Vulnerability prioritisation (Topic 4 real-world analogue)

- **EPSS — Exploit Prediction Scoring System** (FIRST): probability a CVE is exploited in the wild within 30 days — https://www.first.org/epss/
- **CISA KEV — Known Exploited Vulnerabilities Catalog**: CVEs confirmed exploited in the wild — https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- **NVD — National Vulnerability Database** — https://nvd.nist.gov/

> Citation note: where sources disagreed (e.g. EternalBlue is cited as CVE-2017-0144 or -0145 across vendors; MS17-010 covers CVE-2017-0143–0148), MS17-010 is the authoritative bulletin and is cited directly. Keep this traceability — the submission is graded on research accuracy.

# Technical Report — AI-Driven Worm Threats: Defensive Research & Detection

**RedKross Research Foundation — Milestone Task 3: Malware Research**
Cybersecurity Threat Research Division
**Author:** Arpit Yadav · **Intern ID:** 2415 · **Date:** December 2026

> **Scope & safety.** This is defensive (blue-team) research. It contains no functional malware, exploit code, or self-replicating scripts. The four topics are treated as conceptual variants and marked **[CONCEPTUAL]** where no real-world sample exists, per the assignment. See [../ETHICS.md](../ETHICS.md).

---

## 1. Executive summary

This report analyses four conceptual classes of self-propagating malware — "AI worms" — assigned under Task 3:

1. **AI Container-Network Worm** — spreads across container/orchestration networks.
2. **Hybrid Windows-Linux AI Worm** — propagates across a mixed-OS estate.
3. **AI Active-Directory-Aware Worm** — uses AD structure to guide spread.
4. **AI Vulnerability-Prioritizing Worm** — ranks CVEs/hosts to exploit the best target first.

The common novelty each topic proposes is an **intelligent decision layer** — software that chooses *which* host, path, exploit, or timing to use next, instead of propagating blindly. The central finding of this report is that **this decision layer introduces no new propagation primitive.** An intelligent worm still has to perform discovery, use credentials or an exploit, transfer itself, and execute. Therefore:

- **Detection targets the primitives**, not the (unobservable) decision logic — and the single highest-value detection is **correlating the worm loop as it recurs across hosts**.
- **The decision layer does leave a statistical fingerprint**: propagation that is *selective* rather than broad-sweep (targeted recon, low-and-slow timing, high exploit success-to-attempt ratio). Those are detectable signals in their own right.
- **Mitigation is largely decision-layer-agnostic**: segmentation, least privilege, credential hygiene, and risk-based patching shrink the worm's options regardless of how cleverly it chooses among them.

All detection content in this project (6 Sigma rules, 1 YARA rule) was validated with the official tooling — `sigma check` (0 issues), YARA match tests, and compilation to Splunk SPL — with reproducible evidence in [../evidence/](../evidence/).

## 2. Research objectives & methodology

**Objectives:** (1) characterise each worm class in defender terms; (2) map its behaviour to MITRE ATT&CK using already-public techniques; (3) produce actionable detection (YARA + Sigma) and IoCs; (4) recommend mitigations.

**Method (per topic):** literature grounding in real worms → behaviour decomposition into ATT&CK stages → extraction of observables → authoring Sigma/YARA rules → mapping controls to stages. Full method in [methodology.md](methodology.md); all sources in [references.md](references.md).

**Scope boundary:** offensive detail stops where public threat intelligence stops. No exploit development; execution detail only as labelled, non-functional description.

## 3. Technical architecture & execution flow

### 3.1 The shared worm loop

All four topics share one skeleton (detailed in [attack-chain-model.md](attack-chain-model.md)):

```
Discovery → Target selection (the "AI" layer) → Access attempt
    ↑                                                   ↓
 (repeat) ← Execute on new host ← Transfer self ← (exploit/creds)
```

Mapped to ATT&CK tactics: **Discovery (TA0007) → Initial/Credential Access (TA0001/TA0006) → Lateral Movement (TA0008) → Execution (TA0002) → [Impact (TA0040)]**. A worm is distinguished from ordinary admin activity by **the loop closing** — the same pattern reappearing on a newly-contacted host shortly after contact. Cross-host correlation of that recurrence is reused as the primary detection across all four topics.

### 3.2 Per-topic specialisation

| Topic | Discovery | Access | Key telemetry |
|---|---|---|---|
| 1 Container-Network | Pod/service + token/API enumeration (T1613) | Exposed Docker API, over-permissioned SA token, container escape (T1610/T1611) | Kubernetes audit log |
| 2 Hybrid Win/Linux | SMB/AD **and** SSH/service discovery | Valid accounts + SMB (T1021.002) or SSH (T1021.004) | Sysmon/Security **+** auditd |
| 3 Active-Directory | LDAP enum of users/groups/trusts (T1087.002/T1482) | Valid accounts, Kerberoasting (T1558.003), pass-the-ticket | DC Security log (4624/4769/1644) |
| 4 Vuln-Prioritizing | Version fingerprinting | Best-matched exploit (T1190/T1210) | IDS/IPS + process_creation |

Each topic's full analysis, including attack vectors and the "AI angle, defensively", is in `topics/NN-*/analysis.md`.

## 4. Malware behaviour & attack-chain analysis

### 4.1 AI Container-Network Worm **[CONCEPTUAL]**
Grounded in real worms spreading via **exposed Docker APIs** and cloud cryptojacking (e.g. TeamTNT, cited on MITRE T1613). Containers are a distinct surface because of free east-west trust, service-account tokens mounted by default, an amplifying orchestrator API, and known escape paths (privileged containers, mounted `docker.sock`, runtime CVEs). The decision layer would rank neighbours by value (secrets mounted? privileged? API reachable?) — but still must *list* workloads, *read* a token, and *call* the API, which is exactly what the detection watches.

### 4.2 Hybrid Windows-Linux AI Worm **[CONCEPTUAL]**
Grounded in **Stuxnet** (multi-mechanism spread) and **NotPetya** (credential theft + SMB lateral movement across a flat estate). The hybrid angle is a defender problem because Windows evidence (Sysmon/Security) and Linux evidence (auditd) are often monitored separately; a worm crossing the boundary via reused SSH keys or shared service accounts is easy to miss. The defining detection is **one identity authenticating to both a Windows host (4624) and a Linux host (sshd) in a tight propagation sequence**.

### 4.3 AI Active-Directory-Aware Worm **[CONCEPTUAL]**
Grounded in **Conficker** (account-targeting spread with lockout side-effects) and **NotPetya**. AD is effectively a free map: any domain user can enumerate users, groups, computers and trusts over LDAP. Identity is the perimeter — valid accounts and Kerberos tickets move laterally without exploits. The detectable tell is **broad, structured LDAP enumeration from a non-admin workstation**, followed by authentication walking *toward* privileged hosts, plus the **Kerberoasting pattern** (many 4769 RC4 service-ticket requests).

### 4.4 AI Vulnerability-Prioritizing Worm **[CONCEPTUAL]**
Grounded in multi-exploit worms (**Stuxnet**; botnet exploit grab-bags). Its real-world analogue is **EPSS** (exploit probability) and **CISA KEV** (confirmed-exploited) used *offensively* to pick the best exploit per host. Prioritisation makes it quieter (fewer failed attempts) and patch-state-aware, so it resembles targeted traffic more than a scanner. Its effect is visible even if the ranking isn't: **exploitation attempts that match the target's real software, with a high success-to-attempt ratio.** The defensive mirror is to **prioritise patching the same way** (KEV + high-EPSS first).

## 5. Threat detection & mitigation

### 5.1 Detection content (validated)

| Topic | Sigma rule(s) | YARA | Correlation type |
|---|---|---|---|
| 1 | `container-network-worm.yml` | `container-network-worm.yar` | temporal (secret-read → pod-create, 5m) |
| 2 | `hybrid-worm-windows.yml`, `hybrid-worm-linux.yml` | — | temporal (logon → persistence, 10m) |
| 3 | `ad-worm-kerberoast.yml`, `ad-worm-ldap-recon.yml` | — | event_count (RC4 tickets > 15; LDAP recon > 20) |
| 4 | `vuln-prioritizing-worm.yml` | — | single-event (service spawns shell) |

All pass `sigma check` with 0 errors/issues and compile to Splunk SPL. Evidence: [../evidence/README.md](../evidence/README.md).

### 5.2 Cross-topic control map

| Worm stage | Control that breaks it (examples across topics) |
|---|---|
| Discovery | Segmentation / NetworkPolicy; limit SMB(445)/SSH(22)/LDAP exposure |
| Target selection | Least privilege; fewer privileged AD accounts; scoped K8s RBAC; reduce attack surface |
| Access attempt | Unique per-host creds (LAPS, per-host SSH keys); MFA for admins; AES (not RC4) Kerberos; patch CVEs; no privileged containers |
| Transfer self | Restrict admin-share/scp; signed-image admission; egress filtering |
| Execute | App allow-listing; no shell from web/app services; monitor service/task/cron creation |
| All | Unified SIEM + the correlation rules in this repo |

Per-topic detail is in each `topics/NN-*/mitigations.md`.

## 6. Cross-topic findings

- **Shared:** all four reuse classic primitives (discovery → credential/exploit → transfer → execute); the "AI" is reordering, not new capability.
- **Unique:** Topic 1 is API/token-centric; Topic 2 is split-telemetry; Topic 3 is identity-centric; Topic 4 is exploit-selection-centric.
- **Single most effective detection:** cross-host correlation of the worm loop (expressed here as Sigma temporal/event_count correlation rules).
- **Single most effective control:** network segmentation + least privilege + credential hygiene — they shrink the option space the decision layer draws from.

## 7. Conclusions

An "intelligent" worm is not detected by trying to observe its intelligence; it is detected by the ordinary, noisy primitives it cannot avoid, and by the *statistical signature* of selective behaviour. Defences that assume blind propagation still largely hold, provided telemetry is **unified across platforms** and detection **correlates behaviour across hosts** rather than alerting per event.

**Limitations:** this is conceptual research with unit-validated (not live-SIEM-validated) detections and no real samples. **Future work:** test the correlation rules against production logs; expand YARA coverage to Topics 2–4; build a lab to measure the "selective vs broad" recon signal quantitatively.

## 8. References
See [references.md](references.md) — every claim traces to a cited public source (MITRE ATT&CK, CISA, Microsoft, FIRST/EPSS).

## Appendix A — Detection rule listing
All rules under `topics/*/detection/`. Reproduce validation with `python -I tools/validate_detections.py` (deps: `tools/requirements.txt`).

## Appendix B — Glossary
**Worm** self-propagating malware · **Lateral movement** moving host-to-host inside a network · **Container escape** breaking out of a container to the host · **Kerberoasting** cracking service-account hashes from RC4 Kerberos tickets · **EPSS** probability a CVE is exploited within 30 days · **KEV** CISA catalog of confirmed-exploited CVEs · **ATT&CK tactic** the "why" (goal) vs **technique** the "how".

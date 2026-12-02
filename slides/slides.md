---
marp: true
title: AI-Driven Worm Threats — Defensive Research & Detection
author: Arpit Yadav (Intern 2415)
paginate: true
theme: default
---

<!--
RedKross Task 3 presentation slides.
Render to PDF/PPTX with Marp:  https://marp.app
  marp slides/slides.md --pdf
  marp slides/slides.md --pptx
Or open in VS Code with the "Marp for VS Code" extension.
-->

# AI-Driven Worm Threats
## Defensive Research & Detection

**Arpit Yadav — Intern 2415**
RedKross Research Foundation · Task 3: Malware Research
Cybersecurity Threat Research Division

*Defensive / blue-team research — no functional malware*

---

# Scope & ethics

- Four **conceptual** "AI worm" classes — treated as hypothetical, marked `[CONCEPTUAL]`
- **No** functional malware, exploit code, or self-replicating scripts
- Grounded in **public** threat intel: WannaCry, NotPetya, Stuxnet, Conficker
- Deliverables: analysis · IoCs · **validated** YARA/Sigma detection · mitigations

> Everything here helps a **defender**, not an attacker.

---

# The four topics

| # | Topic | Propagation surface |
|---|-------|---------------------|
| 1 | AI Container-Network Worm | Docker / Kubernetes east-west |
| 2 | Hybrid Windows-Linux Worm | Mixed-OS estate |
| 3 | AI Active-Directory-Aware Worm | Windows domain / AD trusts |
| 4 | AI Vulnerability-Prioritizing Worm | Any net, by ranking CVEs |

Common thread: an **intelligent decision layer** choosing *what to attack next*.

---

# Core idea: "AI" = a decision layer

A classic worm propagates **blindly**. The conceptual threat adds a step:

```
Discovery → [ Target selection ] → Access → Transfer → Execute → repeat
                  ↑ the "AI"
```

**Key finding:** the decision layer adds **no new primitive**.
It still must discover, use creds/exploit, copy itself, and execute.

➡️ So we detect the **primitives** + the **fingerprint of selective behaviour**.

---

# The worm loop (what we detect)

```
   Discovery ─► Target selection ─► Access attempt
      ▲                                  │
      │                                  ▼
   Execute ◄── Transfer self ◄── (exploit / creds)
      │
      └──────────── repeat on new host
```

A worm ≠ admin activity because **the loop closes**: the same pattern
reappears on a *newly-contacted* host. **Cross-host correlation = top signal.**

---

# Topic 1 — Container-Network Worm

- **Surface:** free east-west trust, SA tokens mounted by default, orchestrator API as amplifier, escape paths (`docker.sock`, privileged, runtime CVEs)
- **ATT&CK:** T1613 discovery → T1610 deploy container → T1611 escape to host
- **Detect:** SA reads **secrets** then **creates a pod** within 5 min (Sigma *temporal* correlation on K8s audit log)
- **Stop:** default-deny NetworkPolicy · restricted Pod Security · scoped RBAC

---

# Topic 2 — Hybrid Windows-Linux Worm

- **Surface:** split telemetry (Sysmon vs auditd) + shared credentials/keys
- **Grounded in:** Stuxnet, NotPetya (creds + SMB lateral movement)
- **Detect:** logon → persistence on **each** OS; the tell = **one identity on both** Windows (4624) and Linux (sshd) in a tight sequence
- **Stop:** unique per-host creds (LAPS, per-host SSH keys) · segment 445/22 · **unify SIEM**

---

# Topic 3 — Active-Directory-Aware Worm

- **Surface:** AD is a free map (LDAP); identity is the perimeter; trusts chain reach
- **ATT&CK:** T1087.002 / T1482 recon → **T1558.003 Kerberoasting** → T1078
- **Detect:** bulk LDAP recon from a workstation · **4769 RC4 ticket** bursts (> 15 / 10 min)
- **Stop:** tiered admin · gMSA + **disable RC4 (use AES)** · remove unconstrained delegation · MFA

---

# Topic 4 — Vulnerability-Prioritizing Worm

- **Idea:** rank CVEs per host → fire the **best-matched** exploit first → quieter, patch-aware
- **Real analogue:** EPSS (exploit probability) + CISA KEV — used *offensively*
- **Detect:** exploits that **match the host's real software** · high success-to-attempt ratio · web/app process **spawns a shell**
- **Stop:** **beat ranking with ranking** — patch KEV / high-EPSS first · WAF/virtual patching · EDR

---

# Detection demo — validated, not just written

Temporal correlation → real **Splunk SPL** (container worm loop):

```spl
| multisearch
  [ search ...secrets...   | eval event_type="reads_secrets" ]
  [ search ...create pods... | eval event_type="creates_pod" ]
| bin _time span=5m
| stats dc(event_type) as event_type_count by _time user.username
| search event_type_count >= 2
```

✔ `sigma check`: **0 errors / 0 issues** ✔ YARA match-tested ✔ all compile to SPL
Reproducible: `python -I tools/validate_detections.py`

---

# Cross-topic findings

- **Shared:** all reuse classic primitives — the "AI" only **reorders** them
- **Unique:** T1 token/API · T2 split-telemetry · T3 identity · T4 exploit-selection
- **Best detection:** cross-host correlation of the worm loop
- **Best control:** segmentation + least privilege + credential hygiene

---

# Conclusion

- You don't detect the "intelligence" — you detect the **noisy primitives it can't avoid**
- Plus the **statistical signature** of selective propagation
- Requirements: **unified cross-platform telemetry** + **cross-host correlation**
- Defences assuming blind worms largely still hold — if telemetry is joined up

**Limitations:** conceptual, unit-validated (not live-SIEM), no real samples.

---

# References & thanks

- MITRE ATT&CK (Enterprise + Containers) · CISA TA17-132A / KEV · Microsoft MS17-010 · FIRST EPSS
- Full list: `docs/references.md` · Evidence: `evidence/README.md`

**Arpit Yadav — Intern 2415**
*All research conducted ethically, in authorised/isolated contexts, for defence.*

Thank you.

# AI-Driven Worm Threats — Defensive Research & Detection

**RedKross Research Foundation — Milestone Task 3: Malware Research**
**Cybersecurity Threat Research Division**
Arpit Yadav, Intern ID 2415

A **defensive threat-research** project covering four conceptual "AI worm" classes. The goal is not to build malware — it is to understand how these self-propagating threats are *described in public threat intelligence*, map their behaviour to the MITRE ATT&CK framework, and produce **detection rules, indicators of compromise (IoCs), and mitigations** a defender can actually use.

> **Scope & safety.** This repository contains **no functional malware, no exploit code, and no self-replicating scripts.** Every topic is treated as a *conceptual / hypothetical variant*, as the assignment requires. Illustrative logic is written as clearly-labelled, non-functional pseudocode only. See [ETHICS.md](ETHICS.md).

## Assigned topics

| # | Topic | Propagation surface it concerns |
|---|---|---|
| 1 | [AI Container-Network Worm](topics/01-ai-container-network-worm/) | Container / orchestration east-west networks (Docker, Kubernetes) |
| 2 | [Hybrid Windows-Linux AI Worm](topics/02-hybrid-windows-linux-worm/) | Cross-platform estates sharing one network |
| 3 | [AI Active-Directory-Aware Worm](topics/03-ai-active-directory-worm/) | Windows domains / AD trust relationships |
| 4 | [AI Vulnerability-Prioritizing Worm](topics/04-ai-vulnerability-prioritizing-worm/) | Any network, by ranking which hosts/CVEs to try first |

The common thread — the "AI" angle — is **decision-making about propagation** (which host, which path, which exploit, when to stay quiet). This project analyses that decision layer defensively: if a worm chooses targets intelligently, what observable signals does that choice leave behind, and how do we detect them?

## What "AI worm" means here

A classical worm propagates blindly (scan a range, try one exploit, repeat). The conceptual threat these topics describe adds a **selection/decision step** before each propagation attempt — prioritising targets, adapting timing, or choosing among known techniques. For a defender the important point is that *intelligent selection still relies on the same underlying primitives* — network discovery, credential use, remote execution — so the detection strategy centres on those primitives and on the **anomalous reconnaissance patterns** that a decision layer produces.

## Repository architecture

```
task 3/
├── README.md                  ← this file: overview + architecture
├── ETHICS.md                  ← scope, safe-research statement, what is excluded
├── docs/
│   ├── methodology.md         ← research objectives & methodology
│   ├── attack-chain-model.md  ← shared kill-chain / ATT&CK model for all 4 topics
│   ├── references.md          ← cited public sources
│   ├── technical-report.md    ← Deliverable 3: the comprehensive report
│   └── video-script.md        ← Deliverable 2: 3–5 min walkthrough talking track
├── topics/
│   └── NN-<topic>/
│       ├── analysis.md        ← conceptual behaviour, attack vectors, ATT&CK map
│       ├── iocs.md            ← indicators of compromise (conceptual, behaviour-based)
│       ├── mitigations.md     ← defensive controls & hardening
│       └── detection/
│           ├── <topic>.yar    ← YARA rule(s)
│           └── <topic>.yml    ← Sigma rule(s)
└── slides/                    ← presentation slides (Deliverable 3)
```

## Deliverables checklist (submission tracker columns)

- [x] **Column F — GitHub repo:** this repository (public)
- [x] **Column G — Video walkthrough (4:53):** [Watch on Google Drive](https://drive.google.com/file/d/1q45MSTxxnBFAGjO39_5qJBCvpm8JgDrV/view?usp=sharing)
- [x] **Column H — Technical documentation:** [docs/technical-report.md](docs/technical-report.md) + slides ([PDF](slides/slides.pdf) · [PPTX](slides/slides.pptx) · [Marp source](slides/slides.md))

Submit against **Intern ID 2415** only. Deadline referenced: **05/12/2026, 11:00 PM IST** (final time to be confirmed by the Technical Review Team).

## How each topic is structured

Every topic folder answers the same five defensive questions:

1. **What is the conceptual threat?** — plain description, marked hypothetical where no real sample exists.
2. **How would it move? (attack chain)** — mapped to MITRE ATT&CK tactics/techniques, grounded in *already-public* real-world worms (Morris, Stuxnet, WannaCry/EternalBlue, NotPetya, SMB worming, container-escape research).
3. **What would we see? (IoCs)** — behaviour-based indicators, not sample hashes of malware that does not exist.
4. **How do we detect it?** — YARA (file/artifact traits) and Sigma (log/telemetry behaviour) rules.
5. **How do we stop it? (mitigations)** — segmentation, least privilege, patching, monitoring controls.

## Status

| Topic | Analysis | IoCs | Detection rules | Mitigations |
|---|---|---|---|---|
| 1 Container-Network | final (cited) | final | **validated** | final |
| 2 Hybrid Win/Linux | final (cited) | final | **validated** | final |
| 3 Active-Directory | final (cited) | final | **validated** | final |
| 4 Vuln-Prioritizing | final (cited) | final | **validated** | final |

_Each cell moves to **scaffolded → draft → reviewed → final** as work progresses._
_Session 2 (02 Dec): analyses grounded with verified citations._
_Session 3 (02 Dec): all detection rules pass `sigma check` (0 issues), YARA match-tested, and compile to Splunk SPL — reproducible via [evidence/](evidence/)._
_Session 4–6 (02–05 Dec): technical report, slide deck and video walkthrough completed; final submission 05 Dec 2026._

## Detection validation

All Sigma/YARA rules are validated and the evidence is committed — run `python -I tools/validate_detections.py` (deps in [tools/requirements.txt](tools/requirements.txt)) and see [evidence/README.md](evidence/README.md). Temporal "A→B within N min" and "count > N" rules use modern Sigma **correlation** syntax.

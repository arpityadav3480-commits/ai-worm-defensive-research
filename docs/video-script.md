# Video Walkthrough Script (Deliverable 2) — 3 to 5 minutes

Target: 3–5 min. Platform: YouTube (Unlisted) / Loom / Google Drive, set so reviewers can access it. Speak in your own words — the review team expects you to explain the research personally.

## Suggested timing

| Time | Section | What to say / show |
|---|---|---|
| 0:00–0:25 | **Intro** | "I'm Arpit Yadav, Intern 2415. Task 3 — four AI-worm topics. This is defensive research: no malware, just threat analysis and detection." Show the repo README. |
| 0:25–0:55 | **The core idea** | Explain that an "AI worm" adds a *decision layer* (which host, which exploit, when) on top of classic worm primitives. Show the worm-loop diagram. |
| 0:55–1:45 | **Topic 1 + 2** | Container-Network worm (Docker/K8s east-west, container-escape, K8s audit logs) and Hybrid Win/Linux worm (two execution paths, detect both Sysmon + auditd). Show one ATT&CK mapping. |
| 1:45–2:35 | **Topic 3 + 4** | AD-aware worm (LDAP enum, valid accounts/Kerberos, 4768/4769) and Vuln-Prioritizing worm (ranks CVEs like EPSS; signal = targeted exploitation matching real host software). |
| 2:35–3:40 | **Detection demo** | Walk through one YARA rule and one Sigma rule on screen. Explain what log line / artifact each catches. This is the highest-value part — slow down here. |
| 3:40–4:20 | **Mitigations** | Segmentation, least privilege, patching, cross-host correlation. One "stage → control" table. |
| 4:20–4:45 | **Close** | Key finding + ethics statement: all conceptual, grounded in public intel (WannaCry, NotPetya, Stuxnet). Thank reviewers. |

## Recording tips

- Screen-record the repo + one Sigma rule + one ATT&CK table; keep face-cam optional.
- State the ethics/scope line out loud — reviewers check for it.
- Keep under 5:00. If over, cut the Topic 1/2 detail and keep the detection demo.

## Checklist before upload

- [ ] Link permission set to "anyone with the link can view"
- [ ] Audio is clear; screen text is readable at 1080p
- [ ] Link pasted into **Column G** against Intern ID 2415

# Task 3 — Session Plan to Deadline (05 Dec 2026, 11:00 PM IST)

Today: 02 Dec. Three working days. Six focused sessions + buffer. Each session is sized to finish in one sitting. **(You)** = work only you can do (your words, your lab, your accounts); **(with Claude)** = we do it together.

Legend: ☐ to do · ◐ in progress · ☑ done

---

## Session 1 — Scaffold & git  ☑ DONE (02 Dec)
- ☑ Repo scaffolded (26 files): README, ETHICS, docs, 4 topics with analysis/IoCs/mitigations/detection
- ☑ `git init` + first commit on `main`

## Session 2 — Finalise the research (02 Dec eve / 03 Dec AM) · (with Claude)
Goal: all four `analysis.md` final and citation-backed; you can explain each in your own words.
- ☐ Read all 4 `analysis.md`; tighten anything you don't fully understand
- ☐ Add real citations to `docs/references.md` (ATT&CK pages, vendor write-ups, KEV/EPSS, CVE advisories)
- ☐ Confirm each `[CONCEPTUAL]` label is honest and each grounding worm (WannaCry/NotPetya/Stuxnet/Conficker) is cited
- ☐ Commit: `Finalise topic analysis + references`

## Session 3 — Detection validation + evidence  ☑ DONE (02 Dec) · (with Claude)
Goal: prove the Sigma/YARA rules are valid and usable, like the VM evidence in Task 2.
- ☑ Created `evidence/` with fixtures + output + README
- ☑ Converted temporal/count rules to modern Sigma **correlation** syntax
- ☑ `sigma check` on all 6 rules → 0 errors, 0 issues
- ☑ YARA rule match-tested (benign → clean, test artifact → match)
- ☑ `sigma convert -t splunk` → all 6 compile to real SPL
- ☑ Reproducible harness `tools/validate_detections.py` (deps in `tools/requirements.txt`)
- ☑ Committed
- ☐ **(Optional, you)** run the rules against real logs from a lab SIEM if you have one — raises realism further

## Session 4 — Technical report + slides  ☑ DONE (02 Dec) · (with Claude)
Goal: Deliverable 3 done.
- ☑ Expanded `docs/technical-report.md` into full prose (8 sections + 2 appendices)
- ☑ Built `slides/slides.md` (13-slide Marp deck) + render guide
- ☑ Committed
- ☐ **(You)** read the report once; export slides to PDF/PPTX for the video (Marp CLI or VS Code extension)

## Session 5 — Video  ☑ DONE (05 Dec) · (You, Claude preps)
Goal: Deliverable 2 recorded & uploaded.
- ☑ Rehearse from `docs/video-script.md` (3–5 min, your voice)
- ☑ Screen-record: README → worm loop → one ATT&CK table → one Sigma + one YARA rule → mitigations → ethics line
- ☑ Upload (YouTube Unlisted / Loom / Drive), set link to "anyone with link can view"

## Session 6 — Publish & submit  ☑ DONE (05 Dec) · (You, Claude assists)
Goal: everything public and in the tracker.
- ☑ Create public GitHub repo under `arpityadav3480-commits`; push `main`
- ☑ Final README pass: paste video link, confirm all links work
- ☑ Submit against **Intern ID 2415 only**: repo→Col F, video→Col G, report/docs→Col H
- ☑ Commit + tag: `Final submission`

## Buffer — 05 Dec daytime
- ☑ Re-check every link opens in an incognito window (reviewers must access)
- ☑ Confirm no functional malware / secrets committed (`git log`, `git ls-files`)

---

### Critical-path order (if time gets tight)
1. Analysis + references (Session 2) — the report and video depend on it
2. Report + slides (Session 4) — Column H
3. Video (Session 5) — Column G
4. Publish + submit (Session 6) — nothing counts until links are live and in the tracker

Detection evidence (Session 3) raises the grade but the submission is valid without it — do it if time allows, skip last.

# Ethics, Scope & Safe-Research Statement

This repository is submitted for the RedKross Research Foundation Malware Research Internship (Milestone Task 3) by Arpit Yadav, Intern ID 2415. It is a **defensive / blue-team** research project.

## What this repository contains

- Conceptual analysis of how four classes of self-propagating malware ("AI worms") are described in **public threat intelligence**.
- MITRE ATT&CK mappings grounded in **already-documented, real-world** worms and techniques.
- **Detection content** — YARA and Sigma rules, indicators of compromise.
- **Defensive guidance** — mitigations, hardening, monitoring recommendations.

## What this repository does NOT contain — by design

- ❌ No functional malware or worm.
- ❌ No exploit code or weaponised proof-of-concept.
- ❌ No self-replicating, self-spreading, or propagation scripts — not even "safe demos."
- ❌ No real credentials, no live C2 infrastructure, no unsafe samples.

Where an execution mechanism has to be described, it is written as **non-functional pseudocode, clearly labelled**, and kept at the level of detail already available in public vendor write-ups. The purpose is always to explain *what a defender would observe*, never to provide a build recipe.

## Conceptual-variant labelling

The four assigned topics are forward-looking threat *concepts*. Where no real-world sample exists for a given variant, it is explicitly marked **[CONCEPTUAL]** in the analysis, as the assignment instructs: _"Clearly identify conceptual or hypothetical malware variants where real-world evidence is unavailable."_

## Research conduct

All research is conducted from public sources and within authorised, isolated environments. No live systems were attacked and no malware was executed to produce this material.

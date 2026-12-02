# Research Objectives & Methodology

## Objectives

1. Characterise four conceptual "AI worm" classes in **defender terms** — what they would do, not how to build them.
2. For each, map the propagation behaviour to the **MITRE ATT&CK** framework using already-public techniques.
3. Produce **actionable detection** (YARA + Sigma) and **indicators of compromise**.
4. Recommend **mitigations** that reduce the blast radius of self-propagating malware regardless of the "AI" decision layer.

## Scope boundary

Offensive detail stops at the point where public threat intelligence stops. No exploit development, no functional malware. See [../ETHICS.md](../ETHICS.md).

## Method

For each topic:

1. **Literature grounding** — identify the *real* worms and techniques that the conceptual variant extends (e.g. EternalBlue/SMB worming for AD-aware propagation, container-escape CVEs for container-network propagation). Cite them in [references.md](references.md).
2. **Behaviour decomposition** — break the conceptual kill chain into ATT&CK tactics: Reconnaissance → Initial Access → Execution → Discovery → Lateral Movement → (Impact).
3. **Observable extraction** — for each behaviour, ask "what log line, network flow, or file artifact would a defender see?" Those become IoCs.
4. **Rule authoring** — encode the strongest observables as Sigma (log/EDR) and YARA (file/artifact) rules.
5. **Control mapping** — list the preventive/detective controls that break each stage.

## The "AI" decision layer — how we treat it defensively

An intelligent selection step (target ranking, timing, technique choice) does not invent new propagation primitives — it reorders existing ones. So detection focuses on the **primitives** (discovery, credential use, remote execution) and on the **statistical fingerprint** of selective behaviour (e.g. reconnaissance that is unusually targeted rather than broad-sweep). This is called out per topic.

## Tools referenced (analysis only)

MITRE ATT&CK Navigator, Sigma (sigmahq), YARA, and standard log sources (Sysmon, Windows Security/4624/4688, Zeek/network flow, Kubernetes audit logs, auditd). No offensive tooling is used.

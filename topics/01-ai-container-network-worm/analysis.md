# Topic 1 — AI Container-Network Worm  **[CONCEPTUAL]**

## 1. What is the threat?

A conceptual worm that spreads **between containers and across a container-orchestration network** (Docker hosts, Kubernetes clusters). The "AI" element is a decision layer that selects *which* neighbouring workload to move to next — for example preferring pods with mounted secrets, exposed service accounts, or reachable orchestrator APIs — rather than scanning blindly. No known in-the-wild sample implements the full concept; it is modelled here by extending real container-escape and cryptojacking-worm research (e.g. worms that spread via exposed Docker APIs).

## 2. Why containers are a distinct surface

- **East-west trust.** Pods in a namespace often reach each other freely; network policy is frequently absent.
- **Credentials on disk.** Service-account tokens are mounted into pods by default (`/var/run/secrets/kubernetes.io/serviceaccount/`).
- **The orchestrator is an amplifier.** Reaching the Kubernetes API with a usable token can let the threat schedule workloads cluster-wide — one decision, many hosts.
- **Escape paths exist.** Privileged containers, mounted Docker sockets (`/var/run/docker.sock`), and known runtime CVEs can cross the container boundary to the node.

## 3. Attack chain (specialising the shared loop)

| Stage | What it looks like here | ATT&CK |
|---|---|---|
| Discovery | Enumerate reachable pods/services, read mounted SA token, query the API server / Docker socket | T1046, T1613 Container & Resource Discovery |
| Target selection (AI) | Rank neighbours by value (secrets mounted? privileged? API reachable?) | — (decision layer) |
| Access attempt | Use exposed Docker API / over-permissioned SA token / container-escape CVE | T1610 Deploy Container, T1611 Escape to Host, T1190 |
| Transfer self | Pull/stage payload image or write into target pod | T1105, T1570 |
| Execute | Launch new container / exec into pod | T1609 Container Admin Command, T1059 |
| Impact (optional) | Resource hijacking, secret exfiltration | T1496, T1552.001 |

## 4. Attack vectors (entry points)

- Exposed Docker daemon API (2375/2376) without TLS/auth.
- Over-permissioned Kubernetes service accounts (can create pods / read secrets).
- Privileged or `hostPath`/`docker.sock`-mounting containers.
- Unpatched runtime CVEs enabling escape to the node.

## 5. The "AI" angle, defensively

Intelligent neighbour-ranking does **not** add a new primitive — it still must *list* workloads, *read* a token, and *call* the API or *exec*. So detection targets those API calls and token uses, plus the statistical tell of **selective** enumeration (querying secrets/RBAC before moving) rather than broad scanning.

## 6. Key observables → see [iocs.md](iocs.md) and [detection/](detection/)

- Service-account token read followed quickly by API calls from a *workload* identity.
- Pod creation initiated by a pod (not a human/CI identity).
- Container process accessing `/var/run/docker.sock`.
- New outbound image pulls from pods that never pulled before.

## 7. Grounding & sources

- Real analogues: worms spreading via **exposed Docker APIs** and cloud cryptojacking campaigns (e.g. TeamTNT, cited on MITRE T1613).
- ATT&CK: [T1613](https://attack.mitre.org/techniques/T1613/), [T1610](https://attack.mitre.org/techniques/T1610/), [T1611](https://attack.mitre.org/techniques/T1611/) (bind mount / privileged / `docker.sock` escape), [T1609](https://attack.mitre.org/techniques/T1609/), [T1552.001](https://attack.mitre.org/techniques/T1552/001/).
- Hardening baselines: CIS Kubernetes & Docker Benchmarks. Full list in [../../docs/references.md](../../docs/references.md).
- **[CONCEPTUAL]**: no known sample implements AI-driven neighbour ranking; the propagation primitives are real and public.

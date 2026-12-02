# Topic 1 — Mitigations & Defensive Controls

Mapped to the stage each control breaks. Baselines: CIS Kubernetes / Docker Benchmarks, MITRE ATT&CK Containers mitigations.

| Stage broken | Control | Notes |
|---|---|---|
| Discovery | Kubernetes **NetworkPolicy** default-deny east-west | Stops pods freely reaching each other; forces explicit allow-lists |
| Target selection | **Least-privilege RBAC**; no wildcard `secrets`/`pods` verbs on workload SAs | Removes the high-value neighbours the decision layer looks for |
| Access attempt | Disable Docker socket mounts; **no privileged containers**; Pod Security Admission (restricted) | Closes escape-to-host paths |
| Access attempt | `automountServiceAccountToken: false` where not needed | A worm can't use a token that isn't mounted |
| Access attempt | Patch runtime CVEs (runc/containerd); admission control on images | Removes known escape exploits |
| Transfer self | Private registry allow-list; image signing (cosign) + admission policy | Blocks pulling attacker-staged images |
| Execute | Read-only root filesystem; drop Linux capabilities; seccomp | Limits in-container execution |
| All stages | Audit logging on + shipped to SIEM; the detection rules in [detection/](detection/) | Detection backstop when prevention is imperfect |

## Prioritised top 5

1. **Default-deny NetworkPolicy** — single biggest reduction in east-west spread.
2. **Restricted Pod Security Admission** — no privileged pods, no host mounts.
3. **Scoped RBAC + no unnecessary token automount** — removes credential fuel.
4. **Signed-image admission from an allow-listed registry** — blocks payload transfer.
5. **Kubernetes audit logging to SIEM** with the Sigma rule in this folder.

# Shared Attack-Chain / Kill-Chain Model

All four topics are worms, so they share a common skeleton. Each topic's `analysis.md` specialises this model. Stages are mapped to **MITRE ATT&CK** tactics.

## The worm loop

```
          ┌──────────────────────────────────────────────┐
          ▼                                              │
  [1] Discovery ──► [2] Target selection ──► [3] Access attempt
   (find hosts)      (the "AI" decision)      (exploit / creds)
                                                   │
                                                   ▼
  [6] Impact  ◄──  [5] Execute on new host  ◄── [4] Transfer self
  (optional)        (run payload)                (copy to target)
          │                                              │
          └──────────────────────────────────────────────┘
                         (repeat from new host)
```

## ATT&CK mapping of the generic loop

| Stage | ATT&CK Tactic | Representative Techniques (public) | Primary defender signal |
|---|---|---|---|
| 1 Discovery | Discovery (TA0007) | T1046 Network Service Discovery, T1018 Remote System Discovery, T1083 File/Directory Discovery | Bursty scanning, enumeration from an unusual host |
| 2 Target selection | *(the AI layer — no new primitive)* | — | *Selective* (not broad) recon; low-and-slow timing |
| 3 Access attempt | Initial Access (TA0001) / Credential Access (TA0006) | T1190 Exploit Public-Facing App, T1210 Exploit Remote Services, T1078 Valid Accounts | Exploit signatures, auth spikes, 4625/4624 anomalies |
| 4 Transfer self | Lateral Movement (TA0008) | T1570 Lateral Tool Transfer, T1105 Ingress Tool Transfer | New executable written over SMB/share/API |
| 5 Execute | Execution (TA0002) | T1569 System Services, T1053 Scheduled Task, T1059 Command/Scripting | New service/task, suspicious child process |
| 6 Impact | Impact (TA0040) | T1486 Data Encrypted, T1496 Resource Hijacking | Mass file change, CPU/network spikes |

## Why this model helps detection

A worm is distinguished from ordinary admin activity by the **loop closing**: the same behaviour pattern reappearing on a *newly-contacted* host shortly after that host was contacted. Cross-host correlation of stages 1→5 is the single highest-value detection and is reused across all four topics.

## Per-topic specialisation (summary)

| Topic | Where it specialises the model |
|---|---|
| 1 Container-Network | Stage 1 = container/service-mesh discovery; Stage 3 = container-escape / exposed orchestrator API; signals in K8s audit logs |
| 2 Hybrid Win/Linux | Carries two execution paths; detection must cover both Sysmon (Win) and auditd (Linux) for the *same* campaign |
| 3 Active-Directory | Stage 1 = LDAP/AD enumeration; Stage 3 = valid accounts / Kerberos; signals in 4768/4769/4624 and LDAP query logs |
| 4 Vuln-Prioritizing | Stage 2 is the whole point: ranks CVEs/hosts; signal is *targeted* exploitation that matches the host's real software |

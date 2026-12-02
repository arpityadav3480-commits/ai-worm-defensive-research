# Topic 2 — Mitigations & Defensive Controls

| Stage broken | Control | Notes |
|---|---|---|
| Discovery | Network segmentation; host firewalls limiting SMB(445)/SSH(22) to admin jump hosts | Shrinks reachable target set on both OSes |
| Target selection | Unique credentials/keys per host; no shared local admin / no reused SSH keys | Breaks the credential bridge between Windows and Linux |
| Access attempt | SMB signing + disable SMBv1; key-only SSH with per-host keys; MFA on jump hosts | Closes the common lateral protocols |
| Access attempt | LAPS for Windows local admin; patch remote-service CVEs on both OSes | Removes valid-account and exploit paths |
| Transfer self | Block/alert on admin-share writes; restrict scp to approved flows | Stops self-copy |
| Execute | Restrict service/task creation; monitor cron/systemd changes | Detects/limits persistence |
| All | **Unify Windows + Linux telemetry in one SIEM** and run the cross-OS correlation rule | The single most important control for a hybrid worm |

## Prioritised top 5

1. **Unique per-host credentials/keys (LAPS + per-host SSH keys)** — kills cross-OS credential reuse.
2. **Segmentation limiting 445/22 to jump hosts** — reduces reachability.
3. **SMB signing + disable SMBv1; key-only SSH.**
4. **Unified SIEM correlation** of 4624 ↔ sshd across OSes.
5. **Patch remote-service CVEs** on both platforms.

# Topic 2 — Indicators of Compromise (conceptual, behaviour-based)

## Windows (Sysmon / Security)

- 4624 Type 3 (network logon) from the same source to many hosts in sequence.
- New service (7045) or scheduled task (4698) created shortly after a remote logon.
- File write to `\\*\C$` or `\\*\ADMIN$` followed by remote execution.
- Sysmon Event 1 (process create) of a newly-transferred binary with no known publisher.

## Linux (auditd / syslog / sshd)

- `sshd` accepted-key logins from the same source across many hosts in a short window.
- New `cron` entry, `systemd` unit, or `execve` of a freshly-written file in a world/temp-writable path.
- `scp`/`sftp` inbound of an executable immediately before its execution.

## Cross-OS correlation (the defining signal)

- **One identity authenticating to both a Windows host (4624) and a Linux host (sshd accepted) within minutes**, each followed by persistence creation.
- The worm loop closing across OS boundaries: Win→Linux→Win propagation chain.

## Credential reuse indicators

- The same SSH key fingerprint accepted on many hosts.
- A service account logging on interactively/over-network to hosts it never touched before.

> Test these against sample Sysmon + auditd logs; record which event IDs fired in your evidence.

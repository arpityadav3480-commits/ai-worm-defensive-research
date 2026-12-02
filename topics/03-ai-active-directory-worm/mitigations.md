# Topic 3 — Mitigations & Defensive Controls

Baselines: Microsoft AD security best practices, CIS Windows Benchmarks, ATT&CK mitigations.

| Stage broken | Control | Notes |
|---|---|---|
| Discovery | Limit LDAP reconnaissance; deploy AD canary/honey objects; monitor directory queries | Hard to block entirely (any user can read AD) — so **detect** it |
| Target selection | Tiered admin model (Tier 0/1/2); minimise privileged group membership | Removes the high-value paths the worm ranks toward |
| Access attempt | Strong, long service-account passwords or gMSA; disable RC4 for Kerberos | Defeats Kerberoasting |
| Access attempt | Remove unconstrained delegation; protect Tier-0 accounts (Protected Users, no delegation) | Breaks ticket-abuse paths |
| Access attempt | MFA / smartcard for admins; LAPS for local admin; account-lockout + spray detection | Stops valid-account and spray entry |
| Transfer self | Restrict admin-share access; SMB signing | Blocks self-copy |
| Execute | Restrict who can create services/tasks remotely; monitor WMI exec | Limits execution |
| All | Ship DC Security + LDAP logs to SIEM; run the Sigma rule here | Detection backstop |

## Prioritised top 5

1. **Tiered admin model + fewer privileged accounts** — collapses the paths to Domain Admin.
2. **gMSA / strong service passwords + disable RC4** — kills Kerberoasting.
3. **Remove unconstrained delegation; Protected Users for Tier 0.**
4. **MFA for admins + LAPS.**
5. **Detect LDAP recon and 4769 anomalies** via SIEM (rule in this folder).

# Topic 3 — AI Active-Directory-Aware Worm  **[CONCEPTUAL]**

## 1. What is the threat?

A conceptual worm that uses **Active Directory structure** to guide propagation — reading the domain to find privileged accounts, trust relationships, and reachable hosts, then moving along the paths most likely to reach high value. The "AI" element ranks AD objects (admins, servers, trusts) to choose the next hop. Grounded in real AD-targeting malware and worms (Conficker's account-targeting spread; NotPetya's credential-theft + SMB lateral movement).

## 2. Why AD is a distinct surface

- **AD is a map.** Any domain user can enumerate users, groups, computers, and trusts via LDAP — the worm gets a target list for free.
- **Identity is the perimeter.** Valid accounts and Kerberos tickets move laterally without exploits (T1078, T1550).
- **Trusts chain reach.** Domain/forest trusts extend propagation beyond one domain.
- **Privilege concentration.** A path to Domain Admin turns local spread into domain-wide control.

## 3. Attack chain (specialising the shared loop)

| Stage | What it looks like here | ATT&CK |
|---|---|---|
| Discovery | LDAP enumeration of users/groups/computers/trusts; SPN scan | T1087.002, T1018, T1482 Domain Trust Discovery |
| Target selection (AI) | Rank by privilege / reachability (admins, DCs, file servers) | — |
| Access attempt | Valid accounts, Kerberos abuse (pass-the-ticket, Kerberoast), SMB | T1078, T1550.003, T1558, T1021.002 |
| Transfer self | Write to admin shares on chosen hosts | T1570 |
| Execute | Remote service / scheduled task / WMI | T1569, T1053, T1047 |
| Impact (optional) | Reach DC, domain-wide payload | T1486 etc. |

## 4. Attack vectors

- Any valid domain credential (enables LDAP recon).
- Kerberoastable service accounts; weak service-account passwords.
- Over-privileged accounts / excessive group membership.
- Unconstrained delegation and abusable trust relationships.

## 5. The "AI" angle, defensively

Ranking AD objects is still **LDAP queries + authentication + remote execution**. The detectable tell is **broad, structured LDAP enumeration from a non-admin workstation** followed by authentication walking *toward* privileged hosts. Detection watches LDAP query volume/shape and Kerberos/logon anomalies, not the ranking logic.

## 6. Key observables → [iocs.md](iocs.md), [detection/](detection/)

- Bulk LDAP queries (users, groups, computers, trusts) from a normal workstation.
- 4769 Kerberoast pattern (many service-ticket requests, RC4).
- One account authenticating to many hosts in a widening fan-out.

## 7. Grounding & sources

- Real analogues: **Conficker** (account-targeting AD spread, lockout side-effects) and **NotPetya** (credential-based domain-wide movement).
- ATT&CK: [T1087.002](https://attack.mitre.org/techniques/T1087/002/), [T1482 Domain Trust Discovery](https://attack.mitre.org/techniques/T1482/), [T1558.003 Kerberoasting](https://attack.mitre.org/techniques/T1558/003/) (Event 4769, RC4 `0x17`; mitigate with AES), [T1078](https://attack.mitre.org/techniques/T1078/), [T1550.003 Pass the Ticket](https://attack.mitre.org/techniques/T1550/003/).
- Baselines: Microsoft AD security best practices, CIS Windows. Full list in [../../docs/references.md](../../docs/references.md).
- **[CONCEPTUAL]**: AD-aware malware is real; AI ranking of AD objects to pick the next hop is the hypothetical extension.

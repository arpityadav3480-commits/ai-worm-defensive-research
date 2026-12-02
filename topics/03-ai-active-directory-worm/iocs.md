# Topic 3 — Indicators of Compromise (conceptual, behaviour-based)

## Directory / LDAP

- High-volume LDAP queries enumerating users, groups, computers, and **trustedDomain** objects from a single non-admin host.
- Queries for `servicePrincipalName` (SPN) across many accounts (Kerberoast recon).
- Enumeration of members of privileged groups (Domain Admins, Enterprise Admins).

## Kerberos / authentication (Security log)

- 4769 (service-ticket request) spikes, especially with RC4 (0x17) encryption — Kerberoasting pattern.
- 4768 (TGT request) from unusual hosts/accounts.
- 4624 network logons from one account fanning out to many hosts in sequence.
- 4625 bursts (password spray) preceding successful logons.

## Lateral movement / execution

- Admin-share (C$/ADMIN$) writes followed by 7045/4698/WMI execution.
- The same account creating services on multiple servers in a short window.

## Correlation signal (highest value)

LDAP enumeration of privileged objects → authentication that **walks toward** those objects (workstation → server → DC) → persistence on each. Alert on the *direction and fan-out* of the loop.

> Validate against sample DC Security logs; note which event IDs fire in your evidence folder.

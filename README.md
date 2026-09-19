# Service Desk Runbooks

[![tests](https://github.com/afnan079/service-desk-runbooks/actions/workflows/tests.yml/badge.svg)](https://github.com/afnan079/service-desk-runbooks/actions)

Six knowledge base articles for common Tier 1 tickets. Each one says how to confirm the fix and when to stop and escalate.

| Article | Main skill |
| --- | --- |
| [Account keeps locking out](articles/account-lockout.md) | Active Directory |
| [New phone, MFA not working](articles/mfa-new-phone.md) | Entra ID, identity verification |
| [VPN will not connect, or connects with no access](articles/vpn-no-connection.md) | Networking, DNS, routing |
| [Outlook is not sending or receiving](articles/outlook-not-updating.md) | Microsoft 365 |
| [Printer offline or jobs stuck](articles/printer-offline.md) | Windows, printing |
| [User reports a phishing email](articles/reported-phishing.md) | Security incident response |

## How they are written

- Every article has the same four sections: symptoms, steps, confirm the fix, escalate when.
- Steps start with the check that rules out the most.
- Steps that could delete work or let an attacker in carry a warning.
- `check_articles.py` runs on every push and fails if a section or link is missing.

These are general procedures. An organization's own policy comes first, above all for identity checks.

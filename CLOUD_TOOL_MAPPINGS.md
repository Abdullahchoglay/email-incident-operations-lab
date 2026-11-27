# Tool-agnostic investigation mappings

The lab does not require a cloud account. This page shows how the same evidence model maps to common enterprise environments when a business has them.

| Investigation question | Generic evidence | Microsoft 365 reference | Google Workspace / generic equivalent |
|---|---|---|---|
| Who received it? | Message-ID, recipients, delivery state | Message trace / Explorer | Gmail investigation / mail log search |
| Was it released or remediated? | Quarantine, release, delete, ZAP-like action | Threat Explorer delivery locations and remediation | Admin investigation and quarantine actions |
| Did the user interact? | Click, browser, download, POST | Safe Links / Defender for Endpoint / browser telemetry | Chrome/endpoint or proxy telemetry |
| Did identity activity follow? | Sign-in, MFA, token, OAuth consent | Entra sign-in/audit logs | Admin audit / IdP logs |
| Was the mailbox changed? | Rule, forwarding, sent-item anomaly | Unified audit / mailbox audit | Gmail audit / forwarding settings |
| How broad is the campaign? | Similarity cluster | Message clustering / Explorer | Search by sender, subject, URL, headers |

## Important operational rule

Tool names are implementation details. The investigation should still record the same fields: message identifier, recipient, delivery state, interaction state, downstream activity, evidence window, action, owner, and confidence.

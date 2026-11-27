# Case 002 — Simulated credential-phishing email, no interaction evidence

**Classification:** Synthetic training case  
**Reported:** 2026-11-19 13:06 UTC  
**Analyst question:** Is this a credential-phishing attempt, and did the user interact?

## Executive verdict

**Malicious phishing attempt; no confirmed user interaction — high confidence.** The message uses an impersonating display name and lookalike sender, fails SPF and DMARC, has no DKIM signature, and was quarantined before delivery. No DNS or endpoint event exists for the recipient in the supplied window.

**Recommended response:** Keep the message quarantined, search-and-purge matching indicators, block the sender/domain pattern at the gateway, and notify the recipient that no action is required. Record this as an attempted credential-phish with no confirmed impact.

## Observed findings

- `evidence/headers.txt`: visible brand name conflicts with `paypa1.example.net`; SPF fails, DKIM is absent, DMARC fails.
- `evidence/mail-gateway.log`: quarantined before mailbox delivery due to authentication and impersonation policy.
- `evidence/dns.log`: no workstation lookup for the inert host.
- `evidence/endpoint.log`: no browser, proxy, download, or identity events for the recipient.

## Assumptions and unknowns

- **Assumption:** The quarantine event prevented the recipient from seeing or clicking the message. This is inferred from the gateway disposition and should be verified against mailbox audit data in a real environment.
- **Unknown:** Whether another recipient received a related message; the supplied evidence covers one message and one recipient.
- **Unknown:** Activity before the 24-hour log window.

## Timeline (UTC)

| Time | Source | Event | Status |
|---|---|---|---|
| 13:05:41 | Mail gateway | Message received; SPF fail, DKIM none, DMARC fail | Observed |
| 13:05:42 | Mail gateway | Impersonation policy quarantines message | Observed |
| 13:06:00 | Reporter | SOC alert opened from quarantine preview | Observed |
| 13:15:00 | Analyst | DNS and endpoint searches complete with no matching events | Observed |

## Verdict and confidence

- **Verdict:** Malicious credential-phishing attempt; no confirmed interaction.
- **Severity:** Medium (P3 / attempted attack, no evidence of impact).
- **Confidence:** High for malicious intent; medium-high for no interaction because mailbox audit coverage is not included.

## Recommended response

1. Leave the message quarantined and purge any matching copies by sender, subject, and inert URL token.
2. Block the exact sender and lookalike pattern; avoid blocking the entire reserved example namespace in a real deployment.
3. Notify the intended recipient that the message was stopped and no click is recorded.
4. If a broader campaign is suspected, search for the same subject and message fingerprint across recipients.

## What would change the verdict?

- A valid DMARC-aligned sender, vendor confirmation, or a corrected envelope sender would require re-review.
- Mailbox audit showing release, a DNS lookup, browser navigation, or form POST would raise the severity.
- An identity sign-in or password-reset event tied to the recipient would change the case to suspected compromise.

## Evidence files

- [`headers.txt`](evidence/headers.txt)
- [`mail-gateway.log`](evidence/mail-gateway.log)
- [`dns.log`](evidence/dns.log)
- [`endpoint.log`](evidence/endpoint.log)
- [`sanitized-gateway.svg`](screenshots/sanitized-gateway.svg)

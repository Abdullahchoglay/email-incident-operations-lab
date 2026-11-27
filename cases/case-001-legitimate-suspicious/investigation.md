# Case 001 — Legitimate invoice that looks suspicious

**Classification:** Synthetic training case  
**Reported:** 2026-11-18 08:43 UTC  
**Analyst question:** Is the unusual invoice email malicious, and what should happen next?

## Executive verdict

**Benign / legitimate message — high confidence.** The visible sender, envelope sender, DKIM signing domain, and DMARC alignment all point to the same fictional vendor namespace. The mail gateway accepted the message, and the only DNS lookup came from the mail scanner—not the user's endpoint. No endpoint interaction is present in the available 24-hour window.

**Recommended response:** Close as a false positive after documenting the authentication results. Tell the reporter how to verify future invoices through an existing vendor contact path. Do not create a broad allow-list from one message; if business volume warrants it, allow-list the authenticated vendor domain narrowly and monitor.

## Observed findings

- `evidence/headers.txt`: `From`, `Return-Path`, DKIM `d=`, and DMARC organizational domain are `vendor.example.com`; SPF, DKIM, and DMARC all pass.
- `evidence/mail-gateway.log`: message accepted with no attachment and no malware verdict; URL was scanned by the gateway.
- `evidence/dns.log`: `mail-scan-01` queried `billing.example.com` at 08:42:19 UTC. No employee workstation queried it.
- `evidence/endpoint.log`: no browser, proxy, download, or credential events for the recipient in the supplied window.

## Assumptions and unknowns

- **Assumption:** The gateway scanner's DNS query is automated reputation scanning, not a user click. This is supported by the source host and timing but is still an interpretation.
- **Unknown:** Whether the invoice is genuine from the business's procurement perspective. Technical authenticity does not prove the transaction is expected.
- **Unknown:** Any activity outside the supplied 24-hour endpoint log window.

## Timeline (UTC)

| Time | Source | Event | Status |
|---|---|---|---|
| 08:41:57 | Mail gateway | Message accepted for `analyst@example.org`; SPF/DKIM/DMARC pass | Observed |
| 08:42:19 | DNS | `mail-scan-01` resolves `billing.example.com` during scanning | Observed |
| 08:43:02 | Reporter | User reports “unexpected invoice” to SOC | Observed |
| 08:50:00 | Analyst | Header and log correlation completed | Observed |

## Verdict and confidence

- **Verdict:** Benign / legitimate, pending business-context confirmation.
- **Severity:** Low (P4 / informational).
- **Confidence:** High for sender authenticity and absence of recorded user interaction; medium for business legitimacy.

## Recommended response

1. Close the phishing alert as a false positive with the evidence attached.
2. Ask the reporter to validate the invoice using a known vendor phone number or portal bookmark—not the email link.
3. Avoid broad allow-listing; preserve the case as a tuning example.

## What would change the verdict?

- A DMARC, DKIM, or SPF failure; a different `Reply-To`; or a lookalike sender domain would lower confidence.
- A workstation DNS/HTTP event, download, redirect, or form POST would move the case to interaction review.
- A vendor confirmation that no invoice exists would make the message suspicious despite passing authentication.

## Evidence files

- [`headers.txt`](evidence/headers.txt)
- [`mail-gateway.log`](evidence/mail-gateway.log)
- [`dns.log`](evidence/dns.log)
- [`endpoint.log`](evidence/endpoint.log)
- [`sanitized-header.svg`](screenshots/sanitized-header.svg)

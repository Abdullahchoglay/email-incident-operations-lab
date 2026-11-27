# Case 003 — Simulated phishing email with a recorded click, no confirmed credential submission

**Classification:** Synthetic training case  
**Reported:** 2026-11-20 09:17 UTC  
**Analyst question:** What changes when a user clicked, but no credential submission is proven?

## Executive verdict

**Confirmed interaction with an attempted credential-phishing message; no confirmed credential submission — medium-high confidence.** The sender uses a lookalike brand and fails DMARC alignment even though SPF passes for the sending infrastructure. The recipient's workstation queried the inert host and opened it in a browser. The synthetic endpoint record shows a blocked navigation and no form POST; the identity log shows no related sign-in.

**Recommended response:** Treat as a security incident requiring targeted containment and investigation. Preserve the message and endpoint evidence, purge matching messages, block the exact indicators, inspect the browser and endpoint for downloads or persistence, and review identity telemetry. Ask the user whether any information was entered, without requesting the secret itself. Reset or revoke sessions if policy or additional evidence warrants it.

## Observed findings

- `evidence/headers.txt`: `From` is `support@micr0soft.example.org`, while the DKIM signing domain is `mailer.example.net`; SPF passes but DMARC fails alignment.
- `evidence/mail-gateway.log`: message delivered after a policy exception; URL reputation was unknown.
- `evidence/dns.log`: `ws-014.example.org` queried `login.example.org` at 09:16:48 UTC.
- `evidence/endpoint.log`: browser navigation was blocked by the synthetic web filter; no download or form POST recorded.
- `evidence/identity.log`: no sign-in, MFA prompt, password change, or token issuance associated with the user in the supplied window.

## Assumptions and unknowns

- **Assumption:** The DNS and browser events belong to the reported message because they match the inert hostname and occur within seconds of the report. This is a correlation, not cryptographic proof.
- **Unknown:** Whether the user typed anything into a page before the block. Endpoint logs show no POST, but user confirmation and identity telemetry are still needed.
- **Unknown:** Whether another device or browser profile interacted outside the supplied telemetry.

## Timeline (UTC)

| Time | Source | Event | Status |
|---|---|---|---|
| 09:14:02 | Mail gateway | Message delivered; SPF pass, DKIM pass for `mailer.example.net`, DMARC fail alignment | Observed |
| 09:16:48 | DNS | `ws-014.example.org` queries `login.example.org` | Observed |
| 09:16:51 | Endpoint | Browser opens inert host; web filter blocks navigation | Observed |
| 09:17:00 | Reporter | User reports clicking the message | Observed |
| 09:25:00 | Identity logs | No matching sign-in or MFA event in available window | Observed |
| 09:40:00 | Analyst | Message and related indicators quarantined/purged | Recommended action |

## Verdict and confidence

- **Verdict:** Malicious phishing attempt with confirmed click; no confirmed credential submission.
- **Severity:** High (P2 / user interaction; impact not confirmed).
- **Confidence:** High for malicious intent and click; medium for “no submission” because a blocked POST is negative evidence, not proof about every possible channel.

## Recommended response

1. Preserve the original message, headers, DNS event, and endpoint record.
2. Search-and-purge matching messages and block the exact sender, host, and URL token.
3. Inspect the workstation for downloads, new processes, browser extensions, and persistence.
4. Review identity logs and session activity; revoke sessions or reset credentials if policy, user report, or new telemetry indicates exposure.
5. Provide brief user coaching: report first, never enter secrets from an email link, and use a known bookmark.

## What would change the verdict?

- A form POST containing a credential-like field, a successful IdP sign-in, token issuance, or impossible-travel event would change the case to suspected compromise and raise severity.
- If the click came from a mail-security scanner rather than `ws-014`, the interaction finding would be downgraded.
- A verified vendor-owned, DMARC-aligned sender and matching business process would require re-review, though the click still warrants investigation.

## Evidence files

- [`headers.txt`](evidence/headers.txt)
- [`mail-gateway.log`](evidence/mail-gateway.log)
- [`dns.log`](evidence/dns.log)
- [`endpoint.log`](evidence/endpoint.log)
- [`identity.log`](evidence/identity.log)
- [`sanitized-timeline.svg`](screenshots/sanitized-timeline.svg)

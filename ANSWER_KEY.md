# Exercise answer key

## 1 — Header anatomy

- **Case 001:** visible `From`, `Return-Path`, SPF identity, and DKIM `d=` all use `vendor.example.com`; SPF/DKIM/DMARC pass and align.
- **Case 002:** visible `From` is `paypa1.example.net`, the envelope sender is `bulk.example.net`, SPF fails, DKIM is absent, and DMARC fails.
- **Case 003:** visible `From` is `micr0soft.example.org`; SPF and DKIM pass for `mailer.example.net`, but the signing/envelope domain does not align with the visible `From`, so DMARC fails.

## 2 — Authentication caveats

Case 001 could still be an unwanted or fraudulent business transaction sent from a real vendor account. Case 003 demonstrates that an attacker can authenticate infrastructure they control; SPF pass alone does not establish visible-domain legitimacy.

## 3 — Correlation

The endpoint `blocked_navigation` event is the strongest direct evidence of a browser interaction. The matching DNS query and the email's prior delivery time support the correlation. The identity “no event” result is negative evidence bounded by its log window.

## 4 — Negative evidence

> No DNS, browser, proxy, download, form POST, or identity event for the recipient appears in the supplied 24-hour window; mailbox-audit coverage is not included.

## 5 — Severity

- Case 001: P4 — benign/low exposure.
- Case 002: P3 — malicious attempt, quarantined, no confirmed interaction.
- Case 003: P2 — user interaction and endpoint exposure, but no confirmed submission or sign-in.

## 6 — Scope expansion examples

- Mail: search exact message ID, normalized subject, sender pattern, and inert URL token across recipients.
- DNS/endpoint: search exact hostname, workstation/user, browser process, navigation, downloads, and form POSTs.
- Identity: search the recipient for sign-ins, MFA prompts, password changes, token issuance, session anomalies, and impossible travel.

## 7 — Example handoff

> Case 003 is a malicious phishing attempt with a confirmed click and medium-high confidence. The message failed DMARC alignment, the recipient workstation queried the matching inert host, and the browser navigation was blocked. No download, form POST, or matching identity event is present in the supplied window. Preserve evidence, purge matching messages, inspect the endpoint, and escalate to account containment if user confirmation or identity telemetry indicates exposure.

## 8 — Decision-changing artifacts

- Case 001: vendor confirmation that no invoice exists, or a workstation click/form POST, would move it out of the benign path.
- Case 002: mailbox audit showing release/click, or an identity event, would raise severity.
- Case 003: a credential-like POST or successful IdP sign-in would change the case to suspected compromise/P1.

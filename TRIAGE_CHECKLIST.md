# Reusable phishing-email triage checklist

Use this checklist for a reported message. Keep the original message read-only and record UTC timestamps.

## 1. Intake and preservation

- [ ] Record reporter, recipient, report time, subject, message ID, and mailbox location.
- [ ] Export the full message or a sanitized copy; do not click links or open attachments.
- [ ] Hash any preserved file and record chain-of-custody notes if the workflow requires it.
- [ ] Note whether the message was delivered, quarantined, deleted, or user-released.

## 2. Header and sender review

- [ ] Compare `From`, `Reply-To`, `Return-Path`, and the earliest trustworthy `Received` hop.
- [ ] Review SPF result and the authenticated envelope sender.
- [ ] Review DKIM result, signing domain (`d=`), and selector.
- [ ] Review DMARC result and alignment with the visible `From` domain.
- [ ] Inspect display-name/brand mismatch, lookalike characters, unusual language, and urgency.
- [ ] Treat authentication as one signal, not proof of legitimacy.

## 3. Correlation

- [ ] Search the mail gateway for message ID, sender, recipient, subject, and attachment/URL hashes.
- [ ] Search DNS logs for the exact hostname; record first-seen time, resolver, and answer.
- [ ] Search endpoint/browser/proxy logs for navigation, redirects, downloads, form POSTs, and process context.
- [ ] Search identity/authentication logs for new sign-ins, MFA prompts, password changes, or session revocation.
- [ ] Document negative evidence as “not present in the available log window,” not as universal proof of absence.

## 4. Timeline and decision

- [ ] Normalize all timestamps to UTC and order them.
- [ ] Separate observed facts from assumptions and unknowns.
- [ ] Choose a verdict: benign, suspicious/needs review, malicious attempt, or confirmed compromise.
- [ ] Assign severity based on exposure and impact, not just message appearance.
- [ ] State confidence and the evidence that would raise or lower it.

## 5. Response

- [ ] Preserve evidence before remediation where practical.
- [ ] Purge/quarantine matching messages and block indicators when malicious.
- [ ] Notify or coach affected users without forwarding live links.
- [ ] If interaction is confirmed, investigate browser, endpoint, DNS, proxy, and identity telemetry.
- [ ] Reset/revoke credentials only when evidence and policy justify it; avoid blanket resets without scope.
- [ ] Close with rationale, owner, and follow-up detection or awareness action.

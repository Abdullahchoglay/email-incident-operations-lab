# Extension scenarios for advanced practice

The three core cases are the portfolio baseline. These extensions add real-world edge cases without changing the core scope.

## Extension A — compromised legitimate sender

**Lure:** A real supplier sends a message from an authenticated domain; SPF, DKIM, and DMARC pass.  
**New evidence:** A new mailbox forwarding rule, an unfamiliar sign-in, and a second invoice sent from the same mailbox.  
**Lesson:** Authentication proves domain-level authorization, not that the sender account is acting legitimately.  
**Response:** Treat as suspected account compromise; preserve mailbox audit evidence, remove the rule, secure the account, and scope recipients.

## Extension B — QR phishing (quishing)

**Lure:** The body contains a synthetic QR placeholder that points to an inert reserved host.  
**New evidence:** No email-client click exists, but mobile DNS/proxy logs show the same user opened the host.  
**Lesson:** “No browser event on the workstation” does not equal “no interaction.” Scope mobile and unmanaged-device telemetry.

## Extension C — OAuth consent/device-code phishing

**Lure:** The message asks the user to enter a short code at a familiar-looking sign-in page; no password form is shown.  
**New evidence:** An unexpected OAuth consent grant or device-code token issuance appears after the report.  
**Lesson:** Credential submission is not the only impact path. Token access can be the compromise signal.

## Extension D — business email compromise and payment change

**Lure:** The message contains no malicious link and passes authentication, but requests a supplier bank-account change.  
**New evidence:** Reply-chain alteration, lookalike reply-to, and an urgent finance approval request.  
**Lesson:** Email triage must include business-process fraud, out-of-band validation, and finance escalation—not only malware or credential theft.

## Safe implementation rule

Keep all extension artifacts as text-only synthetic placeholders. Do not encode a real QR code, build a consent page, send mail, or collect credentials.

# Case index

| Case | Primary question | Key evidence | Result |
|---|---|---|---|
| [001 — legitimate but suspicious](cases/case-001-legitimate-suspicious/investigation.md) | Is an unusual invoice email actually malicious? | SPF/DKIM/DMARC pass; no endpoint activity | Benign / legitimate; high confidence |
| [002 — credential phish, no interaction](cases/case-002-credential-phish-no-interaction/investigation.md) | Is this a credential-phishing attempt, and did the user interact? | Authentication failures; quarantine; no DNS/endpoint events | Malicious attempt; no confirmed impact; high confidence |
| [003 — click, no submission](cases/case-003-phish-click-no-submission/investigation.md) | What changes when a click is recorded but no submission is proven? | Lookalike sender; click and DNS event; no POST/IdP sign-in | Confirmed interaction; attempted credential theft; medium-high confidence |
| [004 — confirmed account/token compromise](cases/case-004-confirmed-account-compromise/investigation.md) | Can the analyst prove and contain compromise? | OAuth consent, token issuance, high-risk sign-in, mailbox forwarding, five-recipient cluster | P1 confirmed compromise; simulation-only containment verified |

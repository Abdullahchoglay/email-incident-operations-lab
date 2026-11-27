# Business operations pack

Technical triage only becomes useful to a business when the decision, owner, risk, and next action are explicit.

## Roles and approval gates

| Role | Owns | Approval or handoff |
|---|---|---|
| Tier 1 analyst | Preserve, authenticate, correlate, classify | Escalate on click, credential exposure, malware, or uncertainty |
| Incident lead | Scope, containment plan, timeline, evidence quality | Approves disruptive actions and priority changes |
| Messaging admin | Quarantine, purge, sender/domain controls | Confirms delivery-state coverage and rollback path |
| Identity team | Sign-in, MFA, token, OAuth, session review | Approves resets/revocation under identity policy |
| Endpoint team | Browser, process, download, persistence review | Approves network containment or reimage |
| Business owner / manager | Validates transaction context and operational impact | Confirms whether a “legitimate” message is expected |
| Privacy/legal/compliance | Advises notification and retention obligations | Consult when policy or jurisdiction requires it |

## Business-impact questions

- Was the recipient a privileged user, finance approver, executive, or service account owner?
- Could a false positive stop payroll, customer communication, invoicing, or a critical supplier workflow?
- How many recipients received the message, and were any external partners involved?
- Was a mailbox rule, OAuth consent grant, token, or session created after interaction?
- Is the requested action reversible, and is there a tested rollback path?

## Communication templates

### User notification — no interaction evidence

> Security reviewed the reported message and found it was blocked or quarantined. No click or downstream activity is present in the available logs. You do not need to take action; continue reporting unexpected messages through the normal channel.

### User notification — click, no confirmed submission

> Security confirmed a click on the reported message. The destination was blocked, and no credential submission or sign-in is confirmed in the available logs. Please tell Security whether any information was entered; do not send the secret itself. We are reviewing the endpoint and identity activity.

### Business-owner validation — suspicious but authenticated

> The message passed technical sender-authentication checks, but technical authenticity does not confirm that the transaction is expected. Please validate the invoice/request through a known contact path or bookmarked portal, not through the email.

## Containment approval matrix

| Action | Low-risk default | Approval needed when |
|---|---|---|
| Quarantine/purge exact message cluster | Yes, when malicious confidence is high | A legitimate business workflow may be interrupted |
| Block exact sender/host/URL token | Yes, narrowly scoped | The indicator is shared by a trusted service or partner |
| Reset password | No automatic default | Credential exposure or identity evidence supports it |
| Revoke sessions/tokens | Targeted after identity review | Privileged user, broad token scope, or uncertain blast radius |
| Isolate endpoint | After evidence preservation | Business-critical host or volatile-evidence concerns |

## Closure criteria

Close only when the record includes: final verdict, priority, confidence, recipients scoped, delivery states checked, interaction state, downstream identity/endpoint checks, actions taken, owner, user/business communication, and follow-up improvement.

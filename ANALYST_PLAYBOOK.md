# Analyst playbook: reported-email triage

This playbook turns a reported message into a defensible decision. It is intentionally tool-agnostic so the same method can be used with a mail gateway, SIEM, EDR, or plain exported logs.

## Decision sequence

```text
Preserve → authenticate → inspect content safely → correlate → timeline → scope → contain → communicate → close
```

### 1. Preserve before changing state

Record the reporter, recipient, message ID, report time, subject, mailbox disposition, and export/hash details. Do not click links, open attachments, release quarantine, or “test” a credential page.

### 2. Authenticate the sender

Read the raw results, not just a green/red banner:

- SPF answers whether the envelope sender was authorized by the connecting IP. It does not prove the visible `From` is trustworthy.
- DKIM answers whether a signing domain authenticated the message contents. Inspect `d=` and selector.
- DMARC evaluates the visible `From` domain plus SPF/DKIM alignment. A pass is useful evidence, not a guarantee of benign intent.
- Compare `From`, `Reply-To`, `Return-Path`, and the earliest trustworthy `Received` hop.

Forwarding, mailing lists, and third-party senders can create legitimate authentication failures. Conversely, attackers can authenticate a domain they control.

### 3. Correlate without overclaiming

Search by exact message ID first, then expand to sender, recipient, subject, URL token, and attachment hash. For DNS and endpoint data, record source host, user, process, timestamp, and the available log window. State “not present in this window” instead of “did not happen.”

### 4. Build the timeline

Normalize to UTC, preserve source timestamps, and separate observed events from analyst interpretation. A useful row has: time, source, event, confidence, and next question.

### 5. Decide using two axes

**Maliciousness:** authentication, impersonation, lure, infrastructure, and behavior.  
**Impact:** delivery, user interaction, download, credential submission, identity activity, and spread.

This prevents a scary-looking email with no exposure from being treated the same as a clicked link with identity evidence.

### 6. Contain proportionally

- No interaction: quarantine/purge, block exact indicators, search for copies, notify the user.
- Click but no confirmed submission: preserve endpoint evidence, inspect browser/EDR, review identity logs, and consider session revocation based on policy.
- Confirmed credential submission or sign-in: escalate to account-compromise response, reset/revoke according to policy, and expand scope.

### 7. Close the loop

Close with verdict, severity, confidence, evidence citations, unknowns, response owner, and the specific evidence that would change the decision. That last field makes the conclusion testable.

## Confidence rubric

| Confidence | Meaning |
|---|---|
| High | Multiple independent signals agree; key alternatives were checked. |
| Medium | Main hypothesis fits, but an important log source or business confirmation is missing. |
| Low | Single weak signal, contradictory evidence, or an incomplete preservation step. |

## Severity rubric used in this lab

| Priority | Trigger | Example action |
|---|---|---|
| P4 | Benign or suspicious with no exposure | Document, coach, close or monitor |
| P3 | Malicious attempt with no interaction | Purge, block, scope search |
| P2 | User interaction or endpoint exposure without confirmed compromise | Contain, inspect, review identity telemetry |
| P1 | Credential submission, confirmed sign-in, malware execution, or spread | Incident response and account/endpoint containment |

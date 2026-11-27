# Case 004 production mapping (reference only)

This document explains how the simulation maps to real systems. It is not an execution script. Do not paste these commands into a production tenant without authorization, evidence preservation, change approval, and a rollback plan.

## Local executable proof layer

The companion `live-local/` run makes the mapping testable without a tenant:

| Production concept | Local evidence | Boundary |
|---|---|---|
| Exchange/Workspace message receipt | smtp4dev accepted the raw EML over loopback and exposed it through its local API | No external delivery or real inbox |
| Message trace and purge | Message-ID, recipient list, SMTP acceptance record, and local API purge result | Dedicated local mailbox only |
| Entra/OIDC consent and tokens | Loopback control plane recorded consent, issued a signed fixture token, and revoked it | No real credential or cloud token |
| Sign-in and mailbox persistence | Correlated local events for sign-in, forwarding rule, and mailbox read | Events are explicitly labeled `SIMULATED` |
| Endpoint response | Benign local process exit event and triage marker | No host isolation or malware execution |
| SOAR execution | PowerShell and Python responders produce matching after-state files | Local JSON state, not a production control plane |
| Evidence integrity | Independent verifier checks functional state parity, hashes, and loopback reachability | No claim of production telemetry completeness |

The UI dashboard redacts the fixture token and HTML-escapes the angle-bracketed Message-ID. This keeps the visible evidence accurate without presenting a reusable secret-like value.

## 1. Mail: scope and purge

**Simulation proof:** `mail-gateway.log` identifies five recipients and a message cluster; the response script changes the synthetic cluster from `delivered` to `purged_or_quarantined`.

**Microsoft 365 analogue:** use message trace by Message-ID, sender, recipient, subject, and bounded UTC window. Current Exchange Online guidance uses `Get-MessageTraceV2` and `Get-MessageTraceDetailV2` for message trace. A production operator should first export the result, then use the approved remediation workflow for the message cluster.

```powershell
# REFERENCE ONLY — requires Exchange Online permissions and change approval.
Get-MessageTraceV2 -MessageId '<case004-901@partner.example.com>' `
  -StartDate '2026-11-21 10:00' -EndDate '2026-11-21 10:30' -ResultSize 5000
```

Do not purge by subject alone. Include Message-ID, sender, recipient scope, URL/cluster token, and delivery state. Prefer a reversible or reviewable remediation action where policy allows.

## 2. Identity: block and revoke sessions/tokens

**Simulation proof:** `identity.log` shows OAuth consent, token issuance, high-risk sign-in, and existing-session MFA. The response script sets `sign_in_blocked=true`, `active_sessions=0`, and `refresh_tokens=0`.

**Microsoft Entra analogue:** block the user, revoke refresh tokens/sessions, review sign-ins and audit logs, and re-enable only after the identity owner confirms recovery. Microsoft documents `Revoke-MgUserSignInSession` and the newer Entra refresh-token cmdlets; legacy AzureAD/MSOnline modules are not the preferred path.

```powershell
# REFERENCE ONLY — requires Microsoft Graph/Entra permissions and approval.
Update-MgUser -UserId '<user-object-id>' -AccountEnabled:$false
Revoke-MgUserSignInSession -UserId '<user-object-id>'
```

Important: revoking refresh tokens does not automatically invalidate every application-issued session token. Verify the affected app’s session behavior and review token use after containment.

## 3. OAuth consent: remove the persistence path

**Simulation proof:** `identity.log` records `app-004` with `Mail.Read` and `offline_access`; the response script changes `granted=true` to `granted=false` and records `revoked=true`.

**Production analogue:** review the app consent grant in the identity portal or approved Graph workflow, remove the illicit grant, check whether other users consented to the same application, and search for post-consent mailbox/file access. Do not delete an application blindly if it is shared by a legitimate business process; validate app ID, publisher, scopes, owners, and approval history.

## 4. Mailbox: remove forwarding and inspect persistence

**Simulation proof:** `mailbox-audit.log` records a new external forwarding rule and application mailbox access; the response script disables and removes the synthetic rule.

**Exchange analogue:** export the current rule set, inspect hidden rules, then remove only the confirmed malicious rule after approval.

```powershell
# REFERENCE ONLY — inspect first; do not remove every rule by default.
Get-InboxRule -Mailbox 'finance@example.org' -IncludeHidden
Remove-InboxRule -Mailbox 'finance@example.org' -Identity '<confirmed-rule-id>' -Confirm:$false
```

Also review delegates, transport rules, mailbox audit events, sent items, deleted items, and external forwarding settings.

## 5. Endpoint: isolate and collect

**Simulation proof:** `endpoint.log` shows a click but no download or child process; the response script marks `finance-ws-022.example.org` isolated and triage collected.

**Microsoft Defender for Endpoint analogue:** on the device page, preserve the timeline, collect the investigation package, then isolate the device when the incident lead approves. Confirm the action in Action center and record whether isolation succeeded, is pending, or failed.

Do not assume a blocked navigation means the endpoint is clean. Check browser history/cache, downloads, process creation, network connections, persistence, and any alternate device used by the user.

## 6. Evidence integrity

**Simulation proof:** `hash-manifest.csv` records SHA-256 values for every raw Case 004 evidence file; `verification-report.json` records eight passed containment assertions.

**Local analogue:** hash exported messages, logs, screenshots, and response outputs at collection time; record collector, timestamp, source, retention window, and any transformation. Keep raw evidence read-only and analyze copies.

## 7. Verification gates

The response is not complete when an action is requested. It is complete when the operator verifies:

- no related messages remain accessible to recipients;
- sign-in is blocked or secured and sessions/tokens are revoked;
- illicit OAuth grants are removed and no related users remain exposed;
- forwarding/delegate persistence is removed;
- endpoint containment and evidence collection succeeded;
- new sign-ins, token use, mailbox access, and forwarding events stop after containment;
- the business owner and incident lead receive a clear residual-risk statement.

## Safety and source notes

The original `tools/case004_response.ps1` intentionally supports `-Mode Simulate` only and never connects to Exchange, Graph, Defender, DNS, or an endpoint. The separate `live-local/` pack performs only loopback-local actions against its own fixtures. The production mappings are based on Microsoft’s phishing playbook, Entra emergency access guidance, Exchange message-trace/rule documentation, and Defender response-action guidance. Inert source references are listed in `RESEARCH_AND_BENCHMARK.md`.

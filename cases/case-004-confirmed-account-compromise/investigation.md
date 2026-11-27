# Case 004 — Confirmed account/token compromise and mailbox forwarding

**Classification:** Synthetic advanced response case  
**Reported:** 2026-11-21 10:19 UTC  
**Priority:** P1 — confirmed compromise  
**Primary question:** Can the analyst prove compromise and demonstrate containment, not just describe it?

## Executive verdict

**Confirmed account/token compromise — high confidence.** The message passed SPF, DKIM, and DMARC because it originated from an authenticated but compromised partner mailbox. The recipient clicked the link, accepted a synthetic OAuth consent request, and received an access/refresh token. Identity telemetry then showed a new sign-in, and mailbox audit recorded a forwarding rule. Five recipients received the clustered message family.

There is **no evidence of endpoint malware execution** in the supplied logs. This is still a P1 because a valid application token and mailbox forwarding rule can expose business email without a password being submitted.

## Response objective

Stop continued access, remove the attacker’s persistence, clean up the message cluster, preserve evidence, and prove each action changed the relevant state.

The safe local response tool is [`tools/case004_response.ps1`](../../tools/case004_response.ps1). It defaults to simulation-only mode, reads [`response-state.json`](evidence/response-state.json), and writes before/after state, action results, hashes, a transcript, and a verification report under `artifacts/`.

## Observed findings

- `headers.txt`: SPF, DKIM, and DMARC pass and align to `partner.example.com`; authentication therefore does not rule out a compromised sender account.
- `mail-gateway.log`: the same message family reached five recipients; two subject variants share the same inert host and campaign token.
- `endpoint.log`: `finance-ws-022.example.org` navigated to the inert host; no download or suspicious process execution is recorded.
- `identity.log`: the user granted the synthetic `Document Sync Helper` app `Mail.Read` and `offline_access`; a token was issued and a new sign-in followed.
- `mailbox-audit.log`: a new external forwarding rule was created shortly after token issuance.
- `response-state.json`: captures the synthetic pre-containment state used by the response script.

## Observed vs assumed vs unknown

### Observed

- User click, OAuth consent, token issuance, new sign-in, and mailbox-forwarding rule appear in the synthetic evidence.
- Five recipients were identified in the message cluster.
- No endpoint download or process execution is present in the supplied endpoint window.

### Assumed

- The OAuth consent and forwarding rule are related to the phish because their timestamps and user context align. This is a correlation supported by multiple sources, not a claim that every event is causally proven.
- The response actions are authorized by the fictional incident lead under the approval record in `response-state.json`.

### Unknown

- Whether mail was read or exfiltrated before token revocation.
- Whether the partner mailbox was compromised before sending the message.
- Whether any recipient used a mobile device outside the supplied telemetry window.

## Timeline (UTC)

| Time | Source | Event | Status |
|---|---|---|---|
| 10:02:11 | Mail gateway | Message delivered to finance user and four other recipients; SPF/DKIM/DMARC pass | Observed |
| 10:15:04 | Endpoint | User navigates to inert document host | Observed |
| 10:15:29 | Identity | OAuth consent granted to `Document Sync Helper` for `Mail.Read offline_access` | Observed |
| 10:15:31 | Identity | Access/refresh token issued | Observed |
| 10:16:02 | Identity | New sign-in from documentation-range address | Observed |
| 10:16:21 | Mailbox audit | External forwarding rule created | Observed |
| 10:19:00 | Reporter | User reports suspicious document request | Observed |
| 10:23:00 | Incident lead | P1 containment approved | Observed |
| 10:24:00 | Response tool | Simulation-only containment executed | Observed |
| 10:25:00 | Verification | All synthetic containment assertions pass | Observed |

## Simulated containment and proof

Run from the project root:

```powershell
.\tools\case004_response.ps1
```

The tool performs no network calls and never touches a real account. It applies these changes to a copied synthetic state. After the run, execute `tools/verify_case004.ps1` for an independent state-and-hash verification:

```powershell
.\tools\verify_case004.ps1
```

It recomputes the evidence SHA-256 values and checks the after-state independently of the response script.

It applies these changes to a copied synthetic state:

| Control plane | Before | After | Production analogue |
|---|---|---|---|
| Mail | Cluster delivered to 5 recipients | Cluster purged/quarantined | Message trace + approved remediation |
| Identity | 3 active sessions; refresh tokens valid | Sessions/tokens revoked; sign-in blocked | Entra revoke sessions / secure account |
| OAuth | Consent granted | Consent revoked | Remove illicit app consent |
| Mailbox | External forwarding rule enabled | Rule removed and verified | Mailbox audit + rule removal |
| Endpoint | Not isolated; collection pending | Isolated; triage bundle collected | EDR isolate + collect evidence |
| Evidence | Raw logs present | SHA-256 manifest and verification report | Chain-of-custody support |

## Why this is a confirmed compromise

The finding does not rely on a suspicious-looking URL alone. It is supported by a multi-source chain: click → OAuth consent → token issuance → new sign-in → mailbox forwarding. Any one event could be benign; the sequence and user context make the compromise conclusion high confidence.

## Recovery and follow-up

1. Keep the account blocked until the identity owner confirms safe re-enablement.
2. Revoke the app grant and confirm no other users consented to the same app ID.
3. Review mailbox access, sent items, forwarding, delegates, and rules for the full retention window.
4. Reset credentials after token/session containment and enforce phishing-resistant MFA where available.
5. Notify all five recipients, purge the cluster, and search for subject/URL variants.
6. Contact the partner through a known channel because authenticated mail may have originated from a compromised partner account.
7. Capture lessons learned and update detections for OAuth consent, new forwarding rules, and post-click identity activity.

## Evidence that would change or refine the verdict

- If the app consent was pre-approved and the sign-in was from a known admin workflow, the OAuth finding would be downgraded—but the forwarding rule still requires investigation.
- If endpoint telemetry later shows a download or process execution, add malware containment and host eradication.
- If mailbox audit proves data access or exfiltration, expand the incident scope and notification assessment.

## Artifacts

- [`headers.txt`](evidence/headers.txt)
- [`mail-gateway.log`](evidence/mail-gateway.log)
- [`endpoint.log`](evidence/endpoint.log)
- [`identity.log`](evidence/identity.log)
- [`mailbox-audit.log`](evidence/mailbox-audit.log)
- [`response-state.json`](evidence/response-state.json)
- [`response-actions.json`](artifacts/response-actions.json)
- [`verification-report.json`](artifacts/verification-report.json)
- [`hash-manifest.csv`](artifacts/hash-manifest.csv)
- [`operator-transcript.txt`](artifacts/operator-transcript.txt)
- [`response-console.png`](screenshots/response-console.png)
- [`before-after.png`](screenshots/before-after.png)
- [`verification-proof.png`](screenshots/verification-proof.png)

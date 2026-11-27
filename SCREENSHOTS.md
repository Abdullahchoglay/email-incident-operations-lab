# Sanitized screenshots

Most cards are locally rendered, synthetic visuals that contain no real system data or clickable links. The operations cards summarize local evidence. The single guest-session image is a sanitized screenshot captured from the user's local `AD-DC01` VM after manual unlock; it contains no credentials or sensitive files.

## Core case screenshots

- [Case 001 — header/authentication view (PNG)](cases/case-001-legitimate-suspicious/screenshots/sanitized-header.png) · [SVG source](cases/case-001-legitimate-suspicious/screenshots/sanitized-header.svg)
- [Case 002 — gateway quarantine view (PNG)](cases/case-002-credential-phish-no-interaction/screenshots/sanitized-gateway.png) · [SVG source](cases/case-002-credential-phish-no-interaction/screenshots/sanitized-gateway.svg)
- [Case 003 — correlated timeline (PNG)](cases/case-003-phish-click-no-submission/screenshots/sanitized-timeline.png) · [SVG source](cases/case-003-phish-click-no-submission/screenshots/sanitized-timeline.svg)

## Portfolio walkthrough screenshots

- [SOC intake queue](screenshots/portfolio/triage-queue.png)
- [SPF/DKIM/DMARC comparison](screenshots/portfolio/auth-comparison.png)
- [Evidence correlation chain](screenshots/portfolio/evidence-correlation.png)
- [Severity decision matrix](screenshots/portfolio/severity-matrix.png)
- [Reusable triage workflow](screenshots/portfolio/triage-workflow.png)
- [Observed / assumed / unknown board](screenshots/portfolio/evidence-quality-board.png)
- [Campaign scope plan](screenshots/portfolio/campaign-scope-plan.png)
- [Executive incident briefing](screenshots/portfolio/executive-briefing.png)
- [Advanced phishing paths](screenshots/portfolio/advanced-extension-map.png)
- [STIX threat-intelligence graph](screenshots/portfolio/stix-graph.png)
- [Business operating model](screenshots/portfolio/business-operating-model.png)
- [Portable Sigma detection card](screenshots/portfolio/sigma-detection-card.png)

## Case 004 response screenshots

- [PowerShell response console](cases/case-004-confirmed-account-compromise/screenshots/response-console.png)
- [Containment before/after proof](cases/case-004-confirmed-account-compromise/screenshots/before-after.png)
- [Verification and evidence-integrity proof](cases/case-004-confirmed-account-compromise/screenshots/verification-proof.png)
- [Real-world control-plane map](cases/case-004-confirmed-account-compromise/screenshots/control-plane-map.png)

## Local executable screenshots

- [SMTP delivery evidence](live-local/screenshots/01-smtp-delivery.png)
- [Correlated local evidence timeline](live-local/screenshots/02-timeline.png)
- [Containment state transition](live-local/screenshots/03-state-transition.png)
- [PowerShell versus Python responder parity](live-local/screenshots/04-responder-parity.png)
- [Independent verification proof](live-local/screenshots/05-verification.png)
- [smtp4dev versus Mailpit comparison](live-local/screenshots/06-mailpit-comparison.png)
- [Keycloak identity comparison](live-local/screenshots/07-keycloak-proof.png)
- [Velociraptor-safe endpoint replay](live-local/screenshots/08-velociraptor-replay.png)
- [STIX/MISP/OpenCTI interoperability](live-local/screenshots/09-cti-interoperability.png)

## Operations bridge screenshots

These fourteen cards are generated from the timestamped local operations run. They are evidence summaries, not claims of screenshots from a production tenant.

- [Service topology and ownership](live-local/screenshots/operations/01-service-topology.png)
- [NOC alert queue](live-local/screenshots/operations/02-noc-alert-queue.png)
- [SLA timer and escalation](live-local/screenshots/operations/03-sla-escalation.png)
- [SMTP queue health](live-local/screenshots/operations/04-smtp-queue-health.png)
- [Service recovery](live-local/screenshots/operations/05-service-recovery.png)
- [OAuth application and scope inventory](live-local/screenshots/operations/06-oauth-inventory.png)
- [Application configuration drift](live-local/screenshots/operations/07-config-drift.png)
- [Endpoint evidence and triage](live-local/screenshots/operations/08-endpoint-evidence.png)
- [DNS and infrastructure health](live-local/screenshots/operations/09-dns-infrastructure.png)
- [Incident bridge timeline](live-local/screenshots/operations/10-incident-bridge.png)
- [Change approval record](live-local/screenshots/operations/11-change-approval.png)
- [Failed response and rollback](live-local/screenshots/operations/12-rollback.png)
- [Recovery verification](live-local/screenshots/operations/13-recovery-verification.png)
- [Executive and business-impact view](live-local/screenshots/operations/14-executive-summary.png)
- [Existing VM topology](live-local/screenshots/operations/15-vm-topology.png)
- [Existing VM lifecycle evidence](live-local/screenshots/operations/16-vm-lifecycle.png)
- [VM network isolation and restoration](live-local/screenshots/operations/17-vm-network-safety.png)
- [Operator-assisted AD-DC01 guest desktop capture](live-local/screenshots/operations/18-vm-guest-session.png)

To regenerate the PNGs offline:

```powershell
.\tools\render_sanitized_screenshots.ps1
.\tools\render_portfolio_screenshots.ps1
pwsh -NoProfile -File .\live-local\render_operations_screenshots.ps1
```

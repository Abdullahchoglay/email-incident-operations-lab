# Email Incident Operations Lab design: from reported email to operational recovery

The operations layer is part of the original design of this lab, not a separate monitoring demo bolted onto a phishing exercise.

## Why the project is structured this way

A reported email is a useful starting signal because it crosses team boundaries. The same record can require:

1. a SOC analyst to determine whether the message is malicious;
2. a NOC analyst to track the alert, priority, owner, and service impact;
3. an application administrator to review OAuth clients, scopes, and configuration;
4. a systems administrator to correlate endpoint and Windows evidence; and
5. an infrastructure administrator to check SMTP, DNS, routing, certificates, and recovery.

This produces one coherent operational question: **Can the organization detect, contain, recover from, and explain an email-triggered incident without losing evidence or business context?**

The cases therefore move through four layers:

```text
email report → evidence triage → cross-team operational bridge → verified recovery
```

The first three cases establish decision quality. Case 004 proves containment. The operations scenarios then test whether the same evidence can be owned, escalated, changed, rolled back, and verified by adjacent teams.

## What is observed locally

- smtp4dev accepts inert messages over `127.0.0.1:2525`;
- Mailpit accepts the comparison message over `127.0.0.1:1026`;
- the loopback control plane exposes health, state, and event endpoints;
- the responders create local after-state files, transcripts, and hashes;
- PowerShell records local OS and listener information;
- the operations runner performs real local SMTP sends, HTTP probes, TCP probes, API purges, and retry behavior;
- screenshots are generated from the resulting evidence files.

## What remains deliberately synthetic

- identity degradation, DNS/routing failure, certificate expiry, and application drift are fixture faults;
- Case 004 sign-in, consent, mailbox, and endpoint-compromise events remain labelled simulated in the case evidence;
- no production tenant, corporate endpoint, route, firewall, DNS zone, certificate, or account is changed.

Keeping this distinction visible is a strength: the lab demonstrates operational reasoning and evidence handling without pretending that a local fixture is a production control plane.

The VM phase is the infrastructure boundary in the same design: `AD-DC01` and `Wazuh-Primary` are started on the existing private `AD-LAB` network, observed, stopped, and restored. It provides genuine lifecycle and network-boundary evidence without changing guest configuration or exposing the host to a new network.

## Role outcomes

| Role | Outcome shown | Primary evidence |
|---|---|---|
| SOC / incident response | Verdict, confidence, containment, residual risk | `cases/`, `live-local/runs/python/`, `live-local/runs/operations/` |
| NOC | Alert ownership, SLA, escalation, service recovery | `live-local/runs/operations/alert-queue.json` |
| Application administrator | OAuth scope review, configuration drift, rollback | `live-local/runs/operations/change-records.json` |
| Systems administrator | Endpoint evidence, triage state, local process context | Case 004 evidence and operations cards |
| Infrastructure administrator | SMTP/DNS dependency, route fault, certificate warning | Operations events and infrastructure runbooks |

## Why not merge everything into a generic monitoring project?

The phishing report supplies a realistic trigger and forces an evidence-based decision. A generic dashboard without that trigger would show availability mechanics but not incident judgement. Conversely, a phishing-only report would not show ownership, service health, change control, or recovery. The bridge keeps both halves connected and gives each role a reason to participate.

## Boundary to a future Project 6

A future extension can expand the same operating model into a multi-service enterprise platform with web/API/database dependencies, deployment rollback, backup/restore, patching, SLOs, and broader network operations. This lab remains the incident bridge that proves how security and IT operations collaborate.

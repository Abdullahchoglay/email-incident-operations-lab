# Email Incident Operations Lab execution plan

This project is designed as one investigation that moves through five deliberate stages. The stages explain why the repository contains email evidence, response code, operations records, and VM telemetry together.

## Stage 1 — Report intake and evidence triage

The analyst receives a reported email, preserves the raw message and headers, evaluates SPF/DKIM/DMARC alignment, correlates mail/DNS/endpoint evidence, and records verdict, severity, confidence, assumptions, and verdict-changing evidence.

Cases 001–004 form a decision ladder: benign authenticity, malicious attempt without interaction, click without confirmed submission, and confirmed OAuth/mailbox compromise.

## Stage 2 — Local control-plane execution

The executable layer accepts inert messages through smtp4dev and Mailpit, records a loopback event ledger, performs local response actions through PowerShell and Python, and verifies state parity and evidence hashes.

## Stage 3 — Cross-team operations bridge

The same incident is handed across SOC, NOC, application administration, systems administration, infrastructure administration, and incident leadership. The operations runner tests queue health, identity dependency, application drift, DNS/routing, certificate metadata, business validation, failed response, rollback, and recovery.

## Stage 4 — Isolated infrastructure boundary

The existing `AD-DC01` and `Wazuh-Primary` VirtualBox labs are started on the private `AD-LAB` network. VM lifecycle and network-boundary evidence are captured, the VMs are stopped, and the original Wazuh NAT state is restored.

## Stage 5 — Assurance and handoff

Independent verifiers check the case response, operations evidence, VM evidence, hashes, link safety, secret scans, and repository structure. The final handoff contains a single release manifest, evidence index, walkthrough, screenshots, and limitations.

This ordering is intentional: technical evidence comes before operational action, operational action comes before infrastructure exercise, and verification comes before publication.

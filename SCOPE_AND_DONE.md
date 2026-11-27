# Scope, assumptions, and definition of done

## Scope

This lab models the first-response workflow after an employee reports a suspicious email:

1. Preserve the message and key headers.
2. Assess sender authentication and domain alignment.
3. Correlate available mail, DNS, and endpoint telemetry.
4. Build a UTC timeline.
5. Decide verdict, severity, confidence, and immediate response.
6. State what additional evidence would change the decision.

The four cases intentionally cover a decision ladder: a benign message that looks suspicious, a malicious attempt with no interaction evidence, a malicious message with a recorded click but no confirmed credential submission, and a confirmed OAuth/mailbox compromise that requires containment.

The executable extension follows the same incident into operations. It tests NOC ownership, application/identity dependency handling, systems evidence, infrastructure checks, change control, rollback, and recovery verification.

## Explicit non-goals

- No real mailbox access or message sending
- No credential harvesting, credential testing, or phishing-kit code
- No opening, resolving, or downloading from suspicious URLs
- No cloud trial, paid account, or external network dependency; the executable layer uses only local loopback services and the private AD-LAB VM network
- No claims that synthetic logs prove activity outside the fictional scenario

## Evidence model

- **Observed:** directly present in a supplied synthetic artifact, quoted with a filename and timestamp.
- **Assumption:** an interpretation needed to connect artifacts, clearly labeled and kept minimal.
- **Unknown:** not present in the evidence set; do not silently fill the gap.

All timestamps are UTC and all hostnames, IPs, addresses, message IDs, and URLs are fictional. Domains are reserved examples.

## Definition of done

- [x] A concise README explains purpose, safety boundary, cases, and local workflow.
- [x] A reusable triage checklist covers headers, authentication, correlation, timeline, verdict, confidence, response, and escalation.
- [x] Three cases include raw synthetic headers plus mail, DNS, and endpoint evidence where applicable.
- [x] Each case has a timeline, observed-vs-assumed section, verdict, confidence, response, and verdict-changing evidence.
- [x] Sanitized screenshots are clearly watermarked as synthetic and inert.
- [x] A comparative analysis, exercise set, answer key, ATT&CK mapping, and portfolio talking points make the analyst skill visible.
- [x] A normalized offline event set and PowerShell summary tool demonstrate repeatable evidence handling.
- [x] The visual pack includes 45 PNG screenshots plus SVG source cards, including Case 004 response proof, nine local-execution/integration proof cards, fourteen operations-bridge evidence cards, and three existing-VM hands-on cards.
- [x] A self-contained offline HTML briefing provides a reviewer-friendly presentation layer with no external resources.
- [x] Business operations, role/approval gates, communication templates, metrics, cloud-tool mappings, detection logic, and tabletop injects are included.
- [x] Research and benchmark notes document the authoritative guidance and public-project patterns used to improve the lab.
- [x] Synthetic STIX 2.1 interchange, Sigma-style detections, advanced edge-case scenarios, and a capstone assessment are included.
- [x] Case 004 demonstrates simulation-only containment with before/after state, action transcript, SHA-256 evidence manifest, verification assertions, and production-system mapping.
- [x] The local executable layer demonstrates real local SMTP acceptance, loopback event ingestion, benign endpoint process evidence, PowerShell/Python responder parity, and independent verification.
- [x] The operations bridge demonstrates eight local or explicitly simulated scenarios: SMTP backlog/recovery, identity degradation/recovery, Case 004 containment, DNS/routing fault, configuration drift, certificate warning, benign business validation, and failed response with rollback/retry.
- [x] Role-specific service catalog, dependency map, alert rules, escalation matrix, runbooks, change records, rollback records, command output, evidence hashes, and an independent operations verifier are included.
- [x] Existing VirtualBox `AD-DC01` and `Wazuh-Primary` VMs were started on the private `AD-LAB` network, observed, stopped, and independently verified with the original NAT state restored.
- [x] An offline validation script checks the lab structure and link safety.
- [x] A GitHub-ready handoff and LinkedIn draft are included.
- [x] No external publishing or external network activity is performed; runtime services are loopback-only.

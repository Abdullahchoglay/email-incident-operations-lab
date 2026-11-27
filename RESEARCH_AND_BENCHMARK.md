# Research and benchmark notes

This lab was expanded against current public guidance and common public training-project patterns. The source list is intentionally rendered as `hxxps://` so this repository remains inert; open the sources manually only if you choose to research further.

## Authoritative guidance reviewed

| Source | Useful pattern adopted |
|---|---|
| NIST SP 800-61 Rev. 3 (April 2025), `hxxps://csrc.nist.gov/pubs/sp/800/61/r3/final` | Treat incident response as part of broader risk management; preserve preparation, detection, response, and recovery outcomes. |
| Microsoft phishing investigation playbook, `hxxps://learn.microsoft.com/en-us/security/operations/incident-response-playbook-phishing` | Start with Message-ID; scope all recipients and delivery states; assess clicks, credential exposure, follow-on identity/endpoint activity; contain, recover, and improve. |
| Microsoft malicious-email investigation, `hxxps://learn.microsoft.com/en-us/microsoft-365/security/office-365-security/investigate-malicious-email-that-was-delivered` | Distinguish delivered, blocked, quarantined, released, deleted, and post-delivery remediation states. |
| Microsoft email analysis and clustering, `hxxps://learn.microsoft.com/en-us/defender-office-365/email-analysis-investigations` | Cluster related messages because campaigns rarely consist of one identical email; account for mutated subjects, URLs, and delivery locations. |
| MITRE ATT&CK T1566.002 and T1204.001, `hxxps://attack.mitre.org/techniques/T1566/002/` and `hxxps://attack.mitre.org/techniques/T1204/001/` | Map only evidence-supported behavior; separate spearphishing-link delivery from user execution. |
| IETF DMARC RFC 7489, `hxxps://datatracker.ietf.org/doc/html/rfc7489` | Compare the visible From domain with aligned SPF/DKIM identifiers; authentication is a signal, not proof of business legitimacy. |
| CISA phishing guidance, `hxxps://www.cisa.gov/sites/default/files/2025-03/Phishing%20Guidance%20-%20Stopping%20the%20Attack%20Cycle%20at%20Phase%20One%20508.pdf` | Report quickly, stop the attack cycle early, and use endpoint/identity controls alongside email controls. |
| OASIS STIX 2.1 documentation, `hxxps://oasis-open.github.io/cti-documentation/stix/intro` | Represent indicators, observations, notes, and relationships as machine-readable CTI rather than a flat IOC list. |
| Sigma rule documentation, `hxxps://sigmahq.io/docs/basics/rules.html` | Use portable YAML detections with logsource, selections, conditions, false positives, and severity. |
| Microsoft Entra emergency access, `hxxps://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access` | Block the user and revoke refresh tokens/sessions, while recognizing application-issued sessions may require separate handling. |
| Microsoft Defender response actions, `hxxps://learn.microsoft.com/defender-endpoint/respond-machine-alerts` | Isolate a device, collect an investigation package, confirm action status, and consider business-impact safeguards. |
| Exchange message trace and rules, `hxxps://learn.microsoft.com/powershell/module/exchange/get-messagetracev2` and `hxxps://learn.microsoft.com/en-us/powershell/module/exchange/remove-inboxrule` | Scope messages by Message-ID and time window; inspect before removing mailbox persistence. |

## Local tool selection

The executable layer uses the smallest tool set that gives realistic control-plane behavior without cloud accounts:

| Tool | Selection rationale | Role in this project |
|---|---|---|
| smtp4dev, `hxxps://github.com/rnwood/smtp4dev` | Windows-friendly local SMTP server with UI, API, MIME inspection, session logging, and mailbox support | Primary local message receipt and purge surface |
| Mailpit, `hxxps://mailpit.axllent.org/docs/` | Single-binary SMTP capture with search, raw-message view, and REST API | Secondary mail sink used for portability comparison |
| Keycloak, `hxxps://www.keycloak.org/documentation` | Open-source OIDC/OAuth identity server with standard protocol support | Local identity comparison alongside the deterministic loopback harness |
| Velociraptor, `hxxps://docs.velociraptor.app/docs/overview/` | Endpoint monitoring, collection, VQL artifacts, and response automation | Offline artifact replay compared with Sysmon/Wazuh; never isolate the real workstation |
| MISP, `hxxps://www.misp-project.org/features/` | Structured CTI, correlation, sightings, REST API, and STIX interoperability | Offline export/import comparison; no server or sharing required |
| OpenCTI, `hxxps://docs.opencti.io/` | Rich CTI knowledge graph and connector ecosystem | Represented by an offline projection; no server or connector is required |

The implemented design uses smtp4dev, Mailpit, Python standard-library services, PowerShell, Keycloak, VirtualBox, STIX, Sigma, and offline CTI projections. That keeps the run reproducible on Windows without Docker while making each production analogue explicit.

## Benchmark against common public projects

Public training rooms and GitHub portfolio projects commonly include header inspection, IOC extraction, screenshots, and a short incident report. Those are useful foundations, but often omit:

- recipient-wide campaign scoping and delivery-state changes;
- explicit negative-evidence boundaries and evidence confidence;
- downstream identity, OAuth consent, mailbox-rule, or session checks;
- approval gates and business-owner communication;
- measurable time-to-detect, time-to-verdict, time-to-purge, and false-positive cost;
- a repeatable offline dataset rather than one narrative sample.
- interoperable CTI and portable detection content.

This lab deliberately adds those dimensions while keeping the artifacts safe and synthetic.

## Design decision

The lab keeps three core cases because they form a clean decision ladder: benign authenticity, malicious attempt without exposure, and user interaction without confirmed submission. Instead of adding unrelated cases, the project adds comparative matrices, campaign-scope exercises, operational templates, and a tabletop extension so the same three cases can be reused at analyst, lead, and business-owner levels.

## Research boundaries

This is a curated benchmark, not a claim to have exhaustively reviewed every project on the internet. The implementation prioritizes primary guidance and reproducible defensive value over copying any single vendor workflow.

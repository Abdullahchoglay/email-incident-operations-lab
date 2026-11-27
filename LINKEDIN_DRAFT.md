# LinkedIn draft

Built a local phishing-email triage and incident-investigation lab for my cybersecurity portfolio.

The lab uses four fictional, inert cases to practice the full analyst workflow: a legitimate invoice that looks suspicious, a credential-phishing attempt with no user interaction, a phishing email with a recorded click but no confirmed credential submission, and a confirmed OAuth/mailbox compromise. The same design preserves before/after state, action transcripts, SHA-256 evidence hashes, independent verification, local smtp4dev/Mailpit delivery, a loopback control plane, independent PowerShell/Python responders, normalized events, STIX/Sigma content, ATT&CK mapping, business metrics, tabletop exercises, and an offline briefing.

The lab is designed as a security-to-operations bridge rather than a single-message exercise. Its operations workflow demonstrates NOC alert ownership and SLA escalation, application-admin OAuth/configuration review, systems-admin endpoint triage, infrastructure-admin SMTP/DNS dependency checks, change records, rollback, and independent recovery verification. Eight local or explicitly labelled synthetic scenarios cover queue backlog/recovery, identity degradation, Case 004 containment, routing failure, configuration drift, certificate warning, benign business validation, and failed response with retry.

The project is intentionally safe: reserved example domains, synthetic control-plane events, local-only SMTP and HTTP services, no real inbox data, no credential collection, no live links, and no cloud account required. The executable layer demonstrates local orchestration and verification; it does not claim to be a production tenant.

The same workflow uses the existing VirtualBox `AD-DC01` and `Wazuh-Primary` lab VMs on their private `AD-LAB` network, captures lifecycle and network-boundary evidence, and restores the original adapter state after the run. This provides a real Windows/Linux operations boundary without touching a production network or using guest credentials.

#cybersecurity #incidentresponse #phishing #soc #blueteam

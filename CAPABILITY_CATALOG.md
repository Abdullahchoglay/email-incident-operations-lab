# Capability catalog

This catalog describes the complete lab as one intentional capability set.

| Capability | Demonstrated by | Boundary |
|---|---|---|
| Email triage | Header/authentication review, correlation, timeline, verdict | Fictional messages and reserved domains |
| Incident response | Case 004 containment, response parity, evidence hashes | Local/simulated controls, not a cloud tenant |
| NOC operations | Queue health, alert ownership, SLA and escalation | One local workstation and fixture services |
| Application administration | OIDC/OAuth scope review, drift, change and rollback | Keycloak/loopback fixtures only |
| Systems administration | Endpoint evidence, process context, triage state | Benign process markers; no malware or host isolation |
| Infrastructure administration | SMTP/DNS dependency, route fault, certificate warning | Synthetic network/certificate faults |
| Virtualization | AD-DC01/Wazuh-Primary lifecycle on AD-LAB | No guest login or guest configuration changes |
| Detection and CTI | Sigma-style rules and STIX/MISP/OpenCTI projections | Offline, unpublished, synthetic indicators |
| Assurance | Independent verifiers, hashes, link and secret scans | Evidence is local and portfolio-oriented |

The project is intentionally broad because a reported email is a cross-team operational signal. Each capability answers a different question in the same incident lifecycle.

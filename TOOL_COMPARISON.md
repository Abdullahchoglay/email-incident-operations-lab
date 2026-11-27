# Real-world tool comparison

This is a comparison of control-plane capabilities, not a claim that a local tool is equivalent to a production tenant.

| Investigation capability | Production examples | Local comparison | What this lab proves |
|---|---|---|---|
| Mail receipt and raw-message review | Exchange Online, Defender for Office 365, Google Workspace | smtp4dev and Mailpit | SMTP acceptance, Message-ID preservation, recipient scope, raw EML handling |
| Message trace and remediation | Exchange message trace, Google investigation tool | smtp4dev local API plus preserved evidence | Searchable local message inventory and verified purge |
| Identity and consent | Entra ID, Google Identity, Okta | Loopback OIDC-style harness and Keycloak fixture | Consent, token, session, and revocation state transitions |
| Endpoint visibility | Defender for Endpoint, CrowdStrike, SentinelOne | Sysmon/Wazuh evidence, benign local process event, and Velociraptor-style replay | Endpoint evidence is correlated without executing malware |
| CTI | MISP, OpenCTI, commercial TIPs | STIX 2.1 bundle and offline MISP-style mapping | Indicators, observations, relationships, and sightings are portable |
| Detection | Sentinel KQL, Splunk SPL, Elastic | Sigma rules plus translation notes | Detection intent survives platform changes |
| Response | SOAR, Defender actions, Exchange remediation | PowerShell and Python responders | Idempotence, parity, evidence hashes, and independent verification |
| Operations ownership | NOC/ITSM alerting, service catalog, change and rollback workflow | `ops/` catalog plus local operations runner and verifier | Role handoff, SLA context, change records, rollback, and recovery evidence |
| VM/network boundary | Hyper-V/VMware private lab, AD/DNS, Wazuh manager | Existing VirtualBox `AD-DC01` + `Wazuh-Primary` on `AD-LAB` | Real VM lifecycle, private-network observation, safe teardown and adapter restoration |

## Why smtp4dev is primary

The Windows build uses smtp4dev because it provides a local SMTP listener, UI, API, MIME inspection, and session visibility without a cloud account. Mailpit remains an excellent single-binary alternative for a second run. Sources: `hxxps://github.com/rnwood/smtp4dev` and `hxxps://mailpit.axllent.org/docs/`.

## Why the identity service is intentionally small first

Keycloak is the stronger production-like OIDC comparison, but it adds a server runtime and a larger attack surface. The lab keeps the small loopback Python harness for deterministic replay and uses a separately verified Keycloak fixture realm without changing the case schema.

## Comparison result

The same Case 004 disposition is reached through two independent response implementations:

- PowerShell changes local control state and requests a local smtp4dev purge.
- Python performs the same control-plane actions through the local adapter.
- `verify_live.py` compares the functional after-state, evidence hashes, and loopback guard.
- `compare_mailpit.py` sends the same EML through Mailpit, observes one message through its REST API, purges it, and verifies zero messages remain.
- `keycloak_setup.py` creates and verifies a local `case004` OIDC realm, client, fixture user, and discovery document.
- `velociraptor_replay.py` applies a Velociraptor-style artifact projection offline; the official binary is hash-verified but not elevated or installed as a service.
- `cti_interop.py` emits offline MISP-style and OpenCTI-style projections from the STIX bundle without publishing.

Observed local actions are not silently mixed with simulated events. The dashboard labels each event as `OBSERVED_LOCAL_ACTION` or `SIMULATED`, and redacts the fixture token in the visible view.

The operations bridge deliberately uses a small local event model before introducing a heavyweight monitoring stack. The same `service`, `owner`, `severity`, `state`, `dependency`, `change_id`, and `rollback_id` fields can be exported to a NOC platform, Prometheus/Grafana, Zabbix, or an ITSM system without changing the investigation logic.

The VirtualBox layer is an execution boundary, not a claim that the host is an enterprise network. The runner disconnects the Wazuh NAT cable during the run, uses the existing `AD-LAB` internal network, records VM lifecycle evidence, and restores the original adapter state.

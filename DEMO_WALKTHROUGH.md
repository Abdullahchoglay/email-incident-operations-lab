# Ten-minute portfolio demo walkthrough

Use this sequence when presenting the project:

1. Open `README.md` and explain the four-case decision ladder.
2. Open `OPERATIONS_BRIDGE.md` and explain why the email is intentionally the trigger for a cross-team operating model.
3. Run `live-local/run_all.ps1` and point out local SMTP acceptance, inert reserved domains, Mailpit comparison, and the loopback-only guard.
4. Show smtp4dev with the message present, then show response proof after purge.
5. Open the local control-plane dashboard and distinguish `OBSERVED_LOCAL_ACTION` from `SIMULATED` events.
6. Show `live-local/runs/operations/alert-queue.json` and the NOC alert card: priority, owner, SLA, and escalation.
7. Show the OAuth/configuration and endpoint evidence cards to explain application-admin and systems-admin work.
8. Show the DNS/infrastructure, change-approval, and rollback cards to explain infrastructure-admin and incident-lead work.
9. Show the existing-VM topology, lifecycle, and network-safety cards. Explain that `AD-DC01` and `Wazuh-Primary` were actually started on `AD-LAB`, then stopped with the NAT state restored.
10. Show the Keycloak proof, Mailpit comparison, Velociraptor replay, and STIX/MISP/OpenCTI interoperability cards.
11. Run `live-local/verify_live.py`, `live-local/verify_operations.py`, and `live-local/verify_vm_lab.py`, finishing on three independent verification passes.

## Interview talking point

“I did not treat a suspicious email as a single-message problem. I preserved the message, correlated mail, identity, mailbox, endpoint, and infrastructure evidence, handed the incident across SOC, NOC, application, systems, and infrastructure roles, separated observed from simulated facts, executed two independent local responders, and verified both containment and operational recovery. The production mappings show how the same evidence would translate to Exchange, Entra, Defender, MISP, SOAR, and IT operations workflows.”

The walkthrough intentionally avoids live links, real credentials, external publishing, and production control-plane actions.

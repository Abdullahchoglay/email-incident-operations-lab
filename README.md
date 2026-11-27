# Project 5 — Phishing Email Triage and Incident Operations Lab

An offline, portfolio-ready lab that starts with a reported email and ends with verified recovery across security, NOC, application, systems, and infrastructure roles.

## The design

The project is one staged investigation, not a collection of unrelated tools:

```text
reported email → evidence triage → local response → operations bridge → isolated VM boundary → verified handoff
```

The email is the trigger because it creates a realistic cross-team decision. SOC analysts determine what happened; NOC analysts track priority and service impact; application administrators review identity and configuration; systems administrators correlate endpoint evidence; infrastructure administrators validate mail, DNS, networking, and recovery.

The complete sequence is documented in [`EXECUTION_PLAN.md`](EXECUTION_PLAN.md), with a reviewer-friendly evidence map in [`EVIDENCE_INDEX.md`](EVIDENCE_INDEX.md) and a release summary in [`RELEASE_MANIFEST.json`](RELEASE_MANIFEST.json).

## Case ladder

| Case | Scenario | User interaction | Verdict |
|---|---|---:|---|
| 001 | Legitimate invoice that looks suspicious | None observed | Benign / legitimate |
| 002 | Credential-phishing email | No interaction evidence | Malicious attempt; no confirmed impact |
| 003 | Phishing email | Click recorded; no submission evidence | Attempted credential theft; no confirmed submission |
| 004 | OAuth/mailbox compromise | Click, token issuance, sign-in, forwarding rule | Confirmed compromise; containment verified |

Every case includes headers, sender-authentication interpretation, correlated evidence, a UTC timeline, observed/assumed/unknown boundaries, verdict, confidence, response, and evidence that would change the decision.

## Executable investigation

Run from `live-local/`:

```powershell
pwsh -NoProfile -File .\run_all.ps1
```

The runner performs the complete sequence:

1. accepts inert mail through smtp4dev and Mailpit on loopback;
2. seeds and responds to Case 004;
3. verifies PowerShell/Python response parity and evidence hashes;
4. executes eight operational scenarios covering queue health, identity dependency, Case 004 containment, DNS/routing, configuration drift, certificate warning, business validation, and failed-response retry;
5. starts the existing `AD-DC01` and `Wazuh-Primary` VirtualBox labs on the private `AD-LAB` network when available;
6. records VM lifecycle and network-boundary evidence, restores the original Wazuh NAT state, and verifies teardown;
7. renders the full evidence pack and writes `RELEASE_MANIFEST.json`.

The automated VM phase deliberately avoids guest logins. A separate operator-assisted capture (`live-local/capture_guest_session.ps1`) recorded a sanitized Windows Server desktop after the owner unlocked `AD-DC01` manually. No guest account, AD object, Wazuh setting, or password was created or written by the host.

All local actions are bounded to loopback services or the existing private VM network. Guest interaction is limited to the owner-assisted desktop observation described above; configuration changes remain out of scope.

## Evidence and skills

- [Evidence index](EVIDENCE_INDEX.md) maps portfolio claims to raw artifacts.
- [Role skills matrix](ROLE_SKILLS_MATRIX.md) maps each role to evidence, screenshots, tools, analogues, and limitations.
- [Operations bridge rationale](OPERATIONS_BRIDGE.md) explains why the project crosses SOC, NOC, application, systems, and infrastructure work.
- [VM lab boundary](VM_LAB_BOUNDARY.md) documents the real VirtualBox lifecycle evidence and safety controls.
- [Operator walkthrough](OPS_OPERATOR_WALKTHROUGH.md) gives the presentation sequence.
- [Capability catalog](CAPABILITY_CATALOG.md) summarizes the complete skill set.
- [Screenshot index](SCREENSHOTS.md) lists the sanitized PNGs plus source cards.

## Safety boundary

The artifacts are fictional and inert. The executable layer performs bounded local actions, while deliberately simulated identity, DNS/routing, certificate, and application faults remain labelled as synthetic. No real inbox, credential, cloud tenant, paid account, external email, live suspicious link, credential-collection page, host firewall rule, host route, or production system is used.

The Wazuh VM's NAT cable is disconnected during the VM run and restored afterward. Temporary services and VMs are stopped after validation.

## Repository map

```text
project-5-phishing-triage-lab/
├── README.md / EXECUTION_PLAN.md / EVIDENCE_INDEX.md / RELEASE_MANIFEST.json
├── CAPABILITY_CATALOG.md / ROLE_SKILLS_MATRIX.md / OPS_OPERATOR_WALKTHROUGH.md
├── cases/                         # four investigation cases and raw evidence
├── ops/                           # service catalog, dependencies, alerts, runbooks
├── live-local/                    # executable local and VM workflows
│   ├── run_all.ps1
│   ├── operations_runner.py / verify_operations.py
│   ├── vm_lab_runner.py / verify_vm_lab.py
│   ├── runs/operations/ / runs/vm-lab/
│   └── screenshots/operations/
├── threat-intel/ / detections/    # portable CTI and detection content
├── tools/                         # validation, rendering, summaries, response proof
├── offline-report.html
└── github-ready/                  # sanitized local handoff copy
```

## Validation and handoff

Run `tools/validate_lab.ps1` for structure and inert-link checks. The executable verifiers are `live-local/verify_live.py`, `live-local/verify_operations.py`, and `live-local/verify_vm_lab.py`. This repository contains the sanitized handoff copy and remains private until you choose to make it public; no production service or external data source is required.

For repository hygiene, see [`PUBLISH_CHECKLIST.md`](PUBLISH_CHECKLIST.md), [`CONTRIBUTING.md`](CONTRIBUTING.md), and [`SECURITY.md`](SECURITY.md). A GitHub Actions workflow runs the static validators, evidence checks, and VM-boundary verification on Windows runners without starting local services.

See [`LINKEDIN_DRAFT.md`](LINKEDIN_DRAFT.md) for the portfolio summary and [`LICENSE`](LICENSE) for the MIT license.


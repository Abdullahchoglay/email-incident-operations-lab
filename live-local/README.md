# Case 004 — local executable lab

This folder is the executable companion to the deterministic phishing-to-operations lab. It uses real local SMTP servers (smtp4dev and Mailpit), a loopback-only control-plane service, Python and PowerShell responders, local OS/HTTP/TCP probes, eight role-based operations scenarios, and independent verifiers.

When VirtualBox and the existing `AD-DC01` and `Wazuh-Primary` VMs are available, `run_all.ps1` performs the hands-on VM phase. It temporarily disconnects Wazuh's NAT cable, starts both VMs on the private `AD-LAB` network, records lifecycle evidence, stops them, and restores the original adapter state. The optional operator-assisted `capture_guest_session.ps1` captures one sanitized guest screen while a VM is already running; it does not create accounts or change guest configuration.

## Safety boundary

- All services bind to `127.0.0.1`.
- The message uses `example.com`, `example.net`, and `example.org` reserved domains.
- The message contains an inert host/path as text; the lab never opens it or performs DNS resolution.
- No real inbox, cloud identity, credentials, endpoint isolation, or external API is used.
- A manual Windows sign-in may be performed by the owner for the supplemental guest screenshot; the password is never recorded in the lab.
- Endpoint activity is a benign local `cmd.exe /c echo` marker and a recorded event, not malware.
- Identity outage, DNS/routing fault, certificate expiry, and application drift are synthetic fixture faults and are labelled as such.

## What is genuinely observed

The run observes local SMTP acceptance, the raw `.eml` saved to disk, HTTP event ingestion, a local process exit code, state changes, action logs, hashes, and verification results. OAuth, sign-in, mailbox-rule, and endpoint-compromise events are deliberately labeled simulated control-plane events.

## Run

From this directory:

```powershell
pwsh -NoProfile -File .\run_all.ps1
```

The runner starts/uses smtp4dev on loopback port `2525`, Mailpit on `1026/8026`, and the control plane on loopback port `8765`. It sends inert local messages, creates the Case 004 evidence timeline, runs both responders, runs the Mailpit comparison, executes the eight operations scenarios, verifies all outputs, and renders 14 operations evidence cards.

## Outputs

- `runtime/` — service logs, local events, and run metadata.
- `baseline/` — preserved evidence before containment.
- `runs/powershell/` and `runs/python/` — independent response outputs.
- `runs/operations/` — timestamped scenario events, alerts, escalations, changes, rollbacks, command output, hashes, and verification.
- `runs/vm-lab/` — existing-VM state, lifecycle events, VirtualBox commands, guest properties, hashes, and independent verification.
- `screenshots/` — sanitized proof cards showing observed local actions, labelled synthetic faults, and verification.

To capture a supplemental guest desktop after manually unlocking `AD-DC01`:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\capture_guest_session.ps1
```

The script writes a PNG, metadata, and SHA-256 hash under `runs/vm-lab/`. It requires the VM to be running and leaves guest configuration untouched.

The production analogue is documented separately in `PRODUCTION_MAPPING.md`; this folder does not pretend that local state is Microsoft 365, Entra ID, Defender, or a corporate endpoint.

## Mail-sink comparison

Mailpit is also installed locally on loopback ports `1026` and `8026`. Run `python compare_mailpit.py` to send the same inert EML through a second SMTP implementation, query its API, delete the local message set, and verify that no message remains. The result is written to `runtime/mailpit-comparison.json`.

The operations bridge can be reviewed independently with `python verify_operations.py`. The scenario design and role boundaries are documented in the repository-level `OPERATIONS_BRIDGE.md` and `ROLE_SKILLS_MATRIX.md`.

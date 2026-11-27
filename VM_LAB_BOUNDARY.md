# Email Incident Operations Lab — existing-VM hands-on layer

The local executable lab now uses the existing VirtualBox environments on the Windows PC instead of downloading new operating systems:

- `AD-DC01` — Windows Server domain controller/DNS fixture;
- `Wazuh-Primary` — Ubuntu Wazuh manager fixture;
- `AD-LAB` — the existing internal VirtualBox network;
- existing recovery snapshots — verified before the run.

## What was actually performed

`live-local/vm_lab_runner.py`:

1. inspected the registered VMs and their snapshots;
2. recorded the original VM state and network adapters;
3. disconnected the Wazuh VM's NAT cable for the run;
4. started both VMs headlessly;
5. observed both VMs running on `AD-LAB`;
6. captured VirtualBox state and guest-property evidence;
7. shut both VMs down;
8. restored the Wazuh NAT cable to its original state;
9. verified that both VMs were powered off and evidence hashes matched.

This is genuine local virtualization evidence, but it is intentionally narrower than changing AD/Wazuh configuration. The automated runner does not use guest credentials, modify host firewall/routing, create accounts, install agents, or connect the lab to an external switch. The owner later unlocked `AD-DC01` manually and the host captured one sanitized desktop image with `capture_guest_session.ps1`; that supplemental observation is clearly separated from automated evidence. VirtualBox Guest Control was not ready, so no guest command or account creation was attempted.

## Why this strengthens the portfolio

The original project proved local SMTP, HTTP, TCP, PowerShell, response, and evidence workflows. The VM layer adds host separation and an actual Windows/Linux operations boundary. That makes the role story more credible:

- NOC can reason about service/VM availability;
- systems administrators can identify the Windows endpoint and domain-controller boundary;
- infrastructure administrators can reason about private networking and lifecycle recovery;
- SOC analysts can correlate the VM evidence with the email incident record;
- application administrators can keep identity and service dependencies separate from the host.

## Re-run

```powershell
python .\vm_lab_runner.py
python .\verify_vm_lab.py
pwsh -NoProfile -File .\render_vm_lab_screenshots.ps1
```

The complete `run_all.ps1` invokes this layer automatically when `VBoxManage.exe` and both existing VMs are available. On another computer it records a safe `SKIPPED` result instead of creating or downloading a VM.

## Evidence

- `live-local/runs/vm-lab/before-state.json`
- `live-local/runs/vm-lab/running-state.json`
- `live-local/runs/vm-lab/after-state.json`
- `live-local/runs/vm-lab/commands.json`
- `live-local/runs/vm-lab/events.jsonl`
- `live-local/runs/vm-lab/operator-transcript.txt`
- `live-local/runs/vm-lab/evidence-hashes.json`
- `live-local/runs/vm-lab/verification-report.json`
- `live-local/screenshots/operations/15-vm-topology.png`
- `live-local/screenshots/operations/16-vm-lifecycle.png`
- `live-local/screenshots/operations/17-vm-network-safety.png`
- `live-local/capture_guest_session.ps1`
- `live-local/runs/vm-lab/guest-session-AD-DC01.png`
- `live-local/runs/vm-lab/guest-session-AD-DC01.json`
- `live-local/screenshots/operations/18-vm-guest-session.png`

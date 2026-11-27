# Email Incident Operations Lab operator walkthrough

## Start

From `live-local/` run:

```powershell
pwsh -NoProfile -File .\run_all.ps1
```

The runner starts smtp4dev, Mailpit, and the loopback control plane; seeds Case 004; executes the PowerShell and Python responders; runs the Mailpit comparison; executes eight operations scenarios; verifies them; and renders the evidence cards.

## Read the evidence in operational order

1. `runs/operations/before-state.json` — baseline service and Case 004 state.
2. `runs/operations/events.jsonl` — UTC event ledger with role, outcome, and evidence state.
3. `runs/operations/alert-queue.json` — NOC-facing priority and ownership.
4. `runs/operations/escalation-record.json` — cross-team handoffs.
5. `runs/operations/change-records.json` and `rollback-records.json` — approved actions and reversibility.
6. `runs/operations/after-state.json` — service and scenario result summary.
7. `runs/operations/verification-report.json` — independent assertions.
8. `screenshots/operations/` — sanitized evidence cards for portfolio presentation.

## Scenario interpretation

The SMTP backlog, local API purge, local HTTP/TCP probes, and retry are observed local actions. Identity outage, DNS/routing fault, certificate expiry, and app drift are deliberately labelled synthetic or simulated. The analyst must not collapse those evidence states into one claim.

## Stop

```powershell
pwsh -NoProfile -File .\stop_local_services.ps1
```

The stop script terminates only the lab's named local services. It does not change Windows firewall, routes, DNS, accounts, or security policy.

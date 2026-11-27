# Evidence index

Use this page to review the project without reading every file.

| Claim | Evidence location | State |
|---|---|---|
| Header and authentication analysis | `cases/case-00*/evidence/`, `cases/case-00*/investigation.md` | Synthetic training evidence |
| Case 004 containment | `cases/case-004-confirmed-account-compromise/artifacts/` | Simulation with independent verification |
| Local mail acceptance and purge | `live-local/baseline/`, `live-local/runtime/mailpit-comparison.json`, `live-local/runs/python/` | Observed local action |
| Cross-team operational scenarios | `live-local/runs/operations/` | Mixed: observed local and labelled synthetic fixtures |
| NOC alerts and handoffs | `live-local/runs/operations/alert-queue.json`, `escalation-record.json` | Observed local record generation |
| Change and rollback | `live-local/runs/operations/change-records.json`, `rollback-records.json` | Observed local record generation |
| Existing VM lifecycle | `live-local/runs/vm-lab/` | Observed local VirtualBox action |
| VM topology and safety | `live-local/screenshots/operations/15-vm-topology.png`, `17-vm-network-safety.png` | Observed local evidence card |
| Owner-assisted guest observation | `live-local/runs/vm-lab/guest-session-AD-DC01.json`, `guest-session-AD-DC01.png` | Observed local desktop capture; no guest change |
| Portable detection and CTI | `detections/`, `threat-intel/` | Synthetic portable content |
| Final validation | `RELEASE_MANIFEST.json`, verifier reports, `validate_lab.ps1` | Release evidence |

Raw evidence remains authoritative. Screenshots summarize evidence; they do not replace the raw files or verifier output.

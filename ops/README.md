# Operations bridge artifacts

These files define the service-ownership and operational vocabulary used by the executable Email Incident Operations scenarios. They are intentionally small enough to inspect without a monitoring platform.

- `service-catalog.yml` — services, owners, health endpoints, and evidence boundaries.
- `dependency-map.json` — the incident path from email intake to recovery.
- `alert-rules.yml` — portable alert intent and false-positive handling.
- `escalation-matrix.md` — NOC, application, systems, infrastructure, and incident-lead handoffs.
- `runbooks/` — concise response and rollback procedures.

Generated evidence is written to `live-local/runs/operations/` and is not authoritative until `live-local/verify_operations.py` passes.

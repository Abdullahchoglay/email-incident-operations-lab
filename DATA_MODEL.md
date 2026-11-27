# Normalized evidence model

`data/normalized-events.csv` is a small, offline-friendly view of the raw artifacts. It is included to demonstrate repeatable analysis without requiring a SIEM or cloud account.

| Field | Meaning |
|---|---|
| `case_id` | Synthetic case identifier |
| `timestamp_utc` | Normalized event time in UTC |
| `source` | Mail gateway, DNS, endpoint, identity, or reporter |
| `event_type` | Stable event name used for filtering |
| `user` / `host` | Synthetic principal and asset context |
| `indicator` | Message ID, host, or inert URL token |
| `outcome` | Pass, fail, blocked, none, or disposition |
| `evidence_state` | Observed, assumed, or unknown |
| `notes` | Short analyst context; not a replacement for raw evidence |

The normalized file is an index, not authoritative proof. The raw artifacts under each case remain the source of truth.

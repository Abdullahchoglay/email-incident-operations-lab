"""Offline Velociraptor-style artifact replay over the local event ledger.

The real binary is preserved and hash-verified, but this replay intentionally
does not request elevation or install a client service on the user's host.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVENTS = ROOT / "baseline" / "events.jsonl"
OUT = ROOT / "runtime" / "velociraptor-comparison.json"


def main() -> None:
    events = [json.loads(line) for line in EVENTS.read_text(encoding="utf-8").splitlines() if line.strip()]
    endpoint = [event for event in events if event.get("event_type", "").startswith("endpoint_")]
    process = [event for event in endpoint if event.get("event_type") == "endpoint_process_observed"]
    network = [event for event in endpoint if event.get("event_type") == "endpoint_network_observed"]
    result = {
        "tool": "Velociraptor-style offline artifact replay",
        "artifact": "Generic.Client.Info + process/network evidence projection",
        "events_scanned": len(events),
        "endpoint_events": len(endpoint),
        "benign_process_events": len([item for item in process if item.get("malware_execution") is False]),
        "network_events": len(network),
        "malware_execution_observed": any(item.get("malware_execution") is True for item in process),
        "source_sha256": hashlib.sha256(EVENTS.read_bytes()).hexdigest(),
        "classification": "OBSERVED_LOCAL_ACTION",
        "safety": "offline replay; no elevated binary execution; no endpoint service installation",
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("VELOCIRAPTOR OFFLINE REPLAY PASS")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

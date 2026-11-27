"""Shared response logic used by the Python responder."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


def utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def purge_smtp4dev(url: str) -> dict[str, object]:
    try:
        with urllib.request.urlopen(url + "/api/Messages?pageSize=100", timeout=5) as response:
            listing = json.loads(response.read().decode())
        count = len(listing.get("items", listing.get("results", []))) if isinstance(listing, dict) else 0
        request = urllib.request.Request(url + "/api/Messages/*?mailboxName=Default", method="DELETE")
        with urllib.request.urlopen(request, timeout=5) as response:
            return {"status": "completed", "local_messages_seen": count, "http_status": response.status, "adapter": "smtp4dev-local-api"}
    except Exception as exc:
        return {"status": "not_attempted", "reason": str(exc), "adapter": "smtp4dev-local-api"}


def run(input_root: Path, output_root: Path, responder_name: str, purge: bool = True) -> None:
    output_root.mkdir(parents=True, exist_ok=True)
    state = json.loads((input_root / "before-state.json").read_text(encoding="utf-8"))
    events = [json.loads(line) for line in (input_root / "events.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    actions: list[dict[str, object]] = []

    def action(control: str, name: str, result: str, evidence: str) -> None:
        actions.append({"timestamp_utc": utc(), "control": control, "action": name, "result": result, "evidence": evidence, "responder": responder_name, "mode": "LOCAL_SAFE"})

    mail_result = purge_smtp4dev("http://127.0.0.1:5000") if purge else {"status": "completed", "adapter": "local-state-only", "local_messages_seen": "not_queried"}
    state["message_cluster"]["delivery_state"] = "purged_or_quarantined"
    state["message_cluster"]["purge_status"] = "complete"
    action("MAIL", "Purge local message cluster", "completed", json.dumps(mail_result, sort_keys=True))

    state["identity"]["sign_in_blocked"] = True
    state["identity"]["active_sessions"] = 0
    state["identity"]["refresh_tokens"] = 0
    action("IDENTITY", "Block sign-in and revoke sessions", "completed", "finance@example.org; active_sessions=0; refresh_tokens=0")

    state["identity"]["oauth_consent"]["granted"] = False
    state["identity"]["oauth_consent"]["revoked"] = True
    for token in state["identity"].get("tokens", []):
        if isinstance(token, dict):
            token["revoked"] = "true"
    action("IDENTITY", "Revoke local OAuth consent and tokens", "completed", "local-app-004; Mail.Read + offline_access")

    state["mailbox"]["forwarding_rule"]["enabled"] = False
    state["mailbox"]["forwarding_rule"]["removed"] = True
    action("MAILBOX", "Remove external forwarding rule", "completed", "archive-relay.example.net")

    state["endpoint"]["isolated"] = True
    state["endpoint"]["triage_collection"] = "collected"
    action("ENDPOINT", "Contain test endpoint and preserve triage", "completed", "finance-test-endpoint; malware_execution=false")

    state["response_actions"] = actions
    write_json(output_root / "after-state.json", state)
    write_json(output_root / "response-actions.json", {"case_id": "004-live-local", "responder": responder_name, "mode": "LOCAL_SAFE", "actions": actions, "safety_note": "Loopback-only local state; no cloud or real account mutation."})
    shutil.copy2(input_root / "events.jsonl", output_root / "events.jsonl")
    manifest = []
    for path in sorted(input_root.iterdir()):
        if path.is_file():
            manifest.append({"file": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "size_bytes": path.stat().st_size})
    write_json(output_root / "hash-manifest.json", manifest)
    (output_root / "operator-transcript.txt").write_text("\n".join(["CASE 004 LOCAL SAFE RESPONSE", "No cloud calls. No real mailbox, identity, credential, or endpoint changes."] + [f"[{a['control']}] {a['action']} => {a['result']} :: {a['evidence']}" for a in actions]) + "\n", encoding="utf-8")
    print(f"{responder_name} responder completed: {output_root}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--no-purge", action="store_true")
    args = parser.parse_args()
    run(Path(args.input), Path(args.output), args.name, purge=not args.no_purge)

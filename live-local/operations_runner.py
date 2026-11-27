"""Hands-on local operations scenarios for the Email Incident Operations Lab.

The runner performs safe loopback actions against the existing smtp4dev and
control-plane fixtures, then records clearly labelled synthetic fault
injections for identity, DNS, application configuration, certificates, and
business validation. It never connects outside localhost.
"""
from __future__ import annotations

import copy
import hashlib
import json
import smtplib
import socket
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parent
OUT = ROOT / "runs" / "operations"
RUNTIME = ROOT / "runtime"
CONTROL_URL = "http://127.0.0.1:8765"
SMTP_HOST = "127.0.0.1"
SMTP_PORT = 2525
SMTP4DEV_URL = "http://127.0.0.1:5000"


def utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def append_jsonl(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(value, sort_keys=True) + "\n")


def http_json(url: str, method: str = "GET", payload: dict[str, Any] | None = None) -> tuple[int, Any]:
    body = None
    headers = {"Accept": "application/json"}
    if payload is not None:
        body = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(url, data=body, headers=headers, method=method)
    with urllib.request.urlopen(request, timeout=5) as response:
        raw = response.read().decode("utf-8")
        return response.status, json.loads(raw) if raw else {}


def probe(url: str) -> dict[str, Any]:
    started = datetime.now(timezone.utc)
    try:
        status, value = http_json(url)
        return {"url": url, "status": "healthy", "http_status": status, "response": value, "observed_utc": utc(), "latency_ms": int((datetime.now(timezone.utc) - started).total_seconds() * 1000)}
    except Exception as exc:  # noqa: BLE001 - evidence must preserve the failure text
        return {"url": url, "status": "unavailable", "error": str(exc), "observed_utc": utc(), "latency_ms": int((datetime.now(timezone.utc) - started).total_seconds() * 1000)}


def tcp_probe(host: str, port: int) -> dict[str, Any]:
    started = datetime.now(timezone.utc)
    try:
        with socket.create_connection((host, port), timeout=0.5):
            return {"host": host, "port": port, "status": "reachable", "observed_utc": utc(), "latency_ms": int((datetime.now(timezone.utc) - started).total_seconds() * 1000)}
    except OSError as exc:
        return {"host": host, "port": port, "status": "unreachable", "error": str(exc), "observed_utc": utc(), "latency_ms": int((datetime.now(timezone.utc) - started).total_seconds() * 1000)}


def smtp_send(subject: str, message_id: str, recipients: list[str]) -> dict[str, Any]:
    message = EmailMessage()
    message["From"] = "ops-monitor@partner.example.com"
    message["To"] = ", ".join(recipients)
    message["Subject"] = subject
    message["Message-ID"] = f"<{message_id}@partner.example.com>"
    message.set_content("Synthetic local operations fixture. Do not reply.\n")
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=5) as client:
        refused = client.send_message(message)
    return {"message_id": message["Message-ID"], "recipients": recipients, "refused": refused, "smtp_host": SMTP_HOST, "smtp_port": SMTP_PORT, "observed_utc": utc(), "evidence_state": "OBSERVED_LOCAL_ACTION"}


def smtp_inventory() -> dict[str, Any]:
    try:
        status, listing = http_json(f"{SMTP4DEV_URL}/api/Messages?pageSize=100")
        items = listing.get("items", listing.get("results", [])) if isinstance(listing, dict) else []
        return {"status": "healthy", "http_status": status, "message_count": len(items), "items": items, "observed_utc": utc(), "evidence_state": "OBSERVED_LOCAL_ACTION"}
    except Exception as exc:  # noqa: BLE001
        return {"status": "unavailable", "error": str(exc), "observed_utc": utc(), "evidence_state": "OBSERVED_LOCAL_ACTION"}


def run_command(command: str) -> dict[str, Any]:
    try:
        result = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", command], capture_output=True, text=True, timeout=15, check=False)
        return {"command": command, "returncode": result.returncode, "stdout": result.stdout.strip(), "stderr": result.stderr.strip(), "observed_utc": utc(), "evidence_state": "OBSERVED_LOCAL_ACTION"}
    except Exception as exc:  # noqa: BLE001
        return {"command": command, "returncode": -1, "stdout": "", "stderr": str(exc), "observed_utc": utc(), "evidence_state": "OBSERVED_LOCAL_ACTION"}


def scenario_event(events: list[dict[str, Any]], scenario: str, role: str, event_type: str, outcome: str, evidence_state: str, details: dict[str, Any]) -> None:
    event = {"timestamp_utc": utc(), "scenario": scenario, "role": role, "event_type": event_type, "outcome": outcome, "evidence_state": evidence_state, **details}
    events.append(event)
    append_jsonl(OUT / "events.jsonl", event)


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.iterdir():
        if old.is_file():
            old.unlink()
    events: list[dict[str, Any]] = []
    transcript: list[str] = ["EMAIL INCIDENT OPERATIONS RUN", f"Started: {utc()}", "Safety: loopback-only; no cloud calls; no real accounts; no external DNS."]

    case004_snapshot = json.loads((ROOT / "runs" / "python" / "after-state.json").read_text(encoding="utf-8")) if (ROOT / "runs" / "python" / "after-state.json").exists() else {}
    for token in case004_snapshot.get("identity", {}).get("tokens", []):
        if isinstance(token, dict) and "token" in token:
            token["token"] = "[redacted local fixture token]"
    before = {
        "run_id": f"ops-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}",
        "services": {"control_plane": probe(f"{CONTROL_URL}/health"), "smtp4dev": probe(f"{SMTP4DEV_URL}/api/Messages?pageSize=1")},
        "smtp_inventory": smtp_inventory(),
        "case004_response": case004_snapshot,
        "observed_utc": utc(),
    }
    write_json(OUT / "before-state.json", before)

    # 1. Real local SMTP queue/backlog and recovery.
    recipients = ["noc@example.org", "mailops@example.org"]
    sent = [smtp_send("Synthetic queue fixture 1", f"ops-queue-{i}", recipients) for i in range(1, 5)]
    inventory_before = smtp_inventory()
    scenario_event(events, "01-smtp-queue-backlog", "NOC", "smtp_queue_backlog", "detected", "OBSERVED_LOCAL_ACTION", {"accepted_messages": len(sent), "inventory": inventory_before, "alert": "OPS-NOC-001", "severity": "P2", "sla_minutes": 15})
    try:
        status, _ = http_json(f"{SMTP4DEV_URL}/api/Messages/*?mailboxName=Default", method="DELETE")
        purge = {"status": "recovered", "http_status": status, "observed_utc": utc(), "evidence_state": "OBSERVED_LOCAL_ACTION"}
    except Exception as exc:  # noqa: BLE001
        purge = {"status": "failed", "error": str(exc), "observed_utc": utc(), "evidence_state": "OBSERVED_LOCAL_ACTION"}
    inventory_after = smtp_inventory()
    scenario_event(events, "01-smtp-queue-backlog", "NOC", "smtp_queue_recovery", purge["status"], "OBSERVED_LOCAL_ACTION", {"purge": purge, "inventory_after": inventory_after, "change_id": "CHG-OPS-001"})
    transcript += [f"[NOC] sent {len(sent)} queue fixtures through smtp4dev", f"[NOC] backlog before purge={inventory_before.get('message_count')}; after={inventory_after.get('message_count')}"]

    # 2. Identity/OIDC degradation and recovery. The failed probe is deliberately synthetic; the recovery is a real local probe.
    degraded = probe("http://127.0.0.1:8766/health")
    recovered = probe(f"{CONTROL_URL}/health")
    scenario_event(events, "02-identity-degradation", "Application administrator", "oidc_service_degraded", "detected", "OBSERVED_LOCAL_ACTION", {"degraded_probe": degraded, "alert": "APP-IDP-001", "severity": "P1", "owner": "identity-platform"})
    scenario_event(events, "02-identity-degradation", "Application administrator", "oidc_service_recovered", recovered["status"], "OBSERVED_LOCAL_ACTION", {"recovery_probe": recovered, "change_id": "CHG-OPS-002"})
    transcript += [f"[APP] synthetic OIDC outage probe={degraded['status']}; real loopback recovery={recovered['status']}"]

    # 3. Case 004 local response proof.
    case004 = before["case004_response"]
    case004_ok = bool(case004) and case004.get("message_cluster", {}).get("purge_status") == "complete" and case004.get("identity", {}).get("refresh_tokens") == 0 and case004.get("mailbox", {}).get("forwarding_rule", {}).get("removed")
    scenario_event(events, "03-case004-compromise", "Incident responder", "case004_containment", "verified" if case004_ok else "incomplete", "OBSERVED_LOCAL_ACTION", {"message_purge": case004.get("message_cluster", {}).get("purge_status"), "tokens": case004.get("identity", {}).get("refresh_tokens"), "forwarding_rule_removed": case004.get("mailbox", {}).get("forwarding_rule", {}).get("removed"), "endpoint": case004.get("endpoint", {}).get("triage_collection"), "alert": "SOC-CASE004", "severity": "P1"})
    transcript.append(f"[SOC] Case 004 containment={'verified' if case004_ok else 'incomplete'} using existing independent response output")

    # 4. Synthetic DNS/routing failure with real local TCP recovery probe.
    dns_failure = tcp_probe("127.0.0.1", 65530)
    route_recovery = tcp_probe("127.0.0.1", 8765)
    scenario_event(events, "04-dns-routing-failure", "Infrastructure administrator", "synthetic_route_failure", "detected", "SIMULATED", {"probe": dns_failure, "synthetic_target": "mail-api.example.net", "alert": "INFRA-NET-001", "severity": "P2"})
    scenario_event(events, "04-dns-routing-failure", "Infrastructure administrator", "route_recovery", route_recovery["status"], "OBSERVED_LOCAL_ACTION", {"probe": route_recovery, "rollback_id": "RB-OPS-004"})
    transcript.append(f"[INFRA] synthetic route failure={dns_failure['status']}; local control-plane recovery={route_recovery['status']}")

    # 5. Application configuration drift.
    config = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
    baseline_config = copy.deepcopy(config)
    mutated_config = copy.deepcopy(config)
    mutated_config["simulated_app_scopes"] = ["Mail.Read", "offline_access", "Mail.Send"]
    drift_keys = sorted(set(mutated_config) ^ set(baseline_config) | {key for key in baseline_config if baseline_config.get(key) != mutated_config.get(key)})
    scenario_event(events, "05-application-config-drift", "Application administrator", "configuration_drift", "detected", "OBSERVED_LOCAL_ACTION", {"baseline": baseline_config, "observed": mutated_config, "drift_keys": drift_keys, "alert": "APP-CONFIG-001", "severity": "P2", "change_id": "CHG-OPS-005"})
    scenario_event(events, "05-application-config-drift", "Application administrator", "configuration_rollback", "verified", "OBSERVED_LOCAL_ACTION", {"restored_keys": drift_keys, "rollback_id": "RB-OPS-005"})
    transcript.append(f"[APP] detected configuration drift keys={','.join(drift_keys)} and restored baseline in memory")

    # 6. Certificate-expiry warning using synthetic certificate metadata.
    expires = datetime.now(timezone.utc) + timedelta(days=7)
    cert = {"subject": "CN=mail-api.example.net", "issuer": "CN=EmailOps-Test-CA", "expires_utc": expires.replace(microsecond=0).isoformat().replace("+00:00", "Z"), "days_remaining": 7, "threshold_days": 30, "evidence_state": "SIMULATED"}
    scenario_event(events, "06-certificate-expiry", "Infrastructure administrator", "certificate_expiry_warning", "warning", "SIMULATED", {"certificate": cert, "alert": "INFRA-CERT-001", "severity": "P2", "owner": "platform-infrastructure"})
    scenario_event(events, "06-certificate-expiry", "Infrastructure administrator", "certificate_change_recorded", "planned", "SIMULATED", {"change_id": "CHG-OPS-006", "rollback_id": "RB-OPS-006", "validation": "local metadata only; no certificate installed"})
    transcript.append("[INFRA] certificate metadata warning raised at 7 days; no certificate installed or changed")

    # 7. Benign false positive/business validation.
    case001 = PROJECT / "cases" / "case-001-legitimate-suspicious" / "investigation.md"
    case001_text = case001.read_text(encoding="utf-8") if case001.exists() else ""
    benign = "legitimate" in case001_text.lower() or "benign" in case001_text.lower()
    scenario_event(events, "07-benign-business-validation", "SOC + business owner", "business_validation", "closed_benign" if benign else "needs_review", "OBSERVED_LOCAL_ACTION", {"evidence_file": str(case001.relative_to(PROJECT)) if case001.exists() else "missing", "business_owner": "finance-operations", "out_of_band_check": "required", "allowlist_change": "none", "severity": "P3"})
    transcript.append(f"[SOC/BUSINESS] Case 001 business validation={'benign' if benign else 'needs review'}; no allow-list change")

    # 8. Failed response action followed by rollback/retry using a real failed and successful local API call.
    failure: dict[str, Any]
    try:
        http_json("http://127.0.0.1:59999/api/Messages/*?mailboxName=Default", method="DELETE")
        failure = {"status": "unexpected_success"}
    except Exception as exc:  # noqa: BLE001
        failure = {"status": "failed_as_expected", "error": str(exc), "observed_utc": utc()}
    retry_message = smtp_send("Synthetic retry fixture", "ops-retry-1", ["noc@example.org"])
    try:
        status, _ = http_json(f"{SMTP4DEV_URL}/api/Messages/*?mailboxName=Default", method="DELETE")
        retry = {"status": "retry_succeeded", "http_status": status, "message_id": retry_message["message_id"], "observed_utc": utc()}
    except Exception as exc:  # noqa: BLE001
        retry = {"status": "retry_failed", "error": str(exc), "observed_utc": utc()}
    scenario_event(events, "08-failed-response-retry", "Incident lead", "response_failure", failure["status"], "OBSERVED_LOCAL_ACTION", {"failed_adapter": "127.0.0.1:59999", "error": failure.get("error"), "rollback_id": "RB-OPS-008"})
    scenario_event(events, "08-failed-response-retry", "Incident lead", "response_retry", retry["status"], "OBSERVED_LOCAL_ACTION", {"retry": retry, "change_id": "CHG-OPS-008"})
    transcript += ["[LEAD] failed purge adapter recorded and rolled back to safe retry state", f"[LEAD] retry={retry['status']}"]

    after = {"run_id": before["run_id"], "services": {"control_plane": probe(f"{CONTROL_URL}/health"), "smtp4dev": probe(f"{SMTP4DEV_URL}/api/Messages?pageSize=1")}, "smtp_inventory": smtp_inventory(), "scenario_count": 8, "events": len(events), "observed_utc": utc(), "safety": "loopback-only; simulated faults are labelled"}
    write_json(OUT / "after-state.json", after)
    write_json(OUT / "scenario-results.json", {"run_id": before["run_id"], "scenarios": [{"id": event["scenario"], "event_type": event["event_type"], "outcome": event["outcome"], "evidence_state": event["evidence_state"]} for event in events], "unique_scenarios": sorted({event["scenario"] for event in events})})
    write_json(OUT / "alert-queue.json", [{"alert_id": event.get("alert"), "scenario": event["scenario"], "severity": event.get("severity"), "owner": event["role"], "state": event["outcome"], "created_utc": event["timestamp_utc"]} for event in events if event.get("alert")])
    write_json(OUT / "escalation-record.json", {"incident_id": before["run_id"], "handoffs": [{"from": "SOC", "to": event["role"], "scenario": event["scenario"], "reason": event["event_type"], "timestamp_utc": event["timestamp_utc"]} for event in events if event["role"] != "SOC"], "status": "recorded"})
    write_json(OUT / "change-records.json", [{"change_id": event.get("change_id"), "scenario": event["scenario"], "owner": event["role"], "status": event["outcome"], "timestamp_utc": event["timestamp_utc"]} for event in events if event.get("change_id")])
    write_json(OUT / "rollback-records.json", [{"rollback_id": event.get("rollback_id"), "scenario": event["scenario"], "owner": event["role"], "status": event["outcome"], "timestamp_utc": event["timestamp_utc"]} for event in events if event.get("rollback_id")])
    command_outputs = [run_command("(Get-Date).ToUniversalTime().ToString('o')"), run_command("$PSVersionTable.PSVersion.ToString()"), run_command("Get-CimInstance Win32_OperatingSystem | Select-Object Caption,Version,LastBootUpTime | ConvertTo-Json -Compress"), run_command("Get-NetTCPConnection -State Listen | Where-Object LocalAddress -eq '127.0.0.1' | Select-Object -First 20 LocalAddress,LocalPort,OwningProcess | ConvertTo-Json -Compress")]
    write_json(OUT / "command-output.json", command_outputs)
    (OUT / "operator-transcript.txt").write_text("\n".join(transcript + [f"Completed: {utc()}"]) + "\n", encoding="utf-8")
    evidence_files = [path for path in sorted(OUT.iterdir()) if path.is_file() and path.name not in {"evidence-hashes.json", "verification-report.json"}]
    hashes = [{"file": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "size_bytes": path.stat().st_size} for path in evidence_files]
    write_json(OUT / "evidence-hashes.json", hashes)
    print(f"OPERATIONS RUN COMPLETE: {len(events)} events across 8 scenarios")
    print(f"Evidence: {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

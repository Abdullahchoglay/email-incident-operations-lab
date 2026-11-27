"""Independent verifier for the Email Incident Operations evidence pack."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "runs" / "operations"


def load(name: str):
    return json.loads((OUT / name).read_text(encoding="utf-8"))


def main() -> int:
    failures: list[str] = []
    required = ["before-state.json", "after-state.json", "scenario-results.json", "events.jsonl", "alert-queue.json", "escalation-record.json", "change-records.json", "rollback-records.json", "command-output.json", "operator-transcript.txt", "evidence-hashes.json"]
    for name in required:
        if not (OUT / name).exists():
            failures.append(f"missing {name}")
    if failures:
        print("OPERATIONS VERIFICATION FAIL")
        print("\n".join(f"- {item}" for item in failures))
        return 1

    results = load("scenario-results.json")
    expected = {
        "01-smtp-queue-backlog",
        "02-identity-degradation",
        "03-case004-compromise",
        "04-dns-routing-failure",
        "05-application-config-drift",
        "06-certificate-expiry",
        "07-benign-business-validation",
        "08-failed-response-retry",
    }
    actual = set(results.get("unique_scenarios", []))
    if actual != expected:
        failures.append(f"scenario set mismatch: {sorted(actual)}")
    events = [json.loads(line) for line in (OUT / "events.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    if len(events) < 8:
        failures.append("insufficient timestamped events")
    for scenario, event_type in [("01-smtp-queue-backlog", "smtp_queue_backlog"), ("01-smtp-queue-backlog", "smtp_queue_recovery"), ("02-identity-degradation", "oidc_service_degraded"), ("02-identity-degradation", "oidc_service_recovered"), ("03-case004-compromise", "case004_containment"), ("04-dns-routing-failure", "synthetic_route_failure"), ("04-dns-routing-failure", "route_recovery"), ("05-application-config-drift", "configuration_drift"), ("06-certificate-expiry", "certificate_expiry_warning"), ("07-benign-business-validation", "business_validation"), ("08-failed-response-retry", "response_failure"), ("08-failed-response-retry", "response_retry")]:
        if not any(item.get("scenario") == scenario and item.get("event_type") == event_type for item in events):
            failures.append(f"missing event {scenario}/{event_type}")
    if not any(item.get("event_type") == "smtp_queue_backlog" and item.get("outcome") == "detected" and item.get("accepted_messages", 0) >= 4 for item in events):
        failures.append("SMTP backlog was not evidenced with four accepted messages")
    if not any(item.get("event_type") == "smtp_queue_recovery" and item.get("outcome") == "recovered" for item in events):
        failures.append("SMTP recovery not verified")
    if not any(item.get("event_type") == "response_failure" and item.get("outcome") == "failed_as_expected" for item in events):
        failures.append("failed response action not recorded")
    if not any(item.get("event_type") == "response_retry" and item.get("outcome") == "retry_succeeded" for item in events):
        failures.append("response retry not verified")
    if not any(item.get("event_type") == "business_validation" and item.get("outcome") == "closed_benign" for item in events):
        failures.append("benign business validation not closed")

    hashes = load("evidence-hashes.json")
    for row in hashes:
        path = OUT / row["file"]
        if not path.exists():
            failures.append(f"hashed evidence missing: {row['file']}")
        elif hashlib.sha256(path.read_bytes()).hexdigest().lower() != str(row["sha256"]).lower():
            failures.append(f"evidence hash mismatch: {row['file']}")

    text = "\n".join(path.read_text(encoding="utf-8", errors="ignore") for path in OUT.iterdir() if path.is_file())
    for forbidden in ("password=", "client_secret", "BEGIN PRIVATE KEY", "http://", "https://"):
        if forbidden in text and forbidden not in {"http://", "https://"}:
            failures.append(f"possible secret marker in operations evidence: {forbidden}")
    external_urls = re.findall(r"https?://[^\s\"']+", text)
    for url in external_urls:
        if not url.startswith(("http://127.0.0.1", "http://localhost")):
            failures.append(f"non-loopback URL in operations evidence: {url}")

    report = {"status": "PASS" if not failures else "FAIL", "assertions": ["eight scenario IDs", "timestamped events", "SMTP backlog and recovery", "OIDC degradation and recovery", "Case 004 containment linkage", "DNS/routing fault and recovery", "configuration drift", "certificate warning", "benign business validation", "failed response and retry", "evidence hashes", "secret and URL scan"], "failures": failures}
    (OUT / "verification-report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if failures:
        print("OPERATIONS VERIFICATION FAIL")
        print("\n".join(f"- {item}" for item in failures))
        return 1
    print("EMAIL INCIDENT OPERATIONS VERIFICATION PASS")
    print("Assertions: eight scenarios, local evidence, recovery paths, hashes, and safety scan")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Create and exercise the local Case 004 evidence path."""
from __future__ import annotations

import json
import shutil
import smtplib
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, timezone
from email.message import EmailMessage
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RUNTIME = ROOT / "runtime"
BASELINE = ROOT / "baseline"
CONFIG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
CONTROL = CONFIG["control_plane_url"]


def utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def post(path: str, payload: dict) -> dict:
    request = urllib.request.Request(CONTROL + path, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(request, timeout=5) as response:
        return json.loads(response.read().decode())


def get(path: str) -> dict:
    with urllib.request.urlopen(CONTROL + path, timeout=5) as response:
        return json.loads(response.read().decode())


def main() -> int:
    RUNTIME.mkdir(parents=True, exist_ok=True)
    if BASELINE.exists():
        shutil.rmtree(BASELINE)
    BASELINE.mkdir(parents=True)
    (RUNTIME / "events.jsonl").unlink(missing_ok=True)
    (RUNTIME / "control-state.json").unlink(missing_ok=True)
    for _ in range(20):
        try:
            if get("/health").get("ok"):
                break
        except Exception:
            time.sleep(0.25)
    else:
        raise RuntimeError("Local control plane is not reachable")

    message_id = "<case004-live-20261125@partner.example.com>"
    msg = EmailMessage()
    msg["From"] = CONFIG["from"]
    msg["To"] = ", ".join(CONFIG["to"])
    msg["Subject"] = "Action required: review partner payment profile"
    msg["Date"] = "Wed, 25 Nov 2026 09:14:02 +0000"
    msg["Message-ID"] = message_id
    msg["Authentication-Results"] = "mail-gateway.example.org; spf=pass smtp.mailfrom=partner.example.com; dkim=pass header.d=partner.example.com; dmarc=pass header.from=partner.example.com"
    msg["X-Lab-Classification"] = "SYNTHETIC; RESERVED-DOMAINS; INERT"
    msg.set_content("""Hello Finance team,\n\nA partner profile requires review. The following text is inert lab content and was never opened:\n\nlogin.example.net/oauth-review\n\nThis local exercise records a click, OAuth consent, token issuance, unusual sign-in, and mailbox rule as simulated control-plane events. No credentials are requested or collected.\n\nRegards,\nPartner Billing (fictional)\n""")
    raw = msg.as_bytes()
    (BASELINE / "case004-message.eml").write_bytes(raw)

    with smtplib.SMTP(CONFIG["smtp_host"], CONFIG["smtp_port"], timeout=5) as smtp:
        smtp.ehlo("case004-local-client")
        smtp.sendmail(CONFIG["from"], CONFIG["to"], raw)
    mail_observed = {"observed_utc": utc(), "message_id": message_id, "smtp_host": CONFIG["smtp_host"], "smtp_port": CONFIG["smtp_port"], "recipient_count": len(CONFIG["to"]), "delivery": "accepted_by_local_smtp4dev", "classification": "OBSERVED_LOCAL_ACTION"}
    (BASELINE / "smtp-delivery-observed.json").write_text(json.dumps(mail_observed, indent=2) + "\n", encoding="utf-8")

    # The next events intentionally model the evidence a real investigation would correlate.
    post("/event", {"event_type": "mail_delivered", "message_id": message_id, "recipients": CONFIG["to"], "auth": {"spf": "pass", "dkim": "pass", "dmarc": "pass"}, "classification": "OBSERVED_LOCAL_ACTION"})
    post("/event", {"event_type": "user_click", "user": "finance@example.org", "host": CONFIG["inert_host"], "path": CONFIG["inert_path"], "classification": "SIMULATED"})
    post("/event", {"event_type": "oauth_consent_granted", "app_id": "local-app-004", "scopes": ["Mail.Read", "offline_access"], "classification": "SIMULATED"})
    token = post("/token/issue", {})
    post("/event", {"event_type": "high_risk_sign_in", "user": "finance@example.org", "ip": "198.51.100.24", "mfa": "not_observed", "classification": "SIMULATED"})
    post("/event", {"event_type": "mailbox_forwarding_rule_created", "user": "finance@example.org", "target": "archive-relay.example.net", "classification": "SIMULATED"})
    post("/event", {"event_type": "mailbox_read_activity", "user": "finance@example.org", "folder": "Inbox", "classification": "SIMULATED"})

    marker = subprocess.run(["cmd.exe", "/c", "echo", "CASE004_LOCAL_BENIGN_MARKER"], capture_output=True, text=True, check=False)
    post("/event", {"event_type": "endpoint_process_observed", "process": "cmd.exe", "command": "echo CASE004_LOCAL_BENIGN_MARKER", "exit_code": marker.returncode, "stdout": marker.stdout.strip(), "malware_execution": False, "classification": "OBSERVED_LOCAL_ACTION"})
    post("/event", {"event_type": "endpoint_triage_collected", "host": "finance-test-endpoint", "scope": "local-process-and-network-metadata", "classification": "OBSERVED_LOCAL_ACTION"})

    state = get("/state")
    state["case_id"] = CONFIG["case_id"]
    state["message_cluster"] = {"message_id": message_id, "delivery_state": "delivered", "recipients": CONFIG["to"], "purge_status": "not_started"}
    state["identity"].update({"account": "finance@example.org", "sign_in_blocked": False, "active_sessions": 2, "refresh_tokens": 1, "oauth_consent": {"granted": True, "revoked": False}, "tokens": [token["token"]]})
    state["mailbox"] = {"forwarding_rule": {"enabled": True, "removed": False, "target": "archive-relay.example.net"}}
    state["endpoint"] = {"name": "finance-test-endpoint", "isolated": False, "triage_collection": "collected", "malware_execution": False}
    state["response_actions"] = []
    (RUNTIME / "control-state.json").write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    shutil.copy2(RUNTIME / "control-state.json", BASELINE / "before-state.json")
    shutil.copy2(RUNTIME / "events.jsonl", BASELINE / "events.jsonl")
    meta = {"case_id": CONFIG["case_id"], "generated_utc": utc(), "observed": ["local SMTP acceptance", "raw EML", "loopback HTTP events", "benign process exit code"], "simulated": ["click", "OAuth consent", "token abuse", "high-risk sign-in", "mailbox read", "forwarding rule"], "token_id": token["token"]["token_id"]}
    (BASELINE / "run-metadata.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    print("LOCAL CASE 004 SEEDED")
    print("SMTP acceptance observed through smtp4dev on 127.0.0.1:2525")
    print("Baseline evidence written to", BASELINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

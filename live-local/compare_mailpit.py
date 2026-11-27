"""Run the same inert EML through Mailpit and prove local purge via its API."""
from __future__ import annotations

import json
import smtplib
import urllib.request
from datetime import datetime, timezone
from email import policy
from email.parser import BytesParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASELINE = ROOT / "baseline" / "case004-message.eml"
OUT = ROOT / "runtime" / "mailpit-comparison.json"


def utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def api(path: str, method: str = "GET", payload: dict | None = None) -> object:
    data = json.dumps(payload).encode() if payload is not None else None
    request = urllib.request.Request("http://127.0.0.1:8026" + path, data=data, method=method, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=5) as response:
        raw = response.read()
        if not raw:
            return {"http_status": response.status}
        try:
            return json.loads(raw.decode())
        except json.JSONDecodeError:
            return {"http_status": response.status, "text": raw.decode(errors="replace")}


def main() -> None:
    raw = BASELINE.read_bytes()
    message = BytesParser(policy=policy.default).parsebytes(raw)
    with smtplib.SMTP("127.0.0.1", 1026, timeout=5) as smtp:
        smtp.sendmail(message["From"], [value.strip() for value in message["To"].split(",")], raw)
    listing = api("/api/v1/messages?limit=50")
    messages = listing.get("messages", []) if isinstance(listing, dict) else []
    delete = api("/api/v1/messages", method="DELETE", payload={})
    remaining = api("/api/v1/messages?limit=50")
    remaining_count = len(remaining.get("messages", [])) if isinstance(remaining, dict) else -1
    result = {
        "observed_utc": utc(),
        "tool": "Mailpit",
        "smtp": "127.0.0.1:1026",
        "ui": "127.0.0.1:8026",
        "message_id": message["Message-ID"],
        "messages_seen_before_purge": len(messages),
        "purge_http_result": delete,
        "messages_remaining_after_purge": remaining_count,
        "purge_verified": remaining_count == 0,
        "classification": "OBSERVED_LOCAL_ACTION",
        "safety": "loopback-only; reserved domains; no external relay",
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("MAILPIT COMPARISON PASS" if result["purge_verified"] else "MAILPIT COMPARISON FAIL")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

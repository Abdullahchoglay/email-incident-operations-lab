"""Loopback-only event and state service for the executable Case 004 lab."""
from __future__ import annotations

import base64
import hashlib
import hmac
import html
import json
import secrets
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
RUNTIME = ROOT / "runtime"
STATE_PATH = RUNTIME / "control-state.json"
EVENTS_PATH = RUNTIME / "events.jsonl"
HOST = "127.0.0.1"
PORT = 8765
SECRET = b"case004-local-only-secret"


def now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def read_state() -> dict[str, Any]:
    if STATE_PATH.exists():
        return json.loads(STATE_PATH.read_text(encoding="utf-8"))
    state = {
        "case_id": "004-live-local",
        "message_cluster": {"message_id": "", "delivery_state": "unknown", "recipients": [], "purge_status": "not_started"},
        "identity": {"account": "finance@example.org", "sign_in_blocked": False, "active_sessions": 1, "refresh_tokens": 1, "oauth_consent": {"granted": False, "revoked": False}, "tokens": []},
        "mailbox": {"forwarding_rule": {"enabled": False, "removed": False, "target": "archive-relay.example.net"}},
        "endpoint": {"name": "finance-test-endpoint", "isolated": False, "triage_collection": "not_collected", "malware_execution": False},
        "response_actions": []
    }
    write_json(STATE_PATH, state)
    return state


def append_event(event: dict[str, Any]) -> dict[str, Any]:
    event = dict(event)
    event.setdefault("observed_utc", now())
    event.setdefault("source", "local-control-plane")
    EVENTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with EVENTS_PATH.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(event, sort_keys=True) + "\n")
    return event


def issue_token() -> dict[str, str]:
    token_id = "tok-" + secrets.token_hex(6)
    payload = {"sub": "finance@example.org", "aud": "case004-local-app", "jti": token_id, "scope": "Mail.Read offline_access", "iat": now()}
    encoded = base64.urlsafe_b64encode(json.dumps(payload, sort_keys=True).encode()).decode().rstrip("=")
    signature = hmac.new(SECRET, encoded.encode(), hashlib.sha256).hexdigest()
    return {"token_id": token_id, "token": encoded + "." + signature, "issued_utc": payload["iat"], "revoked": "false"}


class Handler(BaseHTTPRequestHandler):
    server_version = "Case004Local/1.0"

    def log_message(self, fmt: str, *args: Any) -> None:
        return

    def send_json(self, code: int, value: Any) -> None:
        body = json.dumps(value, indent=2, sort_keys=True).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def body(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length else b"{}"
        return json.loads(raw.decode("utf-8"))

    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/health":
            self.send_json(200, {"ok": True, "bind": HOST, "port": PORT, "safety": "loopback-only"})
            return
        if self.path == "/state":
            self.send_json(200, read_state())
            return
        if self.path == "/events":
            events = []
            if EVENTS_PATH.exists():
                events = [json.loads(line) for line in EVENTS_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]
            self.send_json(200, events)
            return
        if self.path == "/dashboard":
            state = read_state()
            events = EVENTS_PATH.read_text(encoding="utf-8") if EVENTS_PATH.exists() else ""
            safe_state = json.loads(json.dumps(state))
            for token in safe_state.get("identity", {}).get("tokens", []):
                if isinstance(token, dict) and "token" in token:
                    token["token"] = "[redacted local fixture token]"
            safe_state_text = html.escape(json.dumps(safe_state, indent=2, sort_keys=True))
            safe_events_text = html.escape(events)
            page = """<!doctype html><html><head><meta charset='utf-8'><title>Case 004 local control plane</title><style>body{font:16px Segoe UI;background:#f4f7fb;color:#17324d;margin:32px}main{background:white;padding:24px;border:1px solid #b6c2d2;max-width:1100px}pre{background:#101820;color:#e6eef7;padding:16px;overflow:auto}.ok{color:#1e6b35;font-weight:bold}.tag{display:inline-block;background:#e6eef7;padding:5px;margin:3px}</style></head><body><main><h1>Case 004 — local control plane</h1><p class='ok'>LOOPBACK ONLY • SYNTHETIC CONTROL EVENTS • NO CLOUD CALLS</p><p><span class='tag'>mail delivery</span><span class='tag'>OAuth event</span><span class='tag'>identity event</span><span class='tag'>mailbox event</span><span class='tag'>endpoint event</span></p><h2>Current state</h2><pre>""" + safe_state_text + """</pre><h2>Event ledger</h2><pre>""" + safe_events_text + """</pre></main></body></html>"""
            body = page.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_json(404, {"error": "not_found"})

    def do_POST(self) -> None:  # noqa: N802
        payload = self.body()
        state = read_state()
        if self.path == "/event":
            event = append_event(payload)
            self.send_json(201, event)
            return
        if self.path == "/token/issue":
            token = issue_token()
            state["identity"].setdefault("tokens", []).append(token)
            state["identity"]["active_sessions"] = int(state["identity"].get("active_sessions", 0)) + 1
            write_json(STATE_PATH, state)
            event = append_event({"event_type": "oauth_token_issued", "token_id": token["token_id"], "source": "local-oidc-harness", "classification": "SIMULATED"})
            self.send_json(201, {"token": token, "event": event})
            return
        if self.path == "/token/revoke":
            for token in state["identity"].get("tokens", []):
                token["revoked"] = "true"
            state["identity"]["refresh_tokens"] = 0
            state["identity"]["active_sessions"] = 0
            write_json(STATE_PATH, state)
            event = append_event({"event_type": "oauth_tokens_revoked", "source": "local-oidc-harness", "classification": "OBSERVED_LOCAL_ACTION"})
            self.send_json(200, {"event": event})
            return
        self.send_json(404, {"error": "not_found"})


if __name__ == "__main__":
    RUNTIME.mkdir(parents=True, exist_ok=True)
    read_state()
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    (RUNTIME / "control-plane.ready").write_text(f"{HOST}:{PORT}\n", encoding="utf-8")
    print(f"Case 004 local control plane listening on http://{HOST}:{PORT}", flush=True)
    server.serve_forever()

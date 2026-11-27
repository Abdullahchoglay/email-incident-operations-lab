from __future__ import annotations

import hashlib
import json
import socket
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def verify_run(path: Path) -> list[str]:
    failures: list[str] = []
    state = load(path / "after-state.json")
    if state["message_cluster"]["purge_status"] != "complete": failures.append("message cluster not purged")
    if not state["identity"]["sign_in_blocked"] or state["identity"]["active_sessions"] != 0 or state["identity"]["refresh_tokens"] != 0: failures.append("identity containment incomplete")
    if state["identity"]["oauth_consent"]["granted"] or not state["identity"]["oauth_consent"]["revoked"]: failures.append("OAuth consent containment incomplete")
    if state["mailbox"]["forwarding_rule"]["enabled"] or not state["mailbox"]["forwarding_rule"]["removed"]: failures.append("mailbox rule containment incomplete")
    if not state["endpoint"]["isolated"] or state["endpoint"]["triage_collection"] != "collected": failures.append("endpoint response incomplete")
    manifest = load(path / "hash-manifest.json")
    baseline = ROOT / "baseline"
    for row in manifest:
        source = baseline / row["file"]
        if not source.exists(): failures.append(f"missing evidence {row['file']}")
        elif hashlib.sha256(source.read_bytes()).hexdigest().lower() != str(row["sha256"]).lower(): failures.append(f"hash mismatch {row['file']}")
    return failures


def state_signature(state: dict) -> dict:
    return {
        "message_cluster": state["message_cluster"],
        "identity": {
            "sign_in_blocked": state["identity"]["sign_in_blocked"],
            "active_sessions": state["identity"]["active_sessions"],
            "refresh_tokens": state["identity"]["refresh_tokens"],
            "oauth_consent": state["identity"]["oauth_consent"],
            "tokens": state["identity"].get("tokens", []),
        },
        "mailbox": state["mailbox"],
        "endpoint": state["endpoint"],
    }


def main() -> int:
    failures = []
    for name in ("powershell", "python"):
        failures.extend([f"{name}: {failure}" for failure in verify_run(ROOT / "runs" / name)])
    ps = load(ROOT / "runs" / "powershell" / "after-state.json")
    py = load(ROOT / "runs" / "python" / "after-state.json")
    if state_signature(ps) != state_signature(py):
        failures.append("PowerShell and Python after-state differ")
    for port in (2525, 5000, 8765, 1026, 8026):
        sock = socket.socket()
        try:
            sock.connect(("127.0.0.1", port))
        except OSError:
            failures.append(f"loopback service unavailable on {port}")
        finally:
            sock.close()
    if failures:
        print("LIVE VERIFICATION FAIL")
        print("\n".join(f"- {failure}" for failure in failures))
        return 1
    print("LIVE CASE 004 INDEPENDENT VERIFICATION PASS")
    print("Assertions: message purge, identity containment, OAuth revoke, mailbox rule removal, endpoint triage, evidence hashes, responder parity, loopback guard")
    print("PowerShell and Python response states match.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

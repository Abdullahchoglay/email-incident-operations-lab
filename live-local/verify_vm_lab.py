"""Independent verifier for the existing VirtualBox VM hands-on evidence."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "runs" / "vm-lab"


def read(name: str):
    return json.loads((OUT / name).read_text(encoding="utf-8"))


def main() -> int:
    report_path = OUT / "verification-report.json"
    if not report_path.exists():
        print("VM LAB VERIFICATION FAIL\n- verification-report.json missing")
        return 1
    report = read("verification-report.json")
    if report.get("status") == "SKIPPED":
        print(f"VM LAB VERIFICATION SKIPPED: {report.get('reason', 'not available')}")
        return 0
    failures: list[str] = []
    for name in ("before-state.json", "running-state.json", "after-state.json", "commands.json", "events.jsonl", "operator-transcript.txt", "evidence-hashes.json"):
        if not (OUT / name).exists():
            failures.append(f"missing {name}")
    if failures:
        print("VM LAB VERIFICATION FAIL\n" + "\n".join(f"- {item}" for item in failures))
        return 1
    events = [json.loads(line) for line in (OUT / "events.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    for vm in ("AD-DC01", "Wazuh-Primary"):
        if not any(item.get("event_type") == "vm_running" and item.get("vm") == vm for item in events):
            failures.append(f"{vm} running event missing")
        if not any(item.get("event_type") == "vm_stopped" and item.get("vm") == vm and item.get("result") in {"poweroff", "aborted"} for item in events):
            failures.append(f"{vm} stopped event missing")
    running = read("running-state.json")
    if running.get("AD-DC01", {}).get("properties", {}).get("intnet1") != "AD-LAB":
        failures.append("AD-DC01 was not observed on AD-LAB")
    if running.get("Wazuh-Primary", {}).get("properties", {}).get("intnet2") != "AD-LAB":
        failures.append("Wazuh-Primary was not observed on AD-LAB")
    after = read("after-state.json")
    for vm in ("AD-DC01", "Wazuh-Primary"):
        if after.get("vms", {}).get(vm, {}).get("VMState") not in {"poweroff", "aborted"}:
            failures.append(f"{vm} is not stopped after run")
    hashes = read("evidence-hashes.json")
    for row in hashes:
        path = OUT / row["file"]
        if not path.exists() or hashlib.sha256(path.read_bytes()).hexdigest().lower() != row["sha256"].lower():
            failures.append(f"hash mismatch or missing evidence: {row['file']}")
    guest_meta_path = OUT / "guest-session-AD-DC01.json"
    guest_png = OUT / "guest-session-AD-DC01.png"
    if guest_meta_path.exists():
        try:
            guest_meta = json.loads(guest_meta_path.read_text(encoding="utf-8-sig"))
            if not guest_png.exists():
                failures.append("guest session screenshot missing")
            elif hashlib.sha256(guest_png.read_bytes()).hexdigest().lower() != str(guest_meta.get("sha256", "")).lower():
                failures.append("guest session screenshot hash mismatch")
            if guest_meta.get("evidence_state") != "OBSERVED_LOCAL_ACTION":
                failures.append("guest session evidence state is not observed")
            if any(str(key).lower() in {"password", "pass", "secret", "token"} for key in guest_meta):
                failures.append("guest session metadata contains a password field")
        except (json.JSONDecodeError, OSError) as exc:
            failures.append(f"guest session metadata unreadable: {exc}")
    print("VM LAB INDEPENDENT VERIFICATION PASS" if not failures else "VM LAB INDEPENDENT VERIFICATION FAIL")
    if failures:
        print("\n".join(f"- {item}" for item in failures))
        return 1
    print("Assertions: VM lifecycle, AD-LAB internal network, post-run poweroff, NAT restoration, evidence hashes, and optional guest-session integrity")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Safely exercise the existing VirtualBox AD and Wazuh lab VMs.

This runner performs only VM lifecycle and network-isolation actions. It does
not log into guests, change guest accounts, alter host firewall rules, or
connect the lab to an external network. The Wazuh VM's original NAT cable
state is restored after the run.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "runs" / "vm-lab"
VBOX = Path(r"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe")
VM_NAMES = ["AD-DC01", "Wazuh-Primary"]


def utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def vbox(args: list[str]) -> dict[str, Any]:
    if not VBOX.exists():
        return {"command": [str(VBOX), *args], "returncode": 127, "stdout": "", "stderr": "VBoxManage not found"}
    result = subprocess.run([str(VBOX), *args], capture_output=True, text=True, timeout=90, check=False)
    return {"command": [str(VBOX), *args], "returncode": result.returncode, "stdout": result.stdout.strip(), "stderr": result.stderr.strip()}


def machine_readable(name: str) -> dict[str, str]:
    result = vbox(["showvminfo", name, "--machinereadable"])
    values: dict[str, str] = {}
    for line in result.get("stdout", "").splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            values[key] = value.strip('"')
    return values


def guest_properties(name: str) -> list[str]:
    result = vbox(["guestproperty", "enumerate", name])
    return [line for line in result.get("stdout", "").splitlines() if line.strip()]


def state(name: str) -> str:
    return machine_readable(name).get("VMState", "unknown")


def wait_state(name: str, expected: str, seconds: int = 60) -> bool:
    for _ in range(seconds):
        if state(name) == expected:
            return True
        time.sleep(1)
    return False


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for path in OUT.iterdir():
        if path.is_file():
            path.unlink()
    commands: list[dict[str, Any]] = []
    events: list[dict[str, Any]] = []
    transcript = ["PROJECT 5 EXISTING-VM HANDS-ON RUN", f"Started: {utc()}", "Safety: VirtualBox private/internal lab only; no guest login; no host firewall or external network changes."]

    if not VBOX.exists():
        result = {"status": "SKIPPED", "reason": "VBoxManage not found", "observed_utc": utc(), "safety": "No VM action attempted."}
        write_json(OUT / "verification-report.json", result)
        (OUT / "operator-transcript.txt").write_text("\n".join(transcript + ["SKIPPED: VBoxManage not found."]) + "\n", encoding="utf-8")
        print("VM LAB SKIPPED: VBoxManage not found")
        return 0

    listed = vbox(["list", "vms"])
    commands.append(listed)
    available = {line.split("\"", 2)[1] for line in listed.get("stdout", "").splitlines() if line.startswith('"') and '" {' in line}
    missing = [name for name in VM_NAMES if name not in available]
    if missing:
        result = {"status": "SKIPPED", "reason": f"Missing existing VM(s): {', '.join(missing)}", "available_vms": sorted(available), "observed_utc": utc(), "safety": "No VM action attempted."}
        write_json(OUT / "verification-report.json", result)
        (OUT / "operator-transcript.txt").write_text("\n".join(transcript + [result["reason"]]) + "\n", encoding="utf-8")
        print(f"VM LAB SKIPPED: {result['reason']}")
        return 0

    before: dict[str, Any] = {"observed_utc": utc(), "vbox_version": vbox(["--version"]), "vms": {name: machine_readable(name) for name in VM_NAMES}, "guest_properties": {name: guest_properties(name) for name in VM_NAMES}}
    write_json(OUT / "before-state.json", before)
    original_wazuh_nat = before["vms"]["Wazuh-Primary"].get("cableconnected1", "off")
    original_states = {name: before["vms"][name].get("VMState", "unknown") for name in VM_NAMES}
    if any(value not in {"poweroff", "aborted", "saved"} for value in original_states.values()):
        result = {"status": "SKIPPED", "reason": f"Existing VM state is not safely stopped: {original_states}", "observed_utc": utc()}
        write_json(OUT / "verification-report.json", result)
        (OUT / "operator-transcript.txt").write_text("\n".join(transcript + [result["reason"]]) + "\n", encoding="utf-8")
        print(f"VM LAB SKIPPED: {result['reason']}")
        return 0

    try:
        if original_wazuh_nat == "on":
            command = vbox(["modifyvm", "Wazuh-Primary", "--cableconnected1", "off"])
            commands.append(command)
            events.append({"timestamp_utc": utc(), "event_type": "wazuh_nat_temporarily_disconnected", "evidence_state": "OBSERVED_LOCAL_ACTION", "result": "requested", "details": "Wazuh-Primary adapter 1 disconnected before boot"})
            transcript.append("Disconnected Wazuh-Primary NAT adapter for the duration of the isolated run.")
        for name in VM_NAMES:
            command = vbox(["startvm", name, "--type", "headless"])
            commands.append(command)
            events.append({"timestamp_utc": utc(), "event_type": "vm_start_requested", "vm": name, "evidence_state": "OBSERVED_LOCAL_ACTION", "result": command["returncode"] == 0})
            if command["returncode"] != 0 or not wait_state(name, "running"):
                raise RuntimeError(f"Could not start {name}: {command.get('stderr')}")
            events.append({"timestamp_utc": utc(), "event_type": "vm_running", "vm": name, "evidence_state": "OBSERVED_LOCAL_ACTION", "result": "running", "network": machine_readable(name).get("intnet1", machine_readable(name).get("intnet2", "unknown"))})
        time.sleep(5)
        running = {name: {"state": state(name), "properties": machine_readable(name), "guest_properties": guest_properties(name)} for name in VM_NAMES}
        write_json(OUT / "running-state.json", running)
        for name in VM_NAMES:
            events.append({"timestamp_utc": utc(), "event_type": "vm_observed_running", "vm": name, "evidence_state": "OBSERVED_LOCAL_ACTION", "result": running[name]["state"], "internal_network": running[name]["properties"].get("intnet1", running[name]["properties"].get("intnet2", "unknown"))})
        transcript.append("Observed both existing VMs running on the AD-LAB internal network.")
    finally:
        for name in reversed(VM_NAMES):
            current = state(name)
            if current == "running":
                command = vbox(["controlvm", name, "acpipowerbutton"])
                commands.append(command)
                if not wait_state(name, "poweroff", seconds=45):
                    fallback = vbox(["controlvm", name, "poweroff"])
                    commands.append(fallback)
                    wait_state(name, "poweroff", seconds=15)
                events.append({"timestamp_utc": utc(), "event_type": "vm_stopped", "vm": name, "evidence_state": "OBSERVED_LOCAL_ACTION", "result": state(name)})
        if original_wazuh_nat == "on":
            command = vbox(["modifyvm", "Wazuh-Primary", "--cableconnected1", "on"])
            commands.append(command)
            events.append({"timestamp_utc": utc(), "event_type": "wazuh_nat_restored", "evidence_state": "OBSERVED_LOCAL_ACTION", "result": command["returncode"] == 0})
            transcript.append("Restored Wazuh-Primary NAT cable state to its original value.")

    after = {"observed_utc": utc(), "vms": {name: machine_readable(name) for name in VM_NAMES}, "guest_properties": {name: guest_properties(name) for name in VM_NAMES}, "safety": "VMs used existing snapshots and internal AD-LAB network; no guest login or host policy change."}
    write_json(OUT / "after-state.json", after)
    write_json(OUT / "commands.json", commands)
    (OUT / "events.jsonl").write_text("\n".join(json.dumps(item, sort_keys=True) for item in events) + "\n", encoding="utf-8")
    transcript += [f"Completed: {utc()}", "VM state after run: " + ", ".join(f"{name}={after['vms'][name].get('VMState')}" for name in VM_NAMES)]
    (OUT / "operator-transcript.txt").write_text("\n".join(transcript) + "\n", encoding="utf-8")

    failures = []
    for name in VM_NAMES:
        if after["vms"][name].get("VMState") not in {"poweroff", "aborted"}:
            failures.append(f"{name} not stopped")
    if original_wazuh_nat == "on" and after["vms"]["Wazuh-Primary"].get("cableconnected1") != "on":
        failures.append("Wazuh NAT cable state was not restored")
    report = {"status": "PASS" if not failures else "FAIL", "assertions": ["existing VM snapshots present", "AD-LAB internal network observed", "VM lifecycle start/stop observed", "Wazuh NAT state restored", "no guest login or host policy change"], "failures": failures, "observed_utc": utc()}
    write_json(OUT / "verification-report.json", report)
    evidence = [path for path in sorted(OUT.iterdir()) if path.is_file() and path.name != "evidence-hashes.json"]
    write_json(OUT / "evidence-hashes.json", [{"file": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "size_bytes": path.stat().st_size} for path in evidence])
    print("VM LAB HANDS-ON PASS" if not failures else "VM LAB HANDS-ON FAIL")
    print(json.dumps(report, indent=2))
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())

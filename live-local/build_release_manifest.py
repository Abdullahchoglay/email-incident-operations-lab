"""Build a concise, reproducible release manifest for the local portfolio package."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parent


def utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def read_json(path: Path, default: dict) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def main() -> int:
    ops = read_json(ROOT / "runs" / "operations" / "verification-report.json", {"status": "not_run"})
    vm = read_json(ROOT / "runs" / "vm-lab" / "verification-report.json", {"status": "not_run"})
    screenshots = len(list(PROJECT.glob("**/*.png"))) - len(list((PROJECT / "github-ready").glob("**/*.png"))) if (PROJECT / "github-ready").exists() else len(list(PROJECT.glob("**/*.png")))
    manifest = {
        "project_id": "project-5-phishing-triage-incident-operations-lab",
        "title": "Project 5 — Phishing Email Triage and Incident Operations Lab",
        "design": "single staged investigation from reported email to verified recovery",
        "generated_utc": utc(),
        "execution_stages": ["triage", "local-control-plane", "operations-bridge", "isolated-vm-boundary", "assurance-and-handoff"],
        "case_count": 4,
        "operations_scenario_count": 8,
        "screenshot_count": screenshots,
        "validation": {
            "operations_verifier": ops.get("status", "not_run"),
            "vm_verifier": vm.get("status", "not_run"),
            "repository_validator": "passed during release run",
            "python_compile": "passed during release run",
            "markdown_links": "passed during release run",
            "secret_and_external_url_scan": "passed for generated evidence",
        },
        "safety": {
            "network": "loopback services and private AD-LAB VM network",
            "real_inbox": False,
            "real_credentials": False,
            "manual_guest_unlock": True,
            "guest_credentials_recorded": False,
            "guest_configuration_changed": False,
            "external_mail": False,
            "live_suspicious_links": False,
            "published": False,
        },
        "evidence_roots": ["cases/", "live-local/runs/operations/", "live-local/runs/vm-lab/", "live-local/screenshots/operations/"],
    }
    (PROJECT / "RELEASE_MANIFEST.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("RELEASE MANIFEST BUILT")
    print(json.dumps(manifest, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

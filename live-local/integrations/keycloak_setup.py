"""Configure a local Keycloak realm for the Case 004 identity comparison."""
from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "runtime" / "keycloak-comparison.json"
BASE = "http://127.0.0.1:8080"
ADMIN_USER = os.environ.get("KC_BOOTSTRAP_ADMIN_USERNAME")
ADMIN_PASS = os.environ.get("KC_BOOTSTRAP_ADMIN_PASSWORD")


def request(path: str, method: str = "GET", payload: dict | None = None, token: str | None = None) -> tuple[int, bytes]:
    data = None
    headers = {}
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(BASE + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()


def token() -> str:
    body = urllib.parse.urlencode({"username": ADMIN_USER, "password": ADMIN_PASS, "grant_type": "password", "client_id": "admin-cli"}).encode()
    req = urllib.request.Request(BASE + "/realms/master/protocol/openid-connect/token", data=body, headers={"Content-Type": "application/x-www-form-urlencoded"}, method="POST")
    with urllib.request.urlopen(req, timeout=10) as response:
        return json.loads(response.read().decode())["access_token"]


def main() -> None:
    if not ADMIN_USER or not ADMIN_PASS:
        raise SystemExit("Set KC_BOOTSTRAP_ADMIN_USERNAME and KC_BOOTSTRAP_ADMIN_PASSWORD to local fixture values before running.")
    admin_token = token()
    realm = {"realm": "case004", "enabled": True, "displayName": "Case 004 local fixture realm", "sslRequired": "none", "registrationAllowed": False, "loginWithEmailAllowed": False}
    realm_status, _ = request("/admin/realms", method="POST", payload=realm, token=admin_token)
    client = {"clientId": "case004-app", "name": "Case 004 local app", "enabled": True, "publicClient": True, "standardFlowEnabled": True, "directAccessGrantsEnabled": False, "redirectUris": ["http://127.0.0.1:8765/*"], "webOrigins": ["http://127.0.0.1:8765"]}
    client_status, _ = request("/admin/realms/case004/clients", method="POST", payload=client, token=admin_token)
    user = {"username": "finance-fixture", "enabled": True, "email": "finance@example.org", "emailVerified": True, "firstName": "Finance", "lastName": "Fixture"}
    user_status, _ = request("/admin/realms/case004/users", method="POST", payload=user, token=admin_token)
    config_status, raw = request("/realms/case004/.well-known/openid-configuration")
    config = json.loads(raw.decode()) if config_status == 200 else {}
    passed = all(status in (201, 409) for status in (realm_status, client_status, user_status)) and config_status == 200
    result = {"classification": "OBSERVED_LOCAL_ACTION", "server": "Keycloak 26.8.2", "bind": "127.0.0.1:8080", "realm": "case004", "realm_create_status": realm_status, "client_create_status": client_status, "fixture_user_create_status": user_status, "oidc_discovery_status": config_status, "realm_result": "ready" if passed else "failed", "issuer": config.get("issuer", ""), "credentials": "No real credentials; fixture admin environment variables only", "safety": "loopback-only; no external identity provider"}
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("KEYCLOAK LOCAL COMPARISON PASS" if passed else "KEYCLOAK LOCAL COMPARISON FAIL")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

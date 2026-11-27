# Local integration fixtures

## Keycloak

The lab downloaded Keycloak 26.8.2 and a local Temurin 21 runtime outside the GitHub-ready handoff. `keycloak_setup.py` creates a local `case004` realm, a public test client, and a fixture user, then verifies OIDC discovery on loopback. No real identity provider, credentials, or account is used.

## Velociraptor

The Velociraptor 0.77.3 Windows AMD64 binary was downloaded and hash-verified against the official release value. It requests elevation for execution, so this lab does not install a service or run it against the real workstation. `velociraptor_replay.py` provides a safe offline artifact replay over the Case 004 event ledger using the same evidence boundaries.

## CTI interoperability

`cti_interop.py` converts the existing STIX bundle into an offline MISP-style event and an OpenCTI-style entity/relationship mapping. Nothing is published or synchronized.

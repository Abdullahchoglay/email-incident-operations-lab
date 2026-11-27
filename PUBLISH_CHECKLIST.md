# Publish checklist

Use this checklist before changing the GitHub repository from private to public.

## Content and safety

- [ ] All mail, DNS, identity, endpoint, and business data is synthetic or sanitized.
- [ ] Links are inert and use reserved example domains or loopback addresses.
- [ ] No credentials, tokens, private keys, personal data, cloud identifiers, or real inbox content remain.
- [ ] `SAFETY.md`, `SECURITY.md`, and the README describe the local-only boundary.
- [ ] Screenshots do not expose hostnames, usernames, serials, or secrets.

## Reproducibility

- [ ] Run `pwsh -NoProfile -File .\tools\validate_lab.ps1`.
- [ ] Run `python -m compileall -q live-local`.
- [ ] Run `python live-local\verify_operations.py`.
- [ ] Run `python live-local\verify_vm_lab.py`.
- [ ] If live services are started, run `python live-local\verify_live.py` and stop the services afterward.
- [ ] Confirm the working tree is clean and temporary VMs/services are stopped.

## Presentation

- [ ] Walk through `DEMO_WALKTHROUGH.md` and `OPS_OPERATOR_WALKTHROUGH.md`.
- [ ] Point reviewers to `EVIDENCE_INDEX.md`, `ROLE_SKILLS_MATRIX.md`, and `RELEASE_MANIFEST.json`.
- [ ] Explain what is observed locally, what is simulated, and what the project does not prove.
- [ ] Review the GitHub Actions result after the first public push.


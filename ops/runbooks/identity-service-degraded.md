# Runbook: identity or OIDC degradation

1. Confirm the dependency health endpoint and capture the error.
2. Separate service unavailability from malicious OAuth consent.
3. Preserve client ID, scopes, consent, and sign-in evidence.
4. Recover only the local fixture and record the change.
5. Re-run the health probe and verify that the incident record identifies the synthetic boundary.

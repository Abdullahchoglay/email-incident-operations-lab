# MITRE ATT&CK mapping (defensive use)

This is a behavior mapping, not a claim that a real adversary or malware family was identified.

| ATT&CK technique | Case | Evidence status | Interpretation |
|---|---|---|---|
| T1566.002 — Phishing: Spearphishing Link | 002, 003 | Modeled in synthetic email | Both messages use an inert link lure. |
| T1204.001 — User Execution: Malicious Link | 003 | Observed in synthetic endpoint log | A workstation browser navigation is recorded after delivery. |
| T1056.002 — Input Capture: GUI Input Capture | 003 | Not evidenced | No form POST or credential submission is present; do not claim this technique occurred. |
| T1078 — Valid Accounts | 003 | Not evidenced | Identity logs show no matching sign-in; this is an investigation question, not a finding. |
| T1528 — Steal Application Access Token | Extension C | Modeled extension | OAuth consent or device-code token issuance can create impact without password submission. |

## Why include this mapping?

It shows disciplined ATT&CK use: map only what the evidence supports, explicitly label modeled or absent behaviors, and avoid turning a phishing theme into a compromise claim.

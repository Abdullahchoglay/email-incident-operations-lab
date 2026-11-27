# Escalation matrix

| Trigger | Primary owner | Handoff | Required evidence | Closure gate |
|---|---|---|---|---|
| SMTP backlog or delivery-state change | NOC | Mail operations / incident lead | Message IDs, recipients, queue count | Post-action inventory |
| OAuth, token, or identity service issue | Application administrator | Identity owner / incident lead | Client, scopes, consent, sign-in state | Recovery probe and token review |
| Endpoint click or process evidence | Systems administrator | SOC / incident lead | Host, process, browser/download state | Triage package and containment state |
| DNS, route, certificate, or capacity issue | Infrastructure administrator | NOC / platform owner | Dependency path, probe output, change ID | Recovery probe and rollback record |
| Confirmed compromise | Incident lead | All affected owners | Evidence hashes and business impact | Residual-risk statement |

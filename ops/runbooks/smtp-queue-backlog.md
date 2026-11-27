# Runbook: SMTP queue backlog

1. Preserve Message-ID, recipients, delivery state, and UTC window.
2. Check the local SMTP API and distinguish test fixtures from the reported cluster.
3. Escalate to mail operations if backlog or purge coverage is uncertain.
4. Use the narrowest approved remediation.
5. Re-query the inventory and record the post-action count.
6. Close only after the evidence hash and recovery check pass.

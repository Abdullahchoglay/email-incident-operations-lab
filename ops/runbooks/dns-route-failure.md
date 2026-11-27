# Runbook: DNS or route dependency failure

1. Identify the affected service and dependency path.
2. Use a loopback probe for the lab; never resolve or connect to external hosts.
3. Classify the fault as synthetic when it is injected by the scenario runner.
4. Record the approved change and rollback ID.
5. Verify the recovery probe and retain the failed probe output.

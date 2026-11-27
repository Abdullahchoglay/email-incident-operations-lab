# Runbook: failed action and rollback

1. Preserve the failure message and the original state.
2. Stop the failed action; do not broaden scope to make it succeed.
3. Record a rollback ID and return to the last safe fixture state.
4. Retry through the approved local adapter.
5. Verify the result independently and note any residual uncertainty.

# Defensive detection logic (tool-agnostic)

These are pseudocode detections for a business to adapt to its mail gateway, SIEM, EDR, or data lake. They are intentionally not tied to a paid product.

## Rule 1 — authentication failure plus impersonation

```text
WHEN message.delivery_state IN (delivered, junk, released)
 AND message.dmarc_result = fail
 AND (lookalike(display_name, from_domain) OR reply_to_domain != from_domain)
THEN create phishing_candidate
     attach message_id, recipients, delivery_state, auth_results
```

## Rule 2 — click with post-click behavioral chain

```text
WHEN endpoint.browser_navigation matches message.url_host
 AND endpoint.timestamp - message.delivery_timestamp <= 30 minutes
THEN correlate click

IF download_count > 0 OR form_post_count > 0 OR suspicious_child_process = true
THEN escalate priority and start endpoint containment review
```

This mirrors the useful behavioral chain of link handling → network activity → download/write or follow-on execution. A click alone is not proof of credential submission.

## Rule 3 — possible identity impact

```text
WHEN confirmed_click = true
 AND (identity.sign_in_anomaly OR identity.mfa_fatigue OR identity.oauth_consent
      OR identity.token_issuance OR mailbox.new_forwarding_rule)
THEN escalate to suspected account compromise
```

## Rule 4 — campaign clustering

```text
cluster by normalized_subject, sender_pattern, message_id_family,
           url_host_or_token, attachment_hash, and delivery_window
then count recipients and latest_delivery_state
```

Do not rely on exact subject or exact URL alone; attackers mutate text and redirectors.

## Tuning safeguards

- Exclude known security-scan infrastructure from user-click rules.
- Keep phishing-simulation mail in a separate test classification.
- Require a rollback path before automated purge or blocking.
- Log the rule version, evidence window, action owner, and approval.
- Measure false positives and missed related recipients, not just alert volume.

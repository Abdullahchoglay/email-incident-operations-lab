# Tabletop exercise: run the lab like a business incident

Use the three core cases as a 30–45 minute discussion exercise. One person acts as incident lead; others act as Tier 1, messaging admin, identity, endpoint, and business owner.

## Inject 0 — initial report

Give the team only the message header and reporter statement. Ask: what must be preserved, and what must not be clicked?

## Inject 1 — delivery scope

Reveal mail-gateway evidence. Ask: who else received it, what delivery states exist, and who approves purge?

## Inject 2 — user interaction

For Case 003, reveal the DNS and endpoint event three minutes after delivery. Ask: is this a click, a scanner, or an unrelated event? What corroborates it?

## Inject 3 — identity ambiguity

Reveal “no matching sign-in” but state that the log window is incomplete. Ask: what can be concluded, what remains unknown, and who owns the next search?

## Inject 4 — business pressure

The business owner says the message might be a real supplier request and asks Security not to purge it. Ask: what safe validation path preserves business continuity without using the email link?

## Inject 5 — post-incident improvement

Ask the team to choose one detection, one process, and one user-experience improvement. Record an owner and measurable outcome for each.

## Exercise scoring

| Area | 0 | 1 | 2 |
|---|---|---|---|
| Evidence preservation | Clicks or changes state | Preserves some evidence | Preserves message, identifiers, and window |
| Scope | Single mailbox only | Searches one related source | Scopes recipients, variants, delivery states |
| Interaction assessment | Calls click “compromise” | Notes uncertainty | Separates click, submission, sign-in, and unknowns |
| Business response | Unbounded purge/reset | Escalates everything | Proportional actions with approval gates |
| Closure | No owner or metric | Narrative only | Owner, evidence, action, and measurable follow-up |

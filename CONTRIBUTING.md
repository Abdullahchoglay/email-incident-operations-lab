# Contributing safely

This repository is a local, synthetic cybersecurity lab. Contributions should keep that boundary intact.

## Before opening a change

1. Use fictional identities, reserved example domains, inert links, and synthetic logs.
2. Do not include real mailbox data, credentials, tokens, personal data, production hostnames, or cloud tenant identifiers.
3. Label observed local findings, simulated events, assumptions, and unknowns separately.
4. Keep responders bounded to loopback services or the documented isolated VM network.
5. Run the static validation commands in `PUBLISH_CHECKLIST.md` and leave temporary services stopped.

## Evidence changes

When changing evidence, update the associated hash manifest and verification report. If a screenshot changes, update `SCREENSHOTS.md` and any evidence index references. Explain why the change improves the investigation or the operator workflow.

## Scope

This is a portfolio lab, not a production incident-response platform. New integrations should be replayable offline and should not require a cloud trial, paid account, real inbox, or live suspicious destination.


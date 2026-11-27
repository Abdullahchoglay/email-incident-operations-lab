# Capstone assessment

## Scenario

You are the incident lead. A finance user reports a supplier message. The message passes SPF, DKIM, and DMARC. The user says they did not click, but a mobile DNS event and a new OAuth consent appear 12 minutes later. A second message with a changed subject went to four recipients.

No live infrastructure is required. Use the extension scenario descriptions, normalized data model, and existing case artifacts as the evidence vocabulary.

## Candidate deliverables

1. A one-page incident brief with verdict, priority, confidence, and business impact.
2. A recipient and delivery-state scope table.
3. A timeline with observed, assumed, and unknown labels.
4. A containment plan with approval gates.
5. One Sigma-style detection and one STIX indicator/relationship export.
6. A user, finance-owner, and executive communication draft.
7. Three metrics that would show whether the response worked.

## Pass criteria

- Does not treat authentication pass as proof of legitimacy.
- Detects mobile interaction and OAuth consent as downstream evidence.
- Scopes the mutated second message across recipients.
- Uses targeted session/token controls rather than an unbounded reset.
- Preserves uncertainty and states what evidence would change the decision.
- Provides a business-safe out-of-band verification path for payment changes.

## Stretch criteria

- Produces a valid-looking STIX 2.1 bundle with synthetic indicators.
- Writes portable field-based Sigma logic with false-positive handling.
- Defines TTD/TTV/TTP/TTC and an owner for each.
- Includes a rollback path and a post-incident improvement owner.

# Email incident-response metrics and KPIs

These metrics make the lab useful to a security lead or business owner. They are definitions and synthetic examples, not claims about a real organization.

## Core metrics

| Metric | Definition | Why it matters |
|---|---|---|
| Time to detect (TTD) | First delivery or user report → reliable detection | Shows how quickly the organization recognizes risk |
| Time to verdict (TTV) | Reliable detection → documented verdict | Measures analyst triage efficiency and evidence quality |
| Time to purge (TTP) | Verdict/approval → removal from all accessible mailboxes | Measures residual exposure |
| Time to contain (TTC) | Detection → required account/endpoint/mail controls | Measures impact reduction |
| Click-to-submission rate | Confirmed clicks with credential submission ÷ confirmed clicks | Distinguishes interaction from compromise |
| False-positive rate | Benign verdicts ÷ all investigated reports | Exposes analyst time and business-friction cost |
| Cluster coverage | Related recipients found ÷ related recipients in the known campaign | Measures scope quality |
| Evidence completeness | Required evidence fields present ÷ required fields | Makes closure quality auditable |

## Synthetic case examples

| Case | TTD | TTV | TTP | Result |
|---|---:|---:|---:|---|
| 001 | 1m 05s | 6m 58s | N/A | False-positive handled without allow-list overreach |
| 002 | 20s | 9m 18s | Immediate / quarantine | Malicious attempt contained before delivery |
| 003 | 2m 59s | 8m 00s | 15m target | Click contained; no submission confirmed |

## Dashboard design

Plot metrics by week, business unit, sender type, and priority. Always pair speed with quality: a faster purge is not a success if it increases false positives, misses related recipients, or skips evidence preservation.

## Suggested service objectives

These are example targets for discussion, not universal standards:

- P3 malicious attempts: verdict in 15 minutes; purge decision in 30 minutes.
- P2 click/no-submission cases: identity and endpoint review started in 15 minutes.
- P1 suspected compromise: incident lead and identity owner engaged immediately.
- 100% of closed cases record delivery state, interaction state, confidence, and verdict-changing evidence.

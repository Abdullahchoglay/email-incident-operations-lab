# Hands-on exercises

These exercises are designed to be completed offline from the files in this repository. Do not normalize an inert URL into a clickable link.

## Exercise 1 — Header anatomy

For each case, write down the visible `From`, `Reply-To`, `Return-Path`, SPF identity, DKIM `d=`, and DMARC result. Explain whether the visible sender and authenticated sender align.

## Exercise 2 — Authentication caveats

Explain why Case 001 is not automatically safe just because SPF, DKIM, and DMARC pass. Then explain why Case 003 is not automatically safe just because SPF passes.

## Exercise 3 — Evidence correlation

For Case 003, correlate the mail-delivery time, DNS query, endpoint navigation, and identity search. Which event is direct evidence of a click, and which events are only supporting context?

## Exercise 4 — Negative evidence

Write a one-sentence statement about Case 002 that accurately describes the lack of interaction evidence without claiming universal absence.

## Exercise 5 — Severity decision

Assign P4/P3/P2/P1 to each case using [`ANALYST_PLAYBOOK.md`](ANALYST_PLAYBOOK.md). Defend the decision using impact, not only maliciousness.

## Exercise 6 — Scope expansion

Design three searches for a related campaign: one mail-gateway search, one DNS/endpoint search, and one identity search. Use fields rather than live queries.

## Exercise 7 — Response writing

Draft a 5-sentence SOC handoff for Case 003 that includes the verdict, confidence, immediate containment, user communication, and the evidence that would escalate it.

## Exercise 8 — Change the verdict

Choose one new artifact that would change each case's verdict. State why it is decision-changing and what response would follow.

## Suggested grading rubric

| Area | Strong answer |
|---|---|
| Header interpretation | Distinguishes envelope identity, DKIM signing domain, and visible `From`. |
| Correlation | Uses timestamp, source, and user/host context; avoids unsupported causality. |
| Decision | Separates maliciousness from impact and gives a confidence level. |
| Response | Proportional, evidence-preserving, and clear about escalation conditions. |

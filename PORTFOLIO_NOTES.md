# Portfolio and interview notes

## What this project proves

- Email-header literacy beyond a gateway's single verdict
- SPF, DKIM, DMARC, and alignment interpretation
- Evidence correlation across mail, DNS, endpoint, and identity sources
- Timeline construction and uncertainty handling
- Severity decisions based on impact and exposure
- Proportional containment and clear SOC communication
- Safe, reproducible lab design with synthetic artifacts

## Resume bullets

- Built an offline phishing-email triage lab with three synthetic cases covering benign lookalikes, blocked credential-phishing attempts, and confirmed clicks without credential submission.
- Correlated mail-gateway, DNS, endpoint, and identity telemetry into UTC timelines with explicit observed, assumed, and unknown evidence states.
- Applied SPF/DKIM/DMARC alignment analysis, severity scoring, response recommendations, and MITRE ATT&CK behavior mapping without overstating compromise.
- Built a simulation-only Case 004 response run that purges a clustered message, revokes sessions/tokens and OAuth consent, removes mailbox forwarding, isolates an endpoint, hashes evidence, and independently verifies eight containment assertions.

## Five-minute interview walkthrough

1. Start with the comparison table and explain why the three messages do not receive the same response.
2. Open Case 001 to show that authentication passes still require business-context confirmation.
3. Open Case 002 to show attempted maliciousness without confirmed impact.
4. Open Case 003 to show how a click changes severity and expands endpoint/identity investigation.
5. Run Case 004’s response console and open the before/after proof plus independent verification output.
6. Finish with the exercise rubric and explain the safety boundary.

## Limitations to disclose

This lab uses synthetic evidence, no real mail platform, and no cloud/SIEM integration. It demonstrates analytical reasoning and documentation quality; it does not claim production telemetry coverage or real-world vendor validation.

## Scope boundary

The lab deliberately stops before production tenant connectivity, public hosting, guest-level credentialed administration, external CTI sharing, and real endpoint isolation. Those controls would require a separately governed environment. The current package instead provides reproducible local evidence, clear production mappings, and an isolated VM lifecycle boundary.

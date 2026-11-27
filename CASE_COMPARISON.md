# Comparative analysis: three messages, three decisions

The project is deliberately comparative. It shows why triage cannot be reduced to “the sender passed authentication” or “the user clicked.”

| Signal | Case 001: legitimate-looking invoice | Case 002: quarantined credential phish | Case 003: click with no submission | Case 004: confirmed token compromise |
|---|---|---|---|
| Visible sender | Vendor billing domain | Lookalike brand domain | Lookalike brand domain | Authenticated partner domain |
| SPF | Pass | Fail | Pass for sending domain | Pass |
| DKIM | Pass, aligned | None | Pass, not aligned to visible `From` | Pass, aligned |
| DMARC | Pass | Fail | Fail | Pass |
| Mail disposition | Delivered | Quarantined | Delivered with warning | Delivered to five recipients |
| DNS from user endpoint | None | None | Present | Present |
| Browser/endpoint activity | None | None | Blocked navigation | Blocked navigation; no malware execution |
| Credential/identity evidence | None | None | No matching sign-in or POST | OAuth consent, token issuance, high-risk sign-in |
| Verdict | Benign / legitimate | Malicious attempt | Malicious attempt with confirmed click | Confirmed account/token compromise |
| Priority | P4 | P3 | P2 | P1 |

## The important comparisons

1. **Authentication is evidence, not a verdict.** Case 001 has aligned passes, but business confirmation still matters. Case 003 has an SPF pass that does not rescue a DMARC alignment failure.
2. **Quarantine changes exposure.** Case 002 is malicious, but the available evidence supports no confirmed interaction.
3. **A click changes the response even without proof of submission.** Case 003 deserves endpoint and identity investigation because the user interacted.
4. **Negative evidence has a boundary.** “No event in the supplied window” is not the same as “no event anywhere.”
5. **Authentication can pass during compromise.** Case 004 demonstrates a compromised partner mailbox: technical sender authenticity does not prove that the account is acting legitimately.

## Interview-ready summary

> I separate sender authenticity, malicious intent, and user impact. I preserve the message, interpret SPF/DKIM/DMARC alignment, correlate mail/DNS/endpoint/identity events, and build a UTC timeline. The response is proportional: purge and scope for a blocked attempt, targeted containment for a click, and account-compromise response only when credential or identity evidence supports it.

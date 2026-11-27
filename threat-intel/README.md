# Threat-intelligence interchange

`stix-bundle.json` is a synthetic STIX 2.1 bundle derived from Case 003. It demonstrates how a phishing investigation can export indicators, observed data, notes, and relationships without publishing live infrastructure.

Safety rules:

- Every domain uses a reserved example namespace.
- IPs use documentation ranges.
- The bundle contains no real victim, credential, malware, or live URL.
- Treat the bundle as a format demonstration, not production intelligence.

STIX is useful here because it represents CTI as connected objects and relationships rather than a flat IOC list.

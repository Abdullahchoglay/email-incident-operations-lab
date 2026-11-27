# Detection content

The YAML files under `sigma/` are safe, synthetic Sigma-style rules. They demonstrate portable detection logic and field-based correlations; they do not query a live SIEM.

Each rule includes a log source, detection selections, false-positive considerations, ATT&CK tags, and a severity level. Adapt field names to the target platform after validating the local schema.

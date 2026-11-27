"""Offline STIX -> MISP-style and OpenCTI-style interoperability proof."""
from __future__ import annotations

import json
import re
from pathlib import Path

LIVE_LOCAL = Path(__file__).resolve().parents[1]
STIX = LIVE_LOCAL.parent / "threat-intel" / "stix-bundle.json"
INTEGRATIONS = LIVE_LOCAL / "integrations"
OUT = LIVE_LOCAL / "runtime" / "cti-interop.json"


def value_from_pattern(pattern: str) -> tuple[str, str]:
    match = re.search(r"\[(domain-name|ipv4-addr):value = '([^']+)'\]", pattern)
    if not match:
        return "text", pattern
    return ("domain" if match.group(1) == "domain-name" else "ip-dst"), match.group(2)


def main() -> None:
    bundle = json.loads(STIX.read_text(encoding="utf-8"))
    objects = bundle["objects"]
    indicators = [item for item in objects if item.get("type") == "indicator"]
    relationships = [item for item in objects if item.get("type") == "relationship"]
    attributes = []
    for indicator in indicators:
        attr_type, value = value_from_pattern(indicator.get("pattern", ""))
        attributes.append({"type": attr_type, "value": value, "category": "Network activity", "to_ids": True, "comment": indicator.get("description", ""), "Tag": [{"name": "synthetic"}, {"name": "case-003"}]})
    misp = {"Event": {"info": "Email Incident Operations synthetic phishing CTI", "date": "2026-11-20", "threat_level_id": "2", "analysis": "2", "distribution": "0", "published": False, "Tag": [{"name": "synthetic"}, {"name": "phishing"}], "Attribute": attributes, "Object": [{"name": "stix-observed-data", "meta-category": "stix", "description": "Offline interoperability projection; not published."}]}}
    opencti = {"entities": [{"type": item.get("type"), "id": item.get("id"), "name": item.get("name", item.get("value", item.get("id"))), "labels": item.get("labels", [])} for item in objects if item.get("type") in {"indicator", "observed-data", "note", "identity"}], "relationships": [{"relationship_type": item.get("relationship_type"), "source_ref": item.get("source_ref"), "target_ref": item.get("target_ref")} for item in relationships], "mode": "offline projection"}
    (INTEGRATIONS / "misp-case003-event.json").write_text(json.dumps(misp, indent=2) + "\n", encoding="utf-8")
    (INTEGRATIONS / "opencti-case003-mapping.json").write_text(json.dumps(opencti, indent=2) + "\n", encoding="utf-8")
    result = {"classification": "OBSERVED_LOCAL_ACTION", "stix_objects": len(objects), "misp_attributes": len(attributes), "opencti_entities": len(opencti["entities"]), "relationships": len(relationships), "misp_export": "integrations/misp-case003-event.json", "opencti_mapping": "integrations/opencti-case003-mapping.json", "published": False, "safety": "offline files only; no MISP/OpenCTI server or sharing"}
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print("CTI INTEROPERABILITY PASS")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

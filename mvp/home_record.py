"""The customer's "My Home" record: a small JSON file the CUSTOMER downloads and keeps.

Nothing is stored on a server: it lives in the page while open, and the customer can download
it and upload it again next time. Everything in it is redacted (no phone numbers, addresses…).
"""

from __future__ import annotations

import json
import time
import uuid

import guardrails

MAX_ENTRIES = 50


def empty() -> dict:
    return {"version": 1, "home_notes": "", "entries": []}


def _clean(obj):
    if isinstance(obj, str):
        return guardrails.redact(obj)[:2000]
    if isinstance(obj, list):
        return [_clean(x) for x in obj][:30]
    if isinstance(obj, dict):
        return {str(k)[:60]: _clean(v) for k, v in obj.items()}
    return obj


def add_from_note(record: dict, note: dict, service: dict | None) -> dict:
    entry = {
        "id": uuid.uuid4().hex[:8],
        "date": time.strftime("%Y-%m-%d"),
        "title": note.get("title", ""),
        "problem_summary": note.get("problem_summary", ""),
        "symptoms": note.get("symptoms", []),
        "already_tried": note.get("already_tried", []),
        "appliance_details": note.get("appliance_details", ""),
        "service_category": (service or {}).get("category", ""),
        "what_to_search": (service or {}).get("what_to_search", ""),
        "outcome": "",  # the customer fills this in after the visit
    }
    record["entries"] = ([_clean(entry)] + record.get("entries", []))[:MAX_ENTRIES]
    return entry


def dumps(record: dict) -> str:
    return json.dumps(record, ensure_ascii=False, indent=1)


def loads(raw: bytes | str) -> dict:
    """Load an uploaded record. Raises ValueError if it isn't a valid record file."""
    try:
        data = json.loads(raw)
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise ValueError("That file isn't a My Home record.") from exc
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        raise ValueError("That file isn't a My Home record.")
    rec = empty()
    rec["home_notes"] = _clean(str(data.get("home_notes", "")))
    rec["entries"] = [_clean(e) for e in data["entries"] if isinstance(e, dict)][:MAX_ENTRIES]
    return rec


def summary_for_model(record: dict, max_entries: int = 8) -> str:
    """Compact text version of the record for the model. Empty string if there's nothing in it."""
    parts = []
    if record.get("home_notes", "").strip():
        parts.append(f"Home notes: {record['home_notes'].strip()}")
    for e in record.get("entries", [])[:max_entries]:
        bits = [f"{e.get('date', '')}: {e.get('title') or e.get('problem_summary', '')}"]
        if e.get("appliance_details"):
            bits.append(f"appliance: {e['appliance_details']}")
        if e.get("already_tried"):
            bits.append("tried: " + "; ".join(e["already_tried"]))
        if e.get("service_category"):
            bits.append(f"service looked for: {e['service_category']}")
        if e.get("outcome"):
            bits.append(f"outcome: {e['outcome']}")
        parts.append(" | ".join(bits))
    return "\n".join(parts)

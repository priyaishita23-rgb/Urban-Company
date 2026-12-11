"""Shared helpers for collectors.

Every collected item is saved in one common shape (one JSON object per line):
    id, source, url, date, rating, title, text, meta

Privacy rule: collectors never save usernames, profile pictures or other
personal identifiers. Raw files live in data/raw/, which git ignores.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)


def make_id(source: str, native_id: str) -> str:
    """Stable, non-reversible id so we can dedupe without keeping native ids."""
    return f"{source}:{hashlib.sha1(native_id.encode()).hexdigest()[:12]}"


def to_iso(value) -> str | None:
    if value is None:
        return None
    if isinstance(value, datetime):
        if value.tzinfo is None:
            value = value.replace(tzinfo=timezone.utc)
        return value.isoformat()
    return str(value)


def record(*, source, native_id, text, url=None, date=None, rating=None, title=None, **meta) -> dict:
    return {
        "id": make_id(source, str(native_id)),
        "source": source,
        "url": url,
        "date": to_iso(date),
        "rating": rating,
        "title": title,
        "text": (text or "").strip(),
        "meta": meta,
    }


def write_jsonl(name: str, rows: list[dict]) -> Path:
    """Write rows to data/raw/<name>.jsonl, dropping duplicates and empty texts."""
    seen, out = set(), []
    for r in rows:
        if not r["text"] or r["id"] in seen:
            continue
        seen.add(r["id"])
        out.append(r)
    path = RAW_DIR / f"{name}.jsonl"
    with path.open("w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"wrote {len(out)} rows -> {path.relative_to(ROOT)}")
    return path

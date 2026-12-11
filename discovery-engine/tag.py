"""AI tagging step of the discovery engine.

Reads every collected review/post, sends them to Claude in batches of 25, and
gets back structured tags (theme codes, return signal, alternative used,
"nothing went wrong" flag, category, household, how they found UC, and a short
supporting quote). Results are appended to data/processed/tags.jsonl, so the
script can be stopped and re-run without paying twice.

Usage:
    .venv/bin/python discovery-engine/tag.py              # tag everything not yet tagged
    .venv/bin/python discovery-engine/tag.py --golden     # tag only the 20 golden-set items
    .venv/bin/python discovery-engine/tag.py --limit 100  # small trial run

Model: TAG_MODEL env var (default claude-opus-5-5 at low effort).
Credentials: ANTHROPIC_API_KEY in .env.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import anthropic
from dotenv import load_dotenv

from codebook import (ACQUISITION, ALTERNATIVES, CATEGORIES, CODEBOOK_TEXT, HOUSEHOLDS,
                      RETURN_SIGNALS, THEMES)

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed"
OUT.mkdir(parents=True, exist_ok=True)
load_dotenv(ROOT / ".env")

MODEL = os.getenv("TAG_MODEL", "claude-opus-5-5")
BATCH = 25
MIN_WORDS = 6  # shorter items ("good service") carry no reason; counted but not sent to the model
SOURCES = ["playstore", "appstore", "reddit", "youtube", "manual"]

SYSTEM = f"""You are a careful qualitative researcher labelling customer feedback about Urban Company (UC), an Indian home-services app (cleaning, AC service, plumbing, electricians, salon at home, etc.).

The research question: why do some customers book UC again within 90 days of a completed booking while many do not, especially when nothing went wrong with the booking?

Label each item with this codebook.

THEMES (primary = the single best fit; secondary = up to 2 more, only if clearly present):
{CODEBOOK_TEXT}

Field rules:
- return_signal: "returned" if they have clearly used UC more than once (regular customer, many bookings, using for years); "will_return" if they say they will book again; "wont_return" if they say they will stop, uninstalled, or never again; "switched" if they name what they moved to; else "unknown".
- alternatives: everything they used or recommend instead of UC. Use "none" only if nothing is mentioned.
- nothing_went_wrong: true ONLY if the person is not returning or is drifting away although the service itself was fine (e.g. R1-R7 with a good experience). False for complaints about bad service.
- category, household, acquisition: only from what the text says; otherwise "unknown".
- evidence: copy the shortest phrase (max 20 words) from the text that justifies the primary theme. Copy, do not paraphrase.
- Do not guess. Hindi/Hinglish text is fine; label it the same way.
Return one label object per input item, using the item's id exactly."""

ITEM_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "string"},
        "primary": {"type": "string", "enum": list(THEMES)},
        "secondary": {"type": "array", "items": {"type": "string", "enum": list(THEMES)}},
        "return_signal": {"type": "string", "enum": RETURN_SIGNALS},
        "alternatives": {"type": "array", "items": {"type": "string", "enum": ALTERNATIVES}},
        "competitor_named": {"type": "string"},
        "nothing_went_wrong": {"type": "boolean"},
        "category": {"type": "string", "enum": CATEGORIES},
        "household": {"type": "string", "enum": HOUSEHOLDS},
        "acquisition": {"type": "string", "enum": ACQUISITION},
        "city": {"type": "string"},
        "evidence": {"type": "string"},
    },
    "required": ["id", "primary", "secondary", "return_signal", "alternatives", "competitor_named",
                 "nothing_went_wrong", "category", "household", "acquisition", "city", "evidence"],
    "additionalProperties": False,
}
SCHEMA = {
    "type": "object",
    "properties": {"labels": {"type": "array", "items": ITEM_SCHEMA}},
    "required": ["labels"],
    "additionalProperties": False,
}


def load_items() -> list[dict]:
    items = []
    for src in SOURCES:
        path = RAW / f"{src}.jsonl"
        if path.exists():
            items += [json.loads(line) for line in path.open(encoding="utf-8")]
    return items


def already_tagged(path: Path) -> set[str]:
    if not path.exists():
        return set()
    return {json.loads(line)["id"] for line in path.open(encoding="utf-8")}


def tag_batch(client: anthropic.Anthropic, batch: list[dict]) -> list[dict]:
    payload = "\n".join(
        json.dumps({"id": it["id"], "source": it["source"], "stars": it.get("rating"),
                    "title": it.get("title"), "text": it["text"][:1500]}, ensure_ascii=False)
        for it in batch
    )
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        system=[{"type": "text", "text": SYSTEM, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": f"Label these {len(batch)} items (JSON lines):\n{payload}"}],
        output_config={"effort": "low", "format": {"type": "json_schema", "schema": SCHEMA}},
    )
    if response.stop_reason == "refusal":
        raise RuntimeError("model declined this batch")
    if response.stop_reason == "max_tokens":
        raise RuntimeError("output truncated (max_tokens)")
    text = next(b.text for b in response.content if b.type == "text")
    labels = json.loads(text)["labels"]
    wanted = {it["id"] for it in batch}
    return [lab | {"model": response.model} for lab in labels if lab["id"] in wanted]


def short_item_label(it: dict) -> dict:
    return {"id": it["id"], "primary": "P1" if (it.get("rating") or 0) >= 4 else "X", "secondary": [],
            "return_signal": "unknown", "alternatives": ["none"], "competitor_named": "",
            "nothing_went_wrong": False, "category": "unknown", "household": "unknown",
            "acquisition": "unknown", "city": "", "evidence": it["text"][:80], "model": "rule:too_short"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--golden", action="store_true", help="tag only the golden-set items")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    if not os.getenv("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY is empty in .env. Add your Claude API key first.")

    items = load_items()
    out_path = OUT / ("golden_ai.jsonl" if args.golden else "tags.jsonl")
    if args.golden:
        key = json.loads((ROOT / "data" / "interim" / "golden_set_key.json").read_text())
        ids = {k["id"] for k in key}
        items = [it for it in items if it["id"] in ids]
    done = already_tagged(out_path)
    todo = [it for it in items if it["id"] not in done]

    short = [it for it in todo if len(it["text"].split()) < MIN_WORDS and not args.golden]
    todo = [it for it in todo if it not in short]
    if args.limit:
        todo = todo[: args.limit]
    print(f"model={MODEL} | total={len(items)} already={len(done)} short(rule)={len(short)} to_send={len(todo)}")

    with out_path.open("a", encoding="utf-8") as f:
        for it in short:
            f.write(json.dumps(short_item_label(it), ensure_ascii=False) + "\n")

    client = anthropic.Anthropic()
    batches = [todo[i:i + BATCH] for i in range(0, len(todo), BATCH)]
    ok = failed = 0
    with ThreadPoolExecutor(max_workers=args.workers) as pool, out_path.open("a", encoding="utf-8") as f:
        futures = {pool.submit(tag_batch, client, b): b for b in batches}
        for fut in as_completed(futures):
            try:
                labels = fut.result()
            except (anthropic.APIStatusError, anthropic.APIConnectionError, RuntimeError, ValueError) as exc:
                failed += 1
                print(f"batch failed ({exc.__class__.__name__}: {str(exc)[:120]}); re-run to retry")
                continue
            for lab in labels:
                f.write(json.dumps(lab, ensure_ascii=False) + "\n")
            f.flush()
            ok += 1
            print(f"batches done {ok}/{len(batches)}", end="\r")
    print(f"\nfinished: {ok} batches ok, {failed} failed -> {out_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

"""Turn tags into numbers: theme shares, bias-corrected shares and opportunity scores.

Inputs:  data/raw/*.jsonl, data/raw/playstore_meta.json, data/processed/tags.jsonl
Outputs: data/processed/engine_dataset.jsonl (items + tags, no usernames; used by the app)
         data/processed/summary.json             (all numbers shown in the app and the deck)

Bias handling:
1. Negativity bias: the Play Store sample has equal numbers per star, but real ratings are
   86% 5-star. Each Play Store item gets weight = real share of its star / sample share, so
   "real-mix" shares describe the whole review base, not the angry tail.
2. Quiet leavers: we report the "nothing went wrong" share separately and how much evidence
   per source speaks to the after-service phase (reviews rarely do).

Usage: .venv/bin/python discovery-engine/analyze.py
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

from codebook import CONTROLLABILITY, QUIET_THEMES, THEMES

ROOT = Path(__file__).resolve().parents[1]
RAW, OUT = ROOT / "data" / "raw", ROOT / "data" / "processed"
NEGATIVE_RETURN = {"wont_return", "switched"}


def load_jsonl(p: Path) -> list[dict]:
    return [json.loads(line) for line in p.open(encoding="utf-8")] if p.exists() else []


def main() -> None:
    items = {}
    for src in ["playstore", "appstore", "reddit", "youtube", "manual"]:
        for it in load_jsonl(RAW / f"{src}.jsonl"):
            items[it["id"]] = it
    tags = {t["id"]: t for t in load_jsonl(OUT / "tags.jsonl")}

    meta = json.loads((RAW / "playstore_meta.json").read_text())
    hist = {int(k): v for k, v in meta["star_histogram"].items()}
    real_share = {s: hist[s] / sum(hist.values()) for s in hist}
    ps_counts = Counter(it["rating"] for it in items.values() if it["source"] == "playstore")
    sample_share = {s: ps_counts[s] / sum(ps_counts.values()) for s in ps_counts}

    def weight(it: dict) -> float:
        if it["source"] == "playstore" and it.get("rating") in sample_share:
            return real_share[it["rating"]] / sample_share[it["rating"]]
        return 1.0

    rows = []
    for iid, t in tags.items():
        it = items.get(iid)
        if not it:
            continue
        rows.append({**{k: it.get(k) for k in ["id", "source", "url", "date", "rating", "title", "text"]},
                     **{k: v for k, v in t.items() if k != "id"},
                     "weight": weight(it),
                     "substantive": t.get("model") != "rule:too_short"})
    with (OUT / "engine_dataset.jsonl").open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    sub = [r for r in rows if r["substantive"]]
    w_total = sum(r["weight"] for r in sub) or 1

    def themes_of(r):
        return [r["primary"], *r.get("secondary", [])]

    theme_stats = {}
    for code, name in THEMES.items():
        hits = [r for r in sub if code in themes_of(r)]
        neg = [r for r in hits if r["return_signal"] in NEGATIVE_RETURN]
        raw_share = len(hits) / (len(sub) or 1)
        real_mix = sum(r["weight"] for r in hits) / w_total
        neg_link = len(neg) / (len(hits) or 1)
        nww = sum(r["nothing_went_wrong"] for r in hits)
        by_cat = Counter(r["category"] for r in hits)
        score = round(100 * real_mix * (0.5 + neg_link) * CONTROLLABILITY.get(code, 0), 2)
        theme_stats[code] = {
            "name": name, "count": len(hits), "raw_share": round(raw_share, 4),
            "real_mix_share": round(real_mix, 4), "link_to_not_returning": round(neg_link, 3),
            "nothing_went_wrong_count": nww, "controllability": CONTROLLABILITY.get(code, 0),
            "opportunity_score": score, "top_categories": by_cat.most_common(5),
            "quiet": code in QUIET_THEMES,
        }

    by_source = defaultdict(Counter)
    for r in sub:
        by_source[r["source"]][r["primary"]] += 1

    summary = {
        "volumes": {"items_collected": len(items), "items_tagged": len(rows), "substantive": len(sub),
                    "by_source": Counter(it["source"] for it in items.values())},
        "playstore_bias": {"real_share": real_share, "sample_share": sample_share},
        "themes": theme_stats,
        "return_signal": Counter(r["return_signal"] for r in sub),
        "alternatives": Counter(a for r in sub for a in r["alternatives"] if a != "none"),
        "competitors": Counter(r["competitor_named"].strip().lower() for r in sub if r.get("competitor_named")),
        "nothing_went_wrong": {"count": sum(r["nothing_went_wrong"] for r in sub),
                               "share": round(sum(r["nothing_went_wrong"] for r in sub) / (len(sub) or 1), 4)},
        "categories": Counter(r["category"] for r in sub),
        "primary_by_source": {k: dict(v) for k, v in by_source.items()},
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2, default=list))
    top = sorted(theme_stats.items(), key=lambda kv: -kv[1]["opportunity_score"])[:6]
    print(f"tagged {len(rows)} ({len(sub)} substantive). Top opportunities:")
    for code, s in top:
        print(f"  {code} {s['name'][:50]:50} score={s['opportunity_score']} real_mix={s['real_mix_share']:.1%}")


if __name__ == "__main__":
    main()

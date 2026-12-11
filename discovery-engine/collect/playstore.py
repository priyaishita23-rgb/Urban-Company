"""Collect public Google Play reviews of the Urban Company app.

Bias handling: public reviews skew negative relative to how people actually
rate the app. So we take an equal-sized sample per star rating (stratified),
and save the app's real star histogram alongside it. The analysis step then
reweights each star bucket back to its true share, and can also report
results with and without 1-star reviews.

Usage:  .venv/bin/python discovery-engine/collect/playstore.py [per_star]
"""

from __future__ import annotations

import json
import sys
import time

from google_play_scraper import Sort, app, reviews

from common import RAW_DIR, record, write_jsonl

PACKAGE = "com.urbanclap.urbanclap"
PER_STAR = int(sys.argv[1]) if len(sys.argv) > 1 else 500


def fetch_star(score: int, target: int) -> list[dict]:
    rows, token = [], None
    while len(rows) < target:
        batch, token = reviews(
            PACKAGE,
            lang="en",
            country="in",
            sort=Sort.NEWEST,
            count=min(200, target - len(rows)),
            filter_score_with=score,
            continuation_token=token,
        )
        if not batch:
            break
        rows.extend(batch)
        if token is None or token.token is None:
            break
        time.sleep(1)  # be polite
    return rows


def main() -> None:
    details = app(PACKAGE, lang="en", country="in")
    histogram = dict(zip(["1", "2", "3", "4", "5"], details["histogram"]))
    (RAW_DIR / "playstore_meta.json").write_text(
        json.dumps(
            {
                "package": PACKAGE,
                "installs": details["installs"],
                "ratings": details["ratings"],
                "reviews": details["reviews"],
                "score": details["score"],
                "star_histogram": histogram,
                "sampling": f"stratified: up to {PER_STAR} newest reviews per star rating",
            },
            indent=2,
        )
    )

    out = []
    for star in range(1, 6):
        got = fetch_star(star, PER_STAR)
        print(f"{star}-star: {len(got)}")
        for r in got:
            out.append(
                record(
                    source="playstore",
                    native_id=r["reviewId"],
                    text=r["content"],
                    date=r["at"],
                    rating=r["score"],
                    helpful_votes=r.get("thumbsUpCount"),
                    app_version=r.get("reviewCreatedVersion"),
                    has_company_reply=bool(r.get("replyContent")),
                    # userName / userImage deliberately NOT saved
                )
            )
    write_jsonl("playstore", out)


if __name__ == "__main__":
    main()

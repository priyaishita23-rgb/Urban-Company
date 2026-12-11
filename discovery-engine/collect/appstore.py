"""Collect public App Store (India) reviews of the Urban Company app.

Uses Apple's public customer-reviews RSS feed: up to 10 pages x 50 reviews,
most recent first. No login, no key.

Usage:  .venv/bin/python discovery-engine/collect/appstore.py
"""

from __future__ import annotations

import time

import requests

from common import record, write_jsonl

APP_ID = "1032480595"  # "Urban Company: Home Services" on the India App Store
FEED = "https://itunes.apple.com/in/rss/customerreviews/page={page}/id={app}/sortby=mostrecent/json"


def main() -> None:
    out = []
    for page in range(1, 11):
        resp = requests.get(FEED.format(page=page, app=APP_ID), timeout=30)
        if resp.status_code != 200:
            print(f"page {page}: HTTP {resp.status_code}, stopping")
            break
        entries = resp.json().get("feed", {}).get("entry", [])
        # The first entry on page 1 can be the app itself, not a review.
        entries = [e for e in entries if "im:rating" in e]
        if not entries:
            break
        for e in entries:
            out.append(
                record(
                    source="appstore",
                    native_id=e["id"]["label"],
                    title=e.get("title", {}).get("label"),
                    text=e.get("content", {}).get("label"),
                    date=e.get("updated", {}).get("label"),
                    rating=int(e["im:rating"]["label"]),
                    app_version=e.get("im:version", {}).get("label"),
                    # author name deliberately NOT saved
                )
            )
        print(f"page {page}: {len(entries)}")
        time.sleep(1)
    write_jsonl("appstore", out)


if __name__ == "__main__":
    main()

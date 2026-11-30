"""
Fetch trending searches in Indonesia from Google Trends' public RSS feed.
Standard library only (Python 3.8+).

Writes:
  data/latest.csv   - the most recent snapshot
  data/history.csv  - every snapshot appended over time
"""
import csv
import os
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

FEED_URL = "https://trends.google.com/trending/rss?geo=ID"  # ID = Indonesia
FIELDS = ["fetched_at_utc", "keyword", "traffic", "published", "news_title", "news_url", "news_source"]


def local(tag):
    return tag.split("}")[-1]


def fetch_trends():
    req = urllib.request.Request(FEED_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        root = ET.fromstring(resp.read())

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    rows = []
    for item in root.iter("item"):
        row = dict.fromkeys(FIELDS, "")
        row["fetched_at_utc"] = now
        for child in item:
            name = local(child.tag)
            if name == "title":
                row["keyword"] = (child.text or "").strip()
            elif name == "approx_traffic":
                row["traffic"] = (child.text or "").strip()
            elif name == "pubDate":
                row["published"] = (child.text or "").strip()
            elif name == "news_item" and not row["news_title"]:
                for n in child:
                    nn = local(n.tag)
                    if nn == "news_item_title":
                        row["news_title"] = (n.text or "").strip()
                    elif nn == "news_item_url":
                        row["news_url"] = (n.text or "").strip()
                    elif nn == "news_item_source":
                        row["news_source"] = (n.text or "").strip()
        rows.append(row)
    return rows


def main():
    rows = fetch_trends()
    if not rows:
        raise SystemExit("No trends found - the feed format may have changed.")

    os.makedirs("data", exist_ok=True)

    with open("data/latest.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)

    history = "data/history.csv"
    new_file = not os.path.exists(history)
    with open(history, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new_file:
            w.writeheader()
        w.writerows(rows)

    for i, r in enumerate(rows, 1):
        print(f"{i:>2}. {r['keyword']} ({r['traffic'] or 'n/a'})")


if __name__ == "__main__":
    main()

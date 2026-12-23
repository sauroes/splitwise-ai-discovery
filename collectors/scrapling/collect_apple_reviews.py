import json
import time
from pathlib import Path
from datetime import datetime, timezone

import requests

APP_ID = "458023433"
COUNTRIES = ["us", "in", "gb", "ca", "au", "de", "fr"]
OUTPUT = Path("data/raw/apple_app_store_reviews.json")

records = {}

for country in COUNTRIES:
    print(f"\nCollecting {country.upper()} reviews...")

    for page in range(1, 11):
        url = (
            f"https://itunes.apple.com/{country}/rss/customerreviews/"
            f"page={page}/id={APP_ID}/sortby=mostrecent/json"
        )

        try:
            response = requests.get(
                url,
                headers={"User-Agent": "Mozilla/5.0"},
                timeout=30
            )

            if response.status_code != 200:
                print(f"Page {page}: HTTP {response.status_code}")
                break

            feed = response.json().get("feed", {})
            entries = feed.get("entry", [])

            if isinstance(entries, dict):
                entries = [entries]

            reviews = [
                entry for entry in entries
                if "im:rating" in entry
            ]

            if not reviews:
                print(f"Page {page}: no reviews")
                break

            for item in reviews:
                review_id = item.get("id", {}).get("label")

                if not review_id:
                    continue

                records[review_id] = {
                    "review_id": review_id,
                    "source": "Apple App Store",
                    "country": country.upper(),
                    "date": item.get("updated", {}).get("label"),
                    "rating": int(item["im:rating"]["label"]),
                    "title": item.get("title", {}).get("label", ""),
                    "text": item.get("content", {}).get("label", ""),
                    "author": item.get("author", {}).get("name", {}).get("label"),
                    "app_version": item.get("im:version", {}).get("label"),
                    "source_url": url,
                    "collection_method": "Apple public RSS feed",
                    "collected_at": datetime.now(timezone.utc).isoformat()
                }

            print(f"Page {page}: {len(reviews)} reviews")

        except Exception as error:
            print(f"Error on page {page}: {error}")
            break

        time.sleep(1)

data = list(records.values())
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

OUTPUT.write_text(
    json.dumps(data, indent=2, ensure_ascii=False),
    encoding="utf-8"
)

print("\n========== SUMMARY ==========")
print("Total unique reviews:", len(data))

for country in COUNTRIES:
    count = sum(1 for r in data if r["country"] == country.upper())
    print(f"{country.upper()}: {count}")

print("Saved to:", OUTPUT)

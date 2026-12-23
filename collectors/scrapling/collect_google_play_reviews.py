import json
import time
from pathlib import Path
from datetime import datetime, timezone

from google_play_scraper import reviews, Sort

APP_ID = "com.Splitwise.SplitwiseMobile"
TARGET = 5000
BATCH_SIZE = 200

all_reviews = []
token = None

print("Collecting Splitwise Google Play reviews...")

while len(all_reviews) < TARGET:
    remaining = TARGET - len(all_reviews)

    try:
        batch, token = reviews(
            APP_ID,
            lang="en",
            country="us",
            sort=Sort.NEWEST,
            count=min(BATCH_SIZE, remaining),
            continuation_token=token
        )

        if not batch:
            print("No more reviews available.")
            break

        all_reviews.extend(batch)
        print(f"Collected: {len(all_reviews)} / {TARGET}")

        if not token:
            print("No continuation token. Collection complete.")
            break

        time.sleep(1)

    except Exception as error:
        print("Collection stopped:", error)
        break

unique = {
    item["reviewId"]: item
    for item in all_reviews
    if item.get("reviewId")
}

records = []

for item in unique.values():
    records.append({
        "review_id": item.get("reviewId"),
        "source": "Google Play",
        "country": "US",
        "language": "en",
        "date": item.get("at").isoformat() if item.get("at") else None,
        "rating": item.get("score"),
        "text": item.get("content"),
        "helpful_votes": item.get("thumbsUpCount"),
        "app_version": item.get("reviewCreatedVersion"),
        "source_url": "https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile",
        "collection_method": "google-play-scraper",
        "collected_at": datetime.now(timezone.utc).isoformat()
    })

output = Path("data/raw/google_play_reviews.json")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(
    json.dumps(records, indent=2, ensure_ascii=False),
    encoding="utf-8"
)

print("\n========== FINAL SUMMARY ==========")
print("Reviews collected:", len(records))
print("Output:", output)

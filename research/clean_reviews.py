import hashlib
import json
from pathlib import Path

RAW = Path("data/raw")
CLEAN = Path("data/cleaned")
CLEAN.mkdir(parents=True, exist_ok=True)


def load_json(filename):
    with (RAW / filename).open("r", encoding="utf-8-sig") as file:
        return json.load(file)


def save_json(filename, records):
    path = CLEAN / filename
    with path.open("w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=2)
    print(f"Saved {len(records)} records -> {path}")


# 1. Clean Google Play and Apple App Store reviews.
app_reviews = []
seen = set()
duplicates = 0
empty = 0

for filename in ("google_play_reviews.json", "apple_app_store_reviews.json"):
    records = load_json(filename)

    for record in records:
        source = str(record.get("source") or filename.split("_")[0]).strip()
        review_id = str(record.get("review_id") or "").strip()
        title = str(record.get("title") or "").strip()
        text = str(record.get("text") or "").strip()
        full_text = f"{title}. {text}".strip(". ") if title else text

        if not full_text:
            empty += 1
            continue

        if review_id:
            fingerprint = f"{source}:{review_id}"
        else:
            fallback = (
                f"{source}:{record.get('country')}:{title}:{text}"
            )
            fingerprint = hashlib.sha256(
                fallback.encode("utf-8")
            ).hexdigest()

        if fingerprint in seen:
            duplicates += 1
            continue
        seen.add(fingerprint)

        app_reviews.append({
            "record_id": fingerprint,
            "review_id": review_id,
            "source": source,
            "country": record.get("country"),
            "date": record.get("date"),
            "rating": record.get("rating"),
            "title": title,
            "text": text,
            "full_text": full_text,
            "app_version": record.get("app_version"),
            "helpful_votes": record.get("helpful_votes", 0),
            "source_url": record.get("source_url"),
            "collection_method": record.get("collection_method"),
            "collected_at": record.get("collected_at"),
            "ai_status": "pending",
        })

app_reviews.sort(
    key=lambda item: item.get("date") or "",
    reverse=True,
)
save_json("splitwise_reviews.json", app_reviews)


# 2. Keep Reddit posts and comments separate from app-store reviews.
reddit_raw = load_json("reddit_discussions.json")
reddit_clean = []

for record in reddit_raw:
    record_type = str(record.get("type") or "unknown").lower()
    title = str(
        record.get("title") or record.get("postTitle") or ""
    ).strip()
    body = str(
        record.get("body")
        or record.get("selfText")
        or record.get("text")
        or ""
    ).strip()

    if not title and not body:
        continue

    reddit_clean.append({
        "record_id": str(
            record.get("id") or record.get("postId") or ""
        ),
        "record_type": record_type,
        "title": title,
        "text": body,
        "author": record.get("author"),
        "subreddit": record.get("subreddit"),
        "date": record.get("createdAt"),
        "score": record.get("score"),
        "url": record.get("url") or record.get("permalink"),
        "post_id": record.get("postId"),
        "post_title": record.get("postTitle"),
        "parent_id": record.get("parentId"),
        "ai_status": "pending",
    })

save_json("reddit_discussions_cleaned.json", reddit_clean)


# 3. Keep Stack Exchange as supplementary research.
stack_raw = load_json("stackexchange_splitwise.json")
stack_clean = []

for record in stack_raw:
    title = str(record.get("title") or "").strip()
    body = str(record.get("text") or "").strip()

    if not title and not body:
        continue

    stack_clean.append({
        "record_id": str(record.get("source_id") or ""),
        "source": record.get("source"),
        "site": record.get("site"),
        "title": title,
        "text": body,
        "url": record.get("url"),
        "created_at": record.get("created_at"),
        "score": record.get("score"),
        "tags": record.get("tags"),
        "query": record.get("query"),
    })

save_json("stackexchange_research.json", stack_clean)


print("\n========== CLEANING SUMMARY ==========")
print("App store reviews:", len(app_reviews))
print(
    "  Google Play:",
    sum(1 for item in app_reviews if "google" in item["source"].lower()),
)
print(
    "  Apple:",
    sum(1 for item in app_reviews if "apple" in item["source"].lower()),
)
print("Duplicates removed:", duplicates)
print("Empty reviews removed:", empty)
print("Reddit records:", len(reddit_clean))
print("Stack Exchange records:", len(stack_clean))
print("======================================")

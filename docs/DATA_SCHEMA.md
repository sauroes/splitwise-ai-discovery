# Research Data Schema

Use a common schema across collectors so records can be compared without losing provenance.

## Feedback record

| Field | Meaning |
|---|---|
| record_id | Stable internal ID |
| source | Platform or website name |
| source_type | review, forum_post, video_comment, article, interview |
| source_url | Original public URL, where available |
| source_record_id | Platform's record identifier, where available |
| published_at | Original publication timestamp, if available |
| collected_at | Timestamp when this project collected the item |
| text | Original text, preserved without rewriting |
| language | Detected or supplied language |
| product_context | Splitwise feature or workflow, if clear |
| settlement_relevance | direct, indirect, unrelated, uncertain |
| collection_method | API, export, permitted page fetch, interview |
| consent_status | Applicable only to primary research |
| notes | Short collector/reviewer notes |

## Analysis fields

Keep AI-generated fields separate from source fields:
- theme
- sentiment (optional; do not use as a proxy for severity)
- behaviour_stage
- stated_reason
- confidence
- model_name
- prompt_version
- reviewed_by_human
- reviewer_notes

## Data rules

- Never overwrite original text with a summary.
- Keep source URLs and dates wherever available.
- Do not store names, phone numbers, email addresses, payment handles, or other unnecessary identifiers.
- For interviews, store anonymized participant IDs and consent status.
- Treat missing values as unknown, not as evidence that an event did not happen.

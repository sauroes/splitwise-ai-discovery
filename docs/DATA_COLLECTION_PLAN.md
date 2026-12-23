# Data Collection Plan

## Objective

Build a reproducible, source-aware dataset to investigate:

> Why do some groups fail to settle shared expenses within seven days, and what intervention could help a clearly defined user segment settle on time?

The collection stage gathers evidence. It does not decide the product solution or assume that every complaint is about delayed settlement.

## Source plan and access status

| Source | Intended material | Planned access method | Status / constraint |
|---|---|---|---|
| Google Play Store – Splitwise listing | Public app reviews, ratings, review dates, app-version context where available | First verify the public listing and review retrieval method. Use a permitted review export/API/library only after checking its terms and reliability. Scrapling may be used for a permitted public-page fetch, not to bypass access controls. | First source to validate. The listing page itself may not contain all review records in static HTML. |
| Reddit | Public discussions about Splitwise, bill splitting, owing friends money, repayment delays and reminders | Use Reddit's approved API/access route if project access is authorised. Until then, use only research methods explicitly permitted by Reddit; do not automate scraping or evade 403/rate limits. | BLOCKED / approval required before automated collection. Earlier attempts returned 403 and rate-limit errors. |
| Hacker News | Public discussions mentioning Splitwise, expense sharing, paying friends and group expenses | Official Hacker News Firebase API; collect only relevant public items and linked discussion text within API limits. | Candidate source; validate relevance before building the collector. |
| Stack Exchange | Relevant public questions and answers, especially personal finance / money-management discussions | Official Stack Exchange API; respect API quotas and attribution requirements. | Candidate source; likely indirect evidence, so label relevance carefully. |
| Other public forums | Public discussions from forums that are relevant to shared expenses and repayment behaviour | Evaluate each forum individually. Prefer official APIs, RSS feeds, downloadable exports or documented public access. Use Scrapling only where site terms and robots/access rules permit it. | Discovery first; no generic crawler across arbitrary websites. |
| Public product reviews / discussion pages | Reviews or public discussions of competing expense-sharing tools, where useful for context | Use each platform's documented or permitted access route. | Optional comparison set; keep separate from Splitwise-specific feedback. |

### Source-selection rules

1. Prefer first-party APIs, public exports, RSS feeds and documented access methods.
2. Before collecting from a website, check its terms, robots guidance, rate limits, attribution rules and whether automated access is permitted.
3. Do not bypass login walls, CAPTCHAs, 403 responses, rate limits or other access controls.
4. Do not collect private groups, private messages or content requiring a user's account/session.
5. Do not collect unnecessary personal identifiers. Store only the minimum information needed for research.
6. Record failed or unavailable sources in the source log. A failed source is not evidence that the topic has no discussion.
7. Keep platform-specific records identifiable by source; do not merge counts across sources without explaining differences in coverage.

## Search topics and query seeds

Use these as discovery queries, not as predefined problem categories.

### Splitwise and product experience
- Splitwise review
- Splitwise payment reminder
- Splitwise settle up
- Splitwise balances not updating
- Splitwise payment tracking
- Splitwise group expenses

### Delayed repayment behaviour
- friend owes me money
- how to ask friend to pay me back
- awkward asking friends for money
- people not paying back shared expenses
- late repayment after group trip
- splitting bills with friends
- chasing someone for money after dinner

### Workarounds and alternatives
- spreadsheet to split expenses
- payment reminder group trip
- settle expenses after vacation
- alternatives to Splitwise
- how groups track who paid

Include positive, neutral and negative experiences. Do not collect only complaints.

## Inclusion and exclusion criteria

### Include
- First-person accounts of splitting a real expense.
- Descriptions of repayment delays, reminders, social friction, disputes or settlement workflows.
- Splitwise product feedback that clearly relates to balances, payments, reminders or settlement.
- Public questions and answers that describe a relevant behaviour or workaround.
- Contradictory evidence, including cases where settlement is easy or happens promptly.

### Exclude or label as unrelated
- Generic app complaints with no connection to shared expenses or settlement.
- Promotional posts, spam and duplicate content.
- Unsupported claims about another person's motives.
- Posts that only mention Splitwise without relevant context.
- Content whose access conditions do not permit collection.

A review saying that an app crashes does not establish why a person delays repayment. Preserve that review if useful for product-quality context, but do not label it as evidence of delayed-settlement behaviour.

## Collection workflow

1. **Source validation:** manually inspect the source, confirm access permission and test a small sample.
2. **Small pilot:** collect approximately 20–50 records from one validated source.
3. **Quality check:** inspect extracted text, dates, URLs, duplicates and relevance labels manually.
4. **Collector implementation:** build a separate collector for each validated source.
5. **Normalisation:** map source-specific fields to the common schema in `docs/DATA_SCHEMA.md`.
6. **Deduplication:** use source record IDs where available; otherwise use canonical URL and a normalised-text fingerprint. Preserve cross-posts as linked records rather than silently deleting meaningful context.
7. **Storage:** save raw source responses separately from cleaned records; store structured records in SQLite/CSV as appropriate.
8. **Analysis handoff:** only after the dataset passes quality checks, send eligible records to the local Ollama classification pipeline.
9. **Human review:** manually verify AI themes, stated reasons and evidence quotes before using them in findings.

## Proposed code layout

Create these files incrementally, only after the corresponding source has passed access validation:

```text
collectors/
  google_play/
    reviews.py
  reddit/
    research_access.py
  hackernews/
    collector.py
  stackexchange/
    collector.py
  public_forums/
    source_registry.py
    scrapling_collector.py
  common/
    normalize.py
    deduplicate.py
    provenance.py

data/
  raw/          # Original permitted responses / exports; do not commit
  cleaned/      # Normalised records; do not commit
  processed/    # Analysis-ready records; do not commit
  source_logs/  # Source access and collection logs; sanitised only

scripts/
  validate_source.py
  run_collection.py
  inspect_sample.py
```

The actual repository may use a slightly different folder layout; update this plan to match the implemented structure rather than creating empty files just to match the diagram.

## Common record fields

Use the shared schema in `docs/DATA_SCHEMA.md`. At minimum preserve:
- record_id
- source and source_type
- source_url and source_record_id, where available
- published_at and collected_at
- original text
- collection_method
- settlement_relevance
- language and relevant product/workflow context, where available

Never replace original text with AI summaries. Keep AI labels in separate fields and record model/prompt versions.

## Pilot acceptance checklist

A source is ready for a full collector only when:
- [ ] Its access method is permitted and documented.
- [ ] A small sample can be retrieved consistently.
- [ ] Original text and source URL/ID are retained.
- [ ] Publication dates are retained where available.
- [ ] Duplicate handling is defined.
- [ ] The sample contains relevant material, not just keyword matches.
- [ ] The limitations and missing fields are documented.

## Reporting requirements

For every source, report:
- Number of records retrieved.
- Number retained after cleaning.
- Number directly relevant, indirectly relevant, unrelated and uncertain.
- Date range and missing-date rate.
- Collection date, method and access limitations.
- Any sampling bias or platform-specific limitation.

Do not describe the dataset as representative of all Splitwise users. Public posts and app reviews are self-selected feedback. Do not infer the reason for non-payment unless the person states it. Compare secondary research with 5–6 primary interviews before selecting the target segment and MVP problem.

## Immediate implementation order

1. Validate Google Play review access and inspect a 20–50 record pilot.
2. Build and test the Google Play collector if the access method is permitted.
3. Validate Hacker News and Stack Exchange APIs as additional public discussion sources.
4. Keep Reddit in the source registry as blocked/pending approval until a permitted access route is confirmed.
5. Identify other relevant forums manually and approve them one by one.
6. Clean, deduplicate and inspect the combined dataset before running AI classification.

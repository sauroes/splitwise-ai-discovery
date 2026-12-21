# Splitwise AI Discovery Engine

A local-first research workspace for investigating why shared expenses remain unsettled beyond seven days. The project supports the Splitwise product-management assignment: collect permitted public feedback, organize evidence, identify behavioural patterns, conduct primary research, and evaluate an AI-native MVP.

## Project status

**Stage:** Initial repository scaffold  
**Research findings:** Not yet collected  
**Important:** Do not present hypotheses as validated findings. Keep source evidence and interview evidence traceable.

## Planned workflow

1. Collect feedback from permitted sources and record source metadata.
2. Normalize and deduplicate records.
3. Classify feedback into a small set of themes using a local language model.
4. Inspect evidence and quantify recurring patterns.
5. Conduct user interviews and record consent-safe notes.
6. Identify a target segment and a specific settlement problem.
7. Prototype and test an AI-native intervention.
8. Define success metrics, guardrails, and limitations.
9. Prepare the final 10-slide presentation.

## Planned architecture

- **Collection:** Agent-Reach for supported discovery channels; Scrapling for permitted public websites.
- **Processing:** Python for cleaning, deduplication, and source tracking.
- **Storage:** SQLite for local research data.
- **AI:** Ollama for local classification and synthesis.
- **Dashboard:** Streamlit and Plotly.

The architecture is a plan, not a claim that every connector or source is already configured. Respect each platform's terms, access controls, and rate limits. Do not bypass logins, CAPTCHAs, paywalls, or technical restrictions.

## Repository structure

```
data/
  raw/          # Original permitted exports; keep private and out of Git
  cleaned/      # Normalized local data; keep private and out of Git
  processed/    # Derived local data; keep private and out of Git
collectors/
  agent_reach/
  scrapling/
ai_engine/
  classification/
  clustering/
  prompts/
research/
  competitor_analysis/
  user_interviews/
  evidence_log/
dashboard/
mvp/
presentation/
docs/
```

## Local setup (Windows PowerShell)

Create and activate a virtual environment:

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Install Ollama separately from its official website, then download a model suitable for your machine. Confirm the model name with:

```powershell
ollama list
```

Do not assume a model is installed until it appears in that list. Model choice and prompts will be documented as the AI pipeline is implemented.

## Data handling

- Preserve the original text and source URL in local research records.
- Store collection date, publication date (when available), source type, and collection method.
- Separate public feedback from primary interview notes.
- Do not commit raw exports, personal information, login cookies, API keys, or private interview transcripts.
- Use anonymized summaries or consented quotations in reports.
- Label AI-generated classifications as machine-assisted and review them before treating them as findings.

## Current next steps

1. Confirm local Python and Ollama setup.
2. Choose the first permitted source and build one collector.
3. Define a common record schema before collecting at scale.
4. Add tests for cleaning and deduplication.
5. Build the analysis dashboard after data is available.

See [docs/RESEARCH_PLAN.md](docs/RESEARCH_PLAN.md) for the research plan and [docs/DATA_SCHEMA.md](docs/DATA_SCHEMA.md) for the proposed record format.

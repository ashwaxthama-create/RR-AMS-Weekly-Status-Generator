# RR AMS Weekly Status Generator

**Tagline:** From Configuration to Clarity.

A local Streamlit application that validates the RR AMS Excel source workbook, calculates core ticket KPIs and adds an editable analytics snapshot to an uploaded PowerPoint template.

## Current MVP scope

- Upload the structured Excel source workbook.
- Validate required worksheets and columns.
- Detect duplicate/missing ticket IDs and unfamiliar ticket statuses.
- Calculate total, closed, open, overdue, resolved percentage and median turnaround.
- Produce a PowerPoint based on the uploaded template, preserving its existing slides and appending an editable analytics summary slide.

## Important limitations

This is the initial repository scaffold, not the complete automated reproduction of every slide in the 23-slide Binyah deck. Module narrative cards, four-week trend charts, system health, customer actions, achievements and Star of the Month need additional mapping and validation before being populated automatically. Historical trend calculations require a complete Ticket History log; current status alone cannot reconstruct prior weeks.

## Requirements

- Python 3.10+
- Windows, macOS or Linux

## Run locally

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown by Streamlit, then upload:
1. `RR_AMS_Weekly_Status_Source_Template.xlsx`
2. Your editable `.pptx` status review template

## Data rules

- One row per ticket in `Ticket Register`.
- Stable unique Ticket ID is mandatory.
- Keep Original ETA unchanged; log ETA revisions in `Ticket History`.
- Use actual closure dates for turnaround.
- Keep a single reporting cut-off date across the deck.
- Do not estimate system availability from ticket data.

## Repository structure

```text
RR-AMS-Weekly-Status-Generator/
├── app.py
├── rr_ams/
│   ├── analytics.py
│   ├── ppt_generator.py
│   └── validation.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Roadmap

1. Complete slide-by-slide population of the existing 23-slide deck.
2. Add raised-vs-closed weekly trends using status history.
3. Add module highlights, lowlights, ETA exceptions and next-week plan.
4. Add system health and customer dependency reporting.
5. Add achievements, initiatives and evidence-based team recognition.
6. Add automated data-quality checks and reconciliation before export.

## Privacy

The application runs locally. Do not commit customer workbooks, customer presentations, credentials, or production data to a public repository. The `.gitignore` excludes common workbook and presentation formats by default.

# IT Operations KPI Reporting — Power BI Data Model & Validation

**Learning links:** Microsoft Power BI Data Analyst, ITIL 4 service management, business analytics and IT leadership.

## Management question
How would an IT manager demonstrate service performance and budget stewardship in one monthly review?

## What is provided
- [`sample_monthly_kpis.csv`](sample_monthly_kpis.csv): **synthetic** monthly service data in AUD.
- [`measures.dax`](measures.dax): example DAX measures to paste into Power BI Desktop after importing the dataset and naming the table `ServiceKpis`.
- [`kpis.py`](kpis.py): independently calculates reference results and validates data to cross-check dashboard measures.
- Unit tests for data quality, weighted aggregate calculations, zero denominators and cost variance.

## Run offline
```bash
python powerbi-it-operations-kpis/kpis.py powerbi-it-operations-kpis/sample_monthly_kpis.csv
python -m unittest discover -s powerbi-it-operations-kpis/tests -v
```

## Build the report in Power BI Desktop
1. Get data → Text/CSV → import `sample_monthly_kpis.csv` and rename the table `ServiceKpis`.
2. Set `month` and `service` as text, remaining columns as whole numbers; replace month with a proper date dimension for an enterprise report.
3. Create measures from `measures.dax`, formatting percentage measures as percentage.
4. Build KPI cards (SLA compliance, availability, actual cost), month trend chart, service comparison chart and an exception table.
5. Validate totals against `kpis.py` before publishing any dashboard. Do not share real confidential incidents.

**Scope clarification:** `.pbix` is not included because a Power BI Desktop model has not yet been built and validated. Measures are reference formulas, not claims of a deployed executive dashboard.

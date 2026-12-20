# Operations, AI & Analytics Portfolio

A professional portfolio demonstrating operations decision-making, continuous improvement, human-data workflows and reproducible analytics.

## Reproducible analytics demonstrations

- [Customer service demand dashboard](analytics/outputs/customer-service.md) — six weeks of synthetic contacts, forecast accuracy, queue variance, and staffing scenarios.
- [Travel booking-intent dashboard](analytics/outputs/booking-intent.md) — a fictional travel concierge dataset monitoring clicks, saved trips, planned budgets, and destination activity.
- [SQL examples](analytics/queries.sql) — aggregates and variance calculations.
- [Python analysis](analytics/analyze.py) — reproducible calculations with no credentials or external dependencies.
- [Data documentation](analytics/data/README.md) — definitions and assumptions.

## Related public technical project

[House Hunting Agent](https://github.com/camrynb100-rgb/House-hunting-agent) — a multi-agent decision-support prototype using rule-based scoring, API integration and data handling.

## Run locally

```bash
python analytics/analyze.py
python -m unittest discover -s analytics/tests -v
```

All data are fictional; no confidential employer records, private application code, or customer information are included. The forecasts and staffing assumptions are illustrative, not verified business results.

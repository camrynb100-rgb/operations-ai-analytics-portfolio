# Operations, AI & Analytics Portfolio

**Camryn A. Battle | Industrial & Systems Engineering · Operations Leadership · Analytics**

I approach operations by connecting people, processes, data and measurable outcomes. My professional background includes deployment readiness, budget and vendor coordination, capacity analysis, continuous improvement and workforce training. I hold a master's degree in Industrial & Systems Engineering and bring experience in both industrial and military operations.

## Selected work samples

| Project | Focus | Work sample |
| --- | --- | --- |
| Human data operations | Program delivery, cost forecasting, vendor performance, quality gates, capacity recovery | [Case study (PDF)](case-studies/human-data-operations.pdf) |
| Inclusive operations | Access barriers, training design, community partnerships, operational metrics, pilot governance | [Case study (PDF)](case-studies/inclusive-operations.pdf) |
| Customer service analytics | Demand forecasting, volume variance, staffing scenarios and SQL aggregation | [Portfolio (PDF)](case-studies/customer-service-analytics.pdf) |

The case studies use hypothetical scenarios and fully synthetic data to illustrate transferable approaches. They are not representations of actual employer or client projects, actual Netflix operations, or outcomes already achieved.

## Analytics demonstrations

- **[Customer service demand dashboard](analytics/outputs/customer-service.md)** — six weeks of synthetic contacts, weighted absolute percentage error (WAPE), a small rolling backtest, queue variance, and staffing scenarios.
- **[Travel booking-intent dashboard](analytics/outputs/booking-intent.md)** — a standalone, fictional travel concierge dataset demonstrating how an operational team could monitor clicks, saved trips, planned budget and top destinations. Clicks are intent signals, not completed sales.
- **[SQL examples](analytics/queries.sql)** — basic aggregate and variance queries using the included data.
- **[Analysis script](analytics/analyze.py)** — inspect the calculations and regenerate the reports without credentials or external dependencies.

## Related public technical project

[House Hunting Agent](https://github.com/camrynb100-rgb/House-hunting-agent) — a multi-agent property decision-support prototype using Python, LangGraph, rule-based scoring, API integration, missing-value handling and natural-language synthesis.

## Reproduce the analysis

Requires Python 3.10+; no API keys, packages or network requests required.

```bash
python analytics/analyze.py
python -m unittest discover -s analytics/tests -v
```

The script validates unique records, nonnegative values, queue-to-week reconciliation and metric calculations. Output reports are written to `analytics/outputs/`. See [data documentation](analytics/data/README.md) for assumptions and limitations.

## Responsible use

All data in this repository are fictional. No private repositories, proprietary employer information, customer information, personal contact details, API credentials or production integrations are included. Forecasts and intervention targets are illustrative, not validated business results. Review methodology and limitations in the individual samples.

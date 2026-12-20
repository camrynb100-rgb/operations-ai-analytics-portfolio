# Synthetic dataset documentation

All records are invented for local demonstration; they contain no customer identities, credentials, confidential data or employer records.

| File | Grain | Fields |
| --- | --- | --- |
| weekly_contacts.csv | One row per week, Weeks 1–6 | week_no; forecast_contacts; actual_contacts |
| queue_contacts_week6.csv | One row per queue for Week 6 | week_no; queue; forecast_contacts; actual_contacts |
| trip_plans.csv | One row per fictional saved trip | trip_id; destination; planned_budget_usd |
| booking_events.csv | One row per outbound-provider click | event_id; trip_id; provider_category |

Weekly service values match the illustrative PDF. WAPE = sum of absolute forecast errors / sum of actual contacts. Staffing assumes 8 minutes average handling time, 40 paid hours per FTE, 25% shrinkage and 80% occupancy. The Week 7 scenarios are workload-based, not interval-level service targets.

The travel data are independently created synthetic records. A saved trip's budget is a planned amount, not revenue. A click is an event, not a unique customer, transaction or completed booking. Destination rankings are by number of recorded clicks joined to the fictional trip plans. No private application code is reproduced.

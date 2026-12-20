# Customer service demand dashboard

*Illustrative, synthetic data only. No employer or customer information.*

| Week 6 contacts | Six-week WAPE | Week 7 forecast | Base FTE |
| --- | --- | --- | --- |
| 12,000 | 4.94% | 12,500 | 70 |

## Demand vs plan

| Week | Plan | Actual | Variance |
| --- | --- | --- | --- |
| W1 | 10,000 | 9,800 | -200 |
| W2 | 10,000 | 10,200 | +200 |
| W3 | 10,200 | 10,400 | +200 |
| W4 | 10,400 | 11,000 | +600 |
| W5 | 10,600 | 11,400 | +800 |
| W6 | 10,800 | 12,000 | +1,200 |

Total planned contacts: 62,000; total actual contacts: 64,800; net variance: +2,800. WAPE is total absolute error divided by total actual contacts.

## Week 6 queue drivers

| Contact reason | Plan | Actual | Variance |
| --- | --- | --- | --- |
| Billing | 3,000 | 3,550 | +550 |
| Account access | 3,200 | 3,550 | +350 |
| Streaming issues | 2,500 | 2,700 | +200 |
| Other | 2,100 | 2,200 | +100 |

Billing and account access account for 900 of the 1,200 excess contacts (75%). Investigate contact drivers before inferring causes.

## Forecast comparison

Over W4–W6, the previous-week baseline WAPE is 4.65%, compared with 1.16% for a simple trend extrapolation. Each test week uses only earlier actuals. Three test weeks are insufficient to demonstrate robust accuracy.

## Workforce scenarios

| Scenario | Contacts | Handle hrs | FTE required | Gap vs 64 |
| --- | --- | --- | --- | --- |
| Low | 11,500 | 1,533.3 | 64 | +0 |
| Base | 12,500 | 1,666.7 | 70 | +6 |
| High | 13,500 | 1,800.0 | 75 | +11 |

8 minutes handling time, 40 paid hours, 25% shrinkage and 80% occupancy = 24 effective handling hours per FTE. This model recommends 70 FTE in the base scenario, six above the assumed schedule. Five more FTE-equivalents would cover the high scenario. Weekly workload coverage is not an intraday service-level model.

[Return to portfolio](../../README.md)

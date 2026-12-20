"""Reproduce fictional analytics portfolio reports with the Python standard library."""
from pathlib import Path
from collections import Counter
import csv
import math
import sqlite3

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
OUTPUT = ROOT / 'outputs'


def read_rows(filename):
    with (DATA / filename).open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def wape(actual, prediction):
    require(len(actual) == len(prediction) and sum(actual) > 0, 'WAPE inputs invalid')
    return sum(abs(a - p) for a, p in zip(actual, prediction)) / sum(actual)


def fte(contacts, handle_minutes=8, paid_hours=40, shrinkage=.25, occupancy=.8):
    require(contacts >= 0 and handle_minutes > 0 and paid_hours > 0
            and 0 <= shrinkage < 1 and 0 < occupancy <= 1, 'Invalid staffing assumptions')
    return math.ceil(contacts * handle_minutes / 60 / (paid_hours * (1-shrinkage) * occupancy))


def service_metrics():
    weeks = read_rows('weekly_contacts.csv')
    plan = [int(r['forecast_contacts']) for r in weeks]
    actual = [int(r['actual_contacts']) for r in weeks]
    require([int(r['week_no']) for r in weeks] == list(range(1, 7)), 'Weeks must be W1–W6 in order')
    require(all(v >= 0 for v in plan + actual), 'Negative contact count')
    queues = [(int(r['week_no']), r['queue'], int(r['forecast_contacts']), int(r['actual_contacts']))
              for r in read_rows('queue_contacts_week6.csv')]
    require(len({(r[0], r[1]) for r in queues}) == len(queues), 'Duplicate queue keys')
    require(all(r[0] == 6 and min(r[2:]) >= 0 for r in queues), 'Invalid W6 records')
    require(sum(r[2] for r in queues) == plan[-1] and sum(r[3] for r in queues) == actual[-1],
            'Queue totals do not reconcile')
    with sqlite3.connect(':memory:') as db:
        db.execute('CREATE TABLE contact_volumes(week_no INTEGER, queue TEXT, forecast_contacts INTEGER, actual_contacts INTEGER)')
        db.executemany('INSERT INTO contact_volumes VALUES (?,?,?,?)', queues)
        variance = db.execute('SELECT queue, SUM(forecast_contacts), SUM(actual_contacts), SUM(actual_contacts)-SUM(forecast_contacts) AS variance FROM contact_volumes WHERE week_no=6 GROUP BY queue ORDER BY variance DESC, queue').fetchall()
    naive = [actual[i-1] for i in range(3,6)]
    trend = [actual[i-1]+(actual[i-1]-actual[i-3])/2 for i in range(3,6)]
    next_week = int(actual[-1]+(actual[-1]-actual[-3])/2)
    return dict(plan=plan, actual=actual, queues=variance, wape=wape(actual, plan), naive=naive,
                trend=trend, naive_wape=wape(actual[3:],naive), trend_wape=wape(actual[3:],trend),
                next_week=next_week, staffing=[(v, fte(v)) for v in (11500,next_week,13500)])


def travel_metrics():
    trips = read_rows('trip_plans.csv')
    events = read_rows('booking_events.csv')
    require(len({r['trip_id'] for r in trips}) == len(trips), 'Duplicate trips')
    require(len({r['event_id'] for r in events}) == len(events), 'Duplicate events')
    trip_map = {r['trip_id']: r for r in trips}
    require(all(r['trip_id'] in trip_map for r in events), 'Orphan event')
    budgets = [int(r['planned_budget_usd']) for r in trips]
    require(all(b >= 0 for b in budgets), 'Negative budget')
    counts = Counter(trip_map[e['trip_id']]['destination'] for e in events)
    categories = Counter(e['provider_category'] for e in events)
    return dict(clicks=len(events), trips=len(trips), budget=sum(budgets),
                destinations=sorted(counts.items(),key=lambda kv:(-kv[1],kv[0])),
                categories=sorted(categories.items(),key=lambda kv:(-kv[1],kv[0])))


def table(headers,rows):
    return '\n'.join(['| '+' | '.join(headers)+' |',
                      '| '+' | '.join(['---']*len(headers))+' |']+
                     ['| '+' | '.join(str(c) for c in row)+' |' for row in rows])


def service_report(m):
    plan, actual=m['plan'],m['actual']
    rows=[(f'W{i}',f'{p:,}',f'{a:,}',f'{a-p:+,}') for i,(p,a) in enumerate(zip(plan,actual),1)]
    q=[(n,f'{p:,}',f'{a:,}',f'{d:+,}') for n,p,a,d in m['queues']]
    staf=[(name,f'{v:,}',f'{v*8/60:,.1f}',f,f'{f-64:+}') for name,(v,f) in zip(('Low','Base','High'),m['staffing'])]
    return f"""# Customer service demand dashboard

*Illustrative, synthetic data only. No employer or customer information.*

| Week 6 contacts | Six-week WAPE | Week 7 forecast | Base FTE |
| --- | --- | --- | --- |
| {actual[-1]:,} | {m['wape']:.2%} | {m['next_week']:,} | {fte(m['next_week'])} |

## Demand vs plan

{table(['Week','Plan','Actual','Variance'],rows)}

Total planned contacts: {sum(plan):,}; total actual contacts: {sum(actual):,}; net variance: {sum(actual)-sum(plan):+,}. WAPE is total absolute error divided by total actual contacts.

## Week 6 queue drivers

{table(['Contact reason','Plan','Actual','Variance'],q)}

Billing and account access account for 900 of the 1,200 excess contacts (75%). Investigate contact drivers before inferring causes.

## Forecast comparison

Over W4–W6, the previous-week baseline WAPE is {m['naive_wape']:.2%}, compared with {m['trend_wape']:.2%} for a simple trend extrapolation. Each test week uses only earlier actuals. Three test weeks are insufficient to demonstrate robust accuracy.

## Workforce scenarios

{table(['Scenario','Contacts','Handle hrs','FTE required','Gap vs 64'],staf)}

8 minutes handling time, 40 paid hours, 25% shrinkage and 80% occupancy = 24 effective handling hours per FTE. This model recommends 70 FTE in the base scenario, six above the assumed schedule. Five more FTE-equivalents would cover the high scenario. Weekly workload coverage is not an intraday service-level model.

[Return to portfolio](../../README.md)
"""


def travel_report(m):
    return f"""# Travel booking-intent dashboard

*Independent fictional travel concierge example. Not actual app activity or private source code.*

| Provider clicks | Saved trips | Planned trip budget | Top click destination |
| --- | --- | --- | --- |
| {m['clicks']} | {m['trips']} | ${m['budget']:,} | {m['destinations'][0][0]} |

## Destination activity

{table(['Destination','Provider clicks','Share of clicks'],[(n,v,f"{v/m['clicks']:.1%}") for n,v in m['destinations']])}

## Provider category

{table(['Provider type','Provider clicks'],m['categories'])}

## Operations interpretation

Use click activity to prioritize follow-up on high-interest destinations and identify which provider categories generate engagement. Track unique users, completion and cancellations separately before making conversion claims. Saved-trip budgets are planned spending, not sales or revenue.

[Return to portfolio](../../README.md)
"""


def main():
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT/'customer-service.md').write_text(service_report(service_metrics()),encoding='utf-8')
    (OUTPUT/'booking-intent.md').write_text(travel_report(travel_metrics()),encoding='utf-8')
    print('Validated inputs and generated both dashboards.')


if __name__=='__main__':
    main()

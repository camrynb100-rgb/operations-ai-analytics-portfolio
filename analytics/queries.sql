-- Customer service: variance by queue; CSV queue_contacts_week6.csv
SELECT queue,
       SUM(forecast_contacts) AS plan,
       SUM(actual_contacts) AS actual,
       SUM(actual_contacts) - SUM(forecast_contacts) AS variance
FROM contact_volumes
WHERE week_no = 6
GROUP BY queue
ORDER BY variance DESC, queue;

-- Travel dashboard: click intent by destination; join on synthetic trip ID.
SELECT t.destination, COUNT(e.event_id) AS clicks
FROM booking_events e
JOIN trip_plans t ON e.trip_id = t.trip_id
GROUP BY t.destination
ORDER BY clicks DESC, t.destination;

-- Travel dashboard: planned budget, not revenue (do not join to events
-- before summing, as multiple clicks would duplicate trip budgets).
SELECT COUNT(*) AS saved_trips,
       SUM(planned_budget_usd) AS planned_budget_usd
FROM trip_plans;


-- 1. Assign each user to their first observed activity month

SELECT
    visitorid,
    strftime('%Y-%m', MIN(timestamp) / 1000.0, 'unixepoch') AS cohort_month
FROM events
GROUP BY visitorid
ORDER BY visitorid;

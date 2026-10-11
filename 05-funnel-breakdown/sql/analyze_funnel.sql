-- query: viewed_users
SELECT
    COUNT(DISTINCT visitorid) AS viewed_users
FROM events
WHERE event = 'view';

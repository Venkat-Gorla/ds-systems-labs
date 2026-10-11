-- query: viewed_users
SELECT
    COUNT(DISTINCT visitorid) AS viewed_users
FROM events
WHERE event = 'view';


-- query: added_to_cart_users
WITH viewed_items AS (
    SELECT DISTINCT visitorid, itemid, timestamp
    FROM events
    WHERE event = 'view'
),
cart_events AS (
    SELECT DISTINCT visitorid, itemid, timestamp
    FROM events
    WHERE event = 'addtocart'
)
SELECT COUNT(DISTINCT cart.visitorid) AS added_to_cart_users
FROM cart_events AS cart
WHERE EXISTS (
    SELECT 1
    FROM viewed_items AS viewed
    WHERE viewed.visitorid = cart.visitorid
      AND viewed.itemid = cart.itemid
      AND viewed.timestamp <= cart.timestamp
);

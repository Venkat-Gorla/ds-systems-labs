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


-- query: purchased_users
WITH viewed_items AS (
    SELECT DISTINCT visitorid, itemid, timestamp
    FROM events
    WHERE event = 'view'
),
cart_events AS (
    SELECT DISTINCT visitorid, itemid, timestamp
    FROM events
    WHERE event = 'addtocart'
),
purchase_events AS (
    SELECT DISTINCT visitorid, itemid, timestamp
    FROM events
    WHERE event = 'transaction'
)
SELECT COUNT(DISTINCT purchase.visitorid) AS purchased_users
FROM purchase_events AS purchase
WHERE EXISTS (
    SELECT 1
    FROM cart_events AS cart
    JOIN viewed_items AS viewed
      ON viewed.visitorid = cart.visitorid
     AND viewed.itemid = cart.itemid
    WHERE cart.visitorid = purchase.visitorid
      AND cart.itemid = purchase.itemid
      AND viewed.timestamp <= cart.timestamp
      AND cart.timestamp <= purchase.timestamp
);

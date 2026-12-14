-- Rank all observed orders before filtering; "new" means first observed purchase, not known lifetime acquisition.
CREATE VIEW v_orders AS
SELECT o.*, gross_cents-discount_cents-refund_cents AS net_cents,
 ROW_NUMBER() OVER(PARTITION BY customer_id ORDER BY date_key,order_id) AS purchase_rank
FROM fact_orders o;
-- Aggregate each fact separately before joining. Spine includes days with zero orders.
CREATE VIEW v_campaign_daily AS
WITH s AS (
 SELECT date_key,campaign_id,COUNT(*) sessions,SUM(viewed) views,SUM(cart) carts,SUM(checkout) checkouts
 FROM fact_sessions GROUP BY date_key,campaign_id
), o AS (
 SELECT date_key,campaign_id,COUNT(*) orders,SUM(net_cents) net_cents,SUM(cogs_cents) cogs_cents,
 SUM(CASE WHEN purchase_rank=1 THEN 1 ELSE 0 END) new_customers,SUM(refund_cents) refund_cents
 FROM v_orders GROUP BY date_key,campaign_id
)
SELECT d.date_key,d.month,c.campaign_id,c.campaign_name,h.channel_name,h.is_paid,
 COALESCE(a.impressions,0) impressions,COALESCE(a.clicks,0) clicks,COALESCE(a.spend_cents,0) spend_cents,
 COALESCE(s.sessions,0) sessions,COALESCE(s.views,0) views,COALESCE(s.carts,0) carts,
 COALESCE(s.checkouts,0) checkouts,COALESCE(o.orders,0) orders,COALESCE(o.net_cents,0) net_cents,
 COALESCE(o.cogs_cents,0) cogs_cents,COALESCE(o.new_customers,0) new_customers,COALESCE(o.refund_cents,0) refund_cents
FROM dim_date d CROSS JOIN dim_campaign c JOIN dim_channel h ON h.channel_id=c.channel_id
LEFT JOIN fact_ads_daily a ON a.date_key=d.date_key AND a.campaign_id=c.campaign_id
LEFT JOIN s ON s.date_key=d.date_key AND s.campaign_id=c.campaign_id
LEFT JOIN o ON o.date_key=d.date_key AND o.campaign_id=c.campaign_id;

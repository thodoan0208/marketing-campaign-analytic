# Data dictionary and grain

| Table | Grain / primary key | Fields |
|---|---|---|
| dim_date | date_key | ISO date; month YYYY-MM |
| dim_channel | channel_id | channel_name; is_paid 1/0 |
| dim_campaign | campaign_id | channel_id FK; campaign_name; objective |
| dim_customer | customer_id | fictional region North/Central/South |
| fact_ads_daily | date_key + campaign_id | impressions, clicks, spend_cents; paid campaigns only |
| fact_sessions | session_id | date_key, campaign_id, customer_id FKs; viewed, cart, checkout nested 0/1 flags |
| fact_orders | order_id; unique session_id | session_id, date_key, campaign_id, customer_id; gross_cents, discount_cents, refund_cents, cogs_cents |
| v_orders | order_id | order fields plus net_cents = gross − discount − refund; purchase_rank per customer |
| v_campaign_daily / campaign_daily.csv | date_key + campaign_id | complete 91-day × 8-campaign spine; month, channel_name, campaign_name, is_paid; impressions, clicks, spend_cents, sessions, views, carts, checkouts, orders, net_cents, cogs_cents, new_customers, refund_cents |

Currency is integer USD cents until reporting. New customers are first observed purchasing customers, including orders later refunded. Session conversions count placed orders, including subsequently refunded orders. Customer IDs are fictional; no PII.

Fact tables have different grains: DO NOT join daily ads directly to session/order records. Aggregate each separately by date/campaign, join the aggregates and reconcile totals. Customer-level cohort outputs remain separate.

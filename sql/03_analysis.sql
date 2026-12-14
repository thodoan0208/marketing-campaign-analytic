-- Q1 campaign scorecard, ratios of sums, not averages of daily ratios.
SELECT channel_name,campaign_name,SUM(spend_cents)/100.0 spend_usd,
 SUM(net_cents)/100.0 net_revenue_usd,SUM(orders) orders,SUM(new_customers) new_customers,
 ROUND(100.0*SUM(clicks)/NULLIF(SUM(impressions),0),2) ctr_pct,
 ROUND(1.0*SUM(spend_cents)/100/NULLIF(SUM(clicks),0),2) cpc_usd,
 ROUND(100.0*SUM(orders)/NULLIF(SUM(sessions),0),2) session_cvr_pct,
 CASE WHEN is_paid=1 THEN ROUND(1.0*SUM(net_cents)/NULLIF(SUM(spend_cents),0),2) END roas,
 CASE WHEN is_paid=1 THEN ROUND(SUM(spend_cents)/100.0/NULLIF(SUM(new_customers),0),2) END paid_cac_usd,
 SUM(net_cents-cogs_cents-spend_cents)/100.0 contribution_usd
FROM v_campaign_daily GROUP BY channel_name,campaign_name,is_paid ORDER BY contribution_usd DESC;
-- Q2 month and channel trend
SELECT month,channel_name,SUM(spend_cents)/100.0 spend_usd,SUM(net_cents)/100.0 revenue_usd,
 SUM(orders) orders,ROUND(1.0*SUM(net_cents)/NULLIF(SUM(spend_cents),0),2) roas
FROM v_campaign_daily GROUP BY month,channel_name ORDER BY month,channel_name;
-- Q3 session funnel by channel
SELECT channel_name,SUM(sessions) sessions,SUM(views) views,SUM(carts) carts,SUM(checkouts) checkouts,SUM(orders) orders,
 ROUND(100.0*SUM(carts)/NULLIF(SUM(views),0),2) view_to_cart_pct,
 ROUND(100.0*SUM(orders)/NULLIF(SUM(checkouts),0),2) checkout_to_order_pct
FROM v_campaign_daily GROUP BY channel_name;
-- Q4 observed customer purchase cohorts (calendar month, not user activity retention)
WITH first_purchase AS (SELECT customer_id,MIN(date_key) first_date FROM fact_orders GROUP BY customer_id),
 activity AS (
 SELECT DISTINCT o.customer_id,SUBSTR(f.first_date,1,7) cohort_month,SUBSTR(o.date_key,1,7) purchase_month
 FROM fact_orders o JOIN first_purchase f ON f.customer_id=o.customer_id
), sizes AS (SELECT cohort_month,COUNT(*) cohort_size FROM activity WHERE cohort_month=purchase_month GROUP BY cohort_month)
SELECT a.cohort_month,a.purchase_month,s.cohort_size,COUNT(*) active_buyers,
 ROUND(100.0*COUNT(*)/s.cohort_size,2) repeat_purchase_pct
FROM activity a JOIN sizes s ON s.cohort_month=a.cohort_month GROUP BY a.cohort_month,a.purchase_month,s.cohort_size;
-- Q5 ranking by week/day trailing seven calendar days (complete daily spine)
WITH channel_day AS (SELECT date_key,channel_name,SUM(net_cents) net_cents,SUM(spend_cents) spend_cents FROM v_campaign_daily GROUP BY date_key,channel_name)
SELECT date_key,channel_name,ROUND(1.0*SUM(net_cents) OVER w/NULLIF(SUM(spend_cents) OVER w,0),2) trailing_7d_roas
FROM channel_day WINDOW w AS(PARTITION BY channel_name ORDER BY date_key ROWS BETWEEN 6 PRECEDING AND CURRENT ROW);
-- Q6 reconciliation, differences must equal zero
SELECT (SELECT SUM(net_cents) FROM v_orders)-(SELECT SUM(net_cents) FROM v_campaign_daily) AS revenue_delta_cents,
 (SELECT SUM(spend_cents) FROM fact_ads_daily)-(SELECT SUM(spend_cents) FROM v_campaign_daily) AS spend_delta_cents,
 (SELECT COUNT(*) FROM fact_orders)-(SELECT SUM(orders) FROM v_campaign_daily) AS order_delta;

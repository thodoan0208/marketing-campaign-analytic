PRAGMA foreign_keys = ON;
CREATE TABLE dim_date(date_key TEXT PRIMARY KEY, month TEXT NOT NULL);
CREATE TABLE dim_channel(channel_id INTEGER PRIMARY KEY, channel_name TEXT NOT NULL UNIQUE, is_paid INTEGER NOT NULL CHECK(is_paid IN (0,1)));
CREATE TABLE dim_campaign(campaign_id INTEGER PRIMARY KEY, channel_id INTEGER NOT NULL REFERENCES dim_channel, campaign_name TEXT NOT NULL UNIQUE, objective TEXT NOT NULL);
CREATE TABLE dim_customer(customer_id INTEGER PRIMARY KEY, region TEXT NOT NULL);
CREATE TABLE fact_ads_daily(
 date_key TEXT NOT NULL REFERENCES dim_date, campaign_id INTEGER NOT NULL REFERENCES dim_campaign,
 impressions INTEGER NOT NULL CHECK(impressions>=0), clicks INTEGER NOT NULL CHECK(clicks BETWEEN 0 AND impressions),
 spend_cents INTEGER NOT NULL CHECK(spend_cents>=0),
 PRIMARY KEY(date_key,campaign_id));
CREATE TABLE fact_sessions(
 session_id INTEGER PRIMARY KEY, date_key TEXT NOT NULL REFERENCES dim_date,
 campaign_id INTEGER NOT NULL REFERENCES dim_campaign, customer_id INTEGER NOT NULL REFERENCES dim_customer,
 viewed INTEGER NOT NULL CHECK(viewed IN (0,1)), cart INTEGER NOT NULL CHECK(cart IN (0,1) AND cart<=viewed),
 checkout INTEGER NOT NULL CHECK(checkout IN (0,1) AND checkout<=cart));
CREATE TABLE fact_orders(
 order_id INTEGER PRIMARY KEY, session_id INTEGER NOT NULL UNIQUE REFERENCES fact_sessions,
 date_key TEXT NOT NULL REFERENCES dim_date, campaign_id INTEGER NOT NULL REFERENCES dim_campaign,
 customer_id INTEGER NOT NULL REFERENCES dim_customer, gross_cents INTEGER NOT NULL CHECK(gross_cents>0),
 discount_cents INTEGER NOT NULL CHECK(discount_cents BETWEEN 0 AND gross_cents),
 refund_cents INTEGER NOT NULL CHECK(refund_cents BETWEEN 0 AND gross_cents-discount_cents),
 cogs_cents INTEGER NOT NULL CHECK(cogs_cents>=0 AND cogs_cents<=gross_cents));
CREATE INDEX ix_sessions_date_campaign ON fact_sessions(date_key,campaign_id);
CREATE INDEX ix_orders_customer_date ON fact_orders(customer_id,date_key,order_id);
CREATE INDEX ix_orders_date_campaign ON fact_orders(date_key,campaign_id);

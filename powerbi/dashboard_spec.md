# Power BI build specification (not a PBIX file)
Import campaign_daily.csv as MarketingDaily. Set date_key type Date; cents/counts Whole Number; is_paid Whole Number. Build a date table with CALENDAR(MIN(MarketingDaily[date_key]), MAX(MarketingDaily[date_key])); mark it as a date table and connect Date[Date] 1:* MarketingDaily[date_key], single direction. Add Year-Month with FORMAT(Date[Date],"yyyy-MM"). Use campaign/channel columns from mart; do not additionally link raw facts. Paste each measure individually. Format ratios as %, ROAS/MER as 0.00x, USD as currency.

## Page 1 — Executive performance (16:9)
- Top: title + date/channel slicers. Subtitle “Synthetic data · Sep–Nov 2026 · USD”.
- Cards: Net Revenue, Media Spend, Paid ROAS, Paid Media CAC, Contribution Proxy.
- Middle: separate net revenue and spend trend line charts; revenue by channel.
- Bottom: campaign table with spend, revenue, orders, new buyers, paid ROAS, paid CAC, contribution. Highlight negative contribution.

## Page 2 — Acquisition & funnel
- Same filters; campaign drill-through.
- Cards CTR, CPC, CPM, Session CVR, Paid CPA.
- Bar chart stages Sessions → Views → Carts → Checkouts → Orders (measures or disconnected stage table + SWITCH).
- Matrix channel by funnel measures; chart daily session CVR.
- Do not treat ad impressions to orders as an identity-linked funnel.

## Page 3 — Customer & profitability
- Cards New Buyers, AOV, Gross Margin %, Refund Value %, Contribution Proxy.
- Column chart revenue vs COGS vs spend by campaign; matrix month × channel with contribution.
- Import reports/purchase_cohort.csv as independent table; matrix cohort_month × purchase_month, repeat_purchase_pct (percent points; divide by 100 for percentage display). Disable campaign/date slicer interactions for cohort (all-channel preaggregation).
- Footer: first-observed buyers; same-session attribution; media-only CAC; contribution excludes overhead.

## Acceptance checks
Compare all-period values and campaign rows with reports/campaign_scorecard.csv; Email/Organic ROAS/CAC blank; date filters alter totals without duplication. Export screenshots after building. Power BI Desktop unavailable; DAX and layout are specifications, not runtime tested.

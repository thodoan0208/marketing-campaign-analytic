# Business case — fictional fashion e-commerce brand
All data are synthetic, generated with seed 42, covering 1 September–30 November 2026 in USD. No real employer, platform or customer data are used.

The Growth Director needs to decide which campaigns require investigation and where to prioritize conversion experiments. Finance wants orders and spend reconciled; Marketing wants a daily campaign scorecard; Product wants a session funnel.

## Success criteria
- Reconcile net revenue, orders, paid spend and first-observed customers with raw facts (zero difference).
- Report paid ROAS and media CAC by campaign/date; undefined ratios remain blank.
- Identify high-volume funnel losses; propose testable interventions.
- Do not interpret attributed revenue as incremental lift.

## Analytical contract
One campaign per session (synthetic same-session attribution); at most one order per session. Paid impressions/clicks are aggregated inputs, not impression-level logs. Email and organic costs are not simulated. Repeated buyers appear across channels; acquisition credit goes to first observed order only, using date and order ID as deterministic tie-breaker. No pre-period records: acquisition counts are left-censored. Refunds are attributed back to purchase date. COGS assumes proportional restocking and excludes fulfillment and overhead. All dates are calendar days.

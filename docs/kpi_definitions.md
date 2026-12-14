# Metric contract
Compute ratios from aggregated numerators and denominators within the filter context. Return NULL/blank when denominator is zero.

| Metric | Formula | Scope / caveat |
|---|---|---|
| Net revenue | (gross − discount − refund)/100 | order-date USD |
| Paid spend | sum(spend_cents)/100 | ad media only |
| CTR | clicks/impressions | paid |
| CPC | paid spend/clicks | paid |
| CPM | paid spend/impressions × 1000 | paid |
| Session CVR | orders/sessions | all channels, placed orders |
| Paid CPA | paid spend/paid attributed orders | paid only |
| Paid media CAC | paid spend/first observed buyers on paid campaigns | not fully loaded CAC; left-censored |
| Paid ROAS | paid-attributed net revenue/paid spend | paid only, non-causal |
| MER | total net revenue/paid spend | all channels, not ROAS |
| AOV | net revenue/orders | net of refunds |
| Gross profit | net revenue − net COGS | USD |
| Contribution proxy | net revenue − net COGS − paid spend | excludes fulfillment, salaries, agency |
| Gross margin % | gross profit/net revenue | blank if zero |
| Funnel step rate | next stage/prior stage | nested session flags |
| Cohort repeat purchase % | buyers from first observed purchase month who purchase in activity month / cohort size | month 0 = 100%; not user activity retention |
| Refund rate (value) | refund/(net revenue + refund) | post-discount original order value |

Do not sum ratios, combine platform attribution as truth, or use email/organic revenue as a paid ROAS numerator. No causal estimate, LTV prediction or budget optimization model is claimed.

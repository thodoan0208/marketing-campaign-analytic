# Executive brief — synthetic findings and next decisions
Period: Sep–Nov 2026 | USD | generated dataset; not actual company performance.

## Observations
- Net revenue $1,963,419.86; media spend $242,647.67; paid-attributed ROAS 6.13x; paid media CAC $30.70. Overall contribution proxy $785,479.61, excluding other variable and fixed costs.
- Brand Search has 10.78x ROAS and $15.46 paid media CAC. Retargeting has 8.24x ROAS but $49.08 CAC: it often converts returning customers. Neither proves incremental demand.
- TikTok Creative B has the weakest paid ROAS (3.64x) and $45.67 CAC; contribution remains positive ($27,671.59). Its session CVR (3.68%) trails TikTok Prospecting (4.30%).
- TikTok's checkout-to-order conversion is 33.07% vs Google's 64.91%. Across all channels, views to carts lose 169,764 sessions, the largest absolute stage drop. These differences are deliberately encoded in synthetic generation; they are demonstrations, not discoveries about platforms.
- September first-observed buyers: 3,579; 45.77% purchase in October and 41.16% in November (not continuous survival).

## Recommended action plan
| Priority | Hypothesis / decision | Validation | Owner / window |
|---|---|---|---|
| 1 | TikTok checkout friction or audience mismatch; inspect device, landing page, payment errors and creatives (not available in this dataset). | User-level randomized checkout test; primary order/session conversion, guardrails net revenue/session, refunds; preregister sample size, duration and stopping rule. | Product + Growth, first 2 weeks |
| 2 | Creative B may be less efficient than prospecting. Do not cut automatically; verify audience mix and marginal returns. | Randomized creative experiment with equal eligibility, evaluate contribution per eligible user and CAC, monitor spend and audience overlap. | Paid media, 2–4 weeks |
| 3 | Brand and retargeting may steal organic demand. | Geo or audience holdout where feasible; estimate incremental net revenue and contribution with uncertainty. | Growth + analytics, 4–6 weeks |
| 4 | Reduce view-to-cart loss. | Inspect product availability, pricing, product page events; test simplified product detail page. | E-commerce, 2–4 weeks |
| 5 | Improve repeat purchase. | Compare acquisition cohorts using longer historical baseline; test lifecycle email with no-send control. | CRM, next month |

Do not extrapolate historical average ROAS to budget changes. An apparent $1 of spend with 6.13x attributed revenue is not evidence of $6.13 incremental revenue. No causal experiment or cost/response simulation was run. Actual margin thresholds, available inventory, total costs and decision constraints must be supplied by business.

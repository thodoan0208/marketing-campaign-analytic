# Marketing Campaign Performance Analytics
### End-to-end SQL, Python & BI case study | Middle–Senior Marketing Data Analyst

**Portfolio project by Doan Ngoc Anh Tho — synthetic data case study.** This project simulates a fashion e-commerce business acquiring customers through Google Ads, Meta Ads, TikTok Ads, Email and Organic. It translates marketing activity into an auditable analytical mart, campaign economics, conversion funnel and customer purchase cohorts. It is not an employer project or evidence of actual commercial impact.

![Executive dashboard preview generated from synthetic data](assets/dashboard_preview.png)

## Business outcome demonstrated
| KPI | Synthetic output (Sep–Nov 2026) |
|---|---:|
| Net revenue | $1,963,419.86 |
| Paid media spend | $242,647.67 |
| Paid ROAS | 6.13x |
| Paid media CAC | $30.70 |
| Orders / sessions | 20,157 / 285,704 |
| First-observed buyers | 9,984 |
| Contribution proxy | $785,479.61 |

The data are deliberately generated to exercise realistic analytical patterns. Brand Search leads attributed ROAS; TikTok Creative B is a candidate for diagnostic experimentation; TikTok's checkout-to-order rate is lower than other channels. None of these statements generalizes to real platforms. See [business recommendations](docs/business_recommendations.md) for specific tests, owners and caveats.

## Architecture
![Pipeline diagram](assets/architecture.png)

![Star schema](assets/star_schema.png)

The warehouse uses conformed date and campaign dimensions, customer dimensions, paid-ad daily facts, session facts and order facts. SQL aggregates each fact independently to a complete date × campaign spine before joining. The design prevents spend multiplication and supports ratio-of-sums KPI definitions. Integer cents preserve currency totals. Primary/foreign/unique keys, funnel tests and spend/revenue reconciliation validate the model.

## Reproduce locally
Requires Python 3.10+ and the packages in requirements.txt. SQLite is built into Python; no credentials or external services needed. Run commands in the repository root.

    python -m pip install -r requirements.txt
    python -m src.generate
    python -m src.pipeline
    python -m unittest discover -v
    python -m src.analyze

Raw synthetic CSV and processed results are included, so regeneration is optional. Seed 42 reproduces inputs under the tested dependency versions. Rebuild may take roughly a minute depending on hardware. Running the pipeline regenerates reports and the daily mart; analyze regenerates the static preview and executive_kpis.csv.

## Google Colab
1. Download/extract the portfolio ZIP locally.
2. Open notebooks/01_warehouse_and_quality.ipynb in Colab through Upload. Run all cells. Upload the original ZIP when the setup cell prompts; it extracts to /content/marketing-campaign-analytics. No GitHub repo or data download required.
3. Open notebooks/02_campaign_insights.ipynb; use the same runtime if possible or upload ZIP again. It independently compares pandas calculations with SQL scorecards and creates the executive preview.
4. Follow [Vietnamese learning guide](docs/learning_guide_vi.md) for interview preparation. Notebook code cells were executed as Python locally, not through a live Colab runtime.

## Project contents
| Path | Purpose |
|---|---|
| data/raw/ | Seven CSV tables, reproducible synthetic sources |
| data/processed/ | BI-ready daily campaign mart (728 rows) and dimensions |
| sql/ | DDL, transformation views and six analytical queries |
| src/ | Generation, database loading/export, analysis and visualizations |
| notebooks/ | Two Colab-ready notebooks with captured local execution outputs |
| tests/ | 12 automated data quality tests |
| reports/ | Query results, executive KPIs and test log |
| powerbi/ | DAX measures and three-page dashboard build specification |
| assets/ | Architecture, schema and actual static preview |
| docs/ | Business case, metric contract, data dictionary, recommendations and Vietnamese learning guide |

## Report questions
1. Which campaigns deliver the strongest attributed revenue efficiency and contribution?
2. How do paid channel costs and revenue change by month?
3. Where does session conversion fall off?
4. What fraction of first-observed customer cohorts purchase in subsequent calendar months?
5. What does trailing seven-calendar-day ROAS look like by paid channel?
6. Do modeled revenue, spend and orders reconcile exactly to source records?

## Power BI implementation
Import data/processed/campaign_daily.csv, name the table MarketingDaily, create a date table and copy measures from powerbi/measures.dax. Follow powerbi/dashboard_spec.md for three pages and acceptance tests. The image above is generated using Matplotlib from SQL results, not a Power BI screenshot. No PBIX or live BI deployment is provided.

## Testing and limitations
- Executed original data generation, SQLite schema/views and all six SQL queries, 12 unittest cases, pandas rollup cross-check and all notebook code cells locally. See reports/test_results.txt and reports/environment.txt.
- The PRAGMA command and storage types target SQLite, not PostgreSQL. Most query logic is portable; for PostgreSQL remove PRAGMA, explicitly define date types, ingest CSV using COPY, cast numeric ratios appropriately, and verify constraints and SQL syntax before deployment.
- Attribution is same-session single-touch, not incrementality or multi-touch. No ad-level identities, campaign API data, real tracking audit or causal A/B test.
- First-observed buyers are not confirmed lifetime-new customers. Returns are on purchase date; no real-time refund processing. Media CAC excludes non-media costs and contribution excludes overhead.
- Real deployments require consent/governance, data contracts, late-arriving events, incremental loads, orchestration, monitoring and currency normalization.
- Power BI DAX and Colab UI flows are documented but not tested in their native applications. The dashboard preview is static.

## Skills demonstrated
SQL CTEs and window functions • star-schema modeling • ETL and data quality • Python and pandas • marketing KPI design • funnel & cohort analysis • BI semantic modeling specification • business recommendations and experimental reasoning.

All data are fictional. Do not present simulated numbers as past employer achievements.

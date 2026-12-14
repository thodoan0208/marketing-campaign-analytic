from pathlib import Path
import sqlite3
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
TABLES=['dim_date','dim_channel','dim_campaign','dim_customer','fact_ads_daily','fact_sessions','fact_orders']
def build(db=':memory:'):
    con=sqlite3.connect(db)
    con.executescript((ROOT/'sql/01_schema.sql').read_text())
    for t in TABLES:
        frame=pd.read_csv(ROOT/f'data/raw/{t}.csv')
        con.executemany(f'INSERT INTO {t} VALUES ({",".join("?" for _ in frame.columns)})',frame.itertuples(index=False,name=None))
    con.executescript((ROOT/'sql/02_views.sql').read_text())
    con.commit()
    return con
def export(con):
    out=ROOT/'data/processed'; out.mkdir(exist_ok=True)
    pd.read_sql_query('SELECT * FROM v_campaign_daily ORDER BY date_key,campaign_id',con).to_csv(out/'campaign_daily.csv',index=False)
    for filename in ['dim_date','dim_channel','dim_campaign']:
        pd.read_sql_query(f'SELECT * FROM {filename}',con).to_csv(out/f'{filename}.csv',index=False)
    queries=(ROOT/'sql/03_analysis.sql').read_text().split(';')
    names=['campaign_scorecard','monthly_channel','funnel','purchase_cohort','rolling_roas','reconciliation']
    queries=[q.strip() for q in queries if q.strip()]
    # No semicolons in comments (SQL statement splitter is intentionally limited).
    assert len(queries)==len(names),(len(queries),len(names))
    for name,q in zip(names,queries):
        pd.read_sql_query(q,con).to_csv(ROOT/f'reports/{name}.csv',index=False)
if __name__=='__main__':
    with build() as con: export(con)

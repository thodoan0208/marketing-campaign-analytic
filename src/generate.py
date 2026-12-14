"""Deterministic fictional e-commerce data, USD integer cents. No personal data."""
from pathlib import Path
import numpy as np
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT/'data/raw'
def generate(seed=42):
    rng = np.random.default_rng(seed)
    dates = pd.date_range('2026-09-01','2026-11-30')
    channels = [(1,'Google Ads',1),(2,'Meta Ads',1),(3,'TikTok Ads',1),(4,'Email',0),(5,'Organic',0)]
    campaigns = [(101,1,'Search - Brand','conversion'),(102,1,'Search - Nonbrand','conversion'),
                 (201,2,'Meta - Prospecting','acquisition'),(202,2,'Meta - Retargeting','conversion'),
                 (301,3,'TikTok - Prospecting','acquisition'),(302,3,'TikTok - Creative B','acquisition'),
                 (401,4,'Email - Lifecycle','retention'),(501,5,'Organic - Direct','organic')]
    # impressions, click rate, CPC cents, session-to-order propensity via checkout factor
    params = [(9000,.065,72,.78),(14500,.036,120,.50),(21000,.022,85,.42),
              (8500,.047,90,.74),(27000,.020,66,.35),(22000,.017,82,.31),
              (0,0,0,.80),(0,0,0,.66)]
    customers = [(i,str(rng.choice(['North','Central','South'],p=[.3,.2,.5]))) for i in range(1,24001)]
    ads,sessions,orders=[],[],[]
    sid=oid=0
    buyers=[]
    buyer_set=set()
    for d in dates:
        day=d.strftime('%Y-%m-%d')
        season=1.28 if d.month==11 else 1.0
        for (cid,ch,_,_), (base,ctr,cpc,pbuy) in zip(campaigns,params):
            if ch<=3:
                imp=int(base*season*rng.uniform(.8,1.2))
                clicks=int(rng.binomial(imp,ctr))
                spend=int(round(clicks*cpc*rng.uniform(.92,1.08)))
                ads.append((day,cid,imp,clicks,spend))
                count=int(rng.binomial(clicks,.84))
            else:
                count=int(rng.poisson((190 if ch==4 else 270)*season))
            for _ in range(count):
                sid+=1
                repeat_probability=.70 if ch in (4,) or cid==202 else .25
                customer=int(rng.choice(buyers)) if buyers and rng.random()<repeat_probability else int(rng.integers(1,24001))
                viewed=int(rng.random()<.78)
                cart=int(viewed and rng.random()<(.23 if ch<=3 else .28))
                checkout=int(cart and rng.random()<.68)
                sessions.append((sid,day,cid,customer,viewed,cart,checkout))
                if checkout and rng.random()<pbuy:
                    oid+=1
                    gross=int(rng.integers(3500,18000))
                    discount=int(round(gross*rng.choice([0,.05,.1,.15],p=[.4,.2,.3,.1])))
                    refund=int(round((gross-discount)*rng.choice([0,.25,1],p=[.94,.025,.035])))
                    # Net COGS assumes refunded units are restocked proportionally.
                    cogs=int(round(gross*.45*(1-refund/(gross-discount))))
                    orders.append((oid,sid,day,cid,customer,gross,discount,refund,cogs))
                    if customer not in buyer_set:
                        buyers.append(customer); buyer_set.add(customer)
    tables={
      'dim_date':( [(d.strftime('%Y-%m-%d'), d.strftime('%Y-%m')) for d in dates], ['date_key','month']),
      'dim_channel':(channels,['channel_id','channel_name','is_paid']),
      'dim_campaign':(campaigns,['campaign_id','channel_id','campaign_name','objective']),
      'dim_customer':(customers,['customer_id','region']),
      'fact_ads_daily':(ads,['date_key','campaign_id','impressions','clicks','spend_cents']),
      'fact_sessions':(sessions,['session_id','date_key','campaign_id','customer_id','viewed','cart','checkout']),
      'fact_orders':(orders,['order_id','session_id','date_key','campaign_id','customer_id','gross_cents','discount_cents','refund_cents','cogs_cents'])}
    RAW.mkdir(parents=True,exist_ok=True)
    for table,(rows,cols) in tables.items():
        pd.DataFrame(rows,columns=cols).to_csv(RAW/f'{table}.csv',index=False)
    return {k:len(v[0]) for k,v in tables.items()}
if __name__=='__main__': print(generate())

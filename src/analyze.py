"""Build a static dashboard preview and KPI table from the verified SQL mart."""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
ROOT=Path(__file__).resolve().parents[1]
def ratio(a,b): return a/b if b else np.nan
def analyze():
    d=pd.read_csv(ROOT/'data/processed/campaign_daily.csv')
    paid=d[d.is_paid==1]
    total=d.sum(numeric_only=True); p=paid.sum(numeric_only=True)
    kpi={'net_revenue_usd':total.net_cents/100,'spend_usd':total.spend_cents/100,
         'paid_roas':ratio(p.net_cents,p.spend_cents),'paid_media_cac_usd':ratio(p.spend_cents/100,p.new_customers),
         'orders':int(total.orders),'new_buyers':int(total.new_customers),'sessions':int(total.sessions),
         'session_cvr_pct':100*ratio(total.orders,total.sessions),
         'contribution_proxy_usd':(total.net_cents-total.cogs_cents-total.spend_cents)/100,
         'mer':ratio(total.net_cents,total.spend_cents)}
    pd.DataFrame([kpi]).to_csv(ROOT/'reports/executive_kpis.csv',index=False)
    s=pd.read_csv(ROOT/'reports/campaign_scorecard.csv')
    paid_s=s[s.spend_usd>0].sort_values('roas')
    palette='#146C75'; amber='#C9853B'; navy='#152A3A'
    fig=plt.figure(figsize=(15,9),facecolor='#F4F7FA')
    fig.text(.05,.94,'Marketing performance | Executive overview',fontsize=23,weight='bold',color=navy)
    fig.text(.05,.905,'SYNTHETIC E-COMMERCE  •  SEP–NOV 2026  •  USD',fontsize=11,color='#586A77')
    metrics=[('NET REVENUE',f"${kpi['net_revenue_usd']/1000:,.0f}k"),('MEDIA SPEND',f"${kpi['spend_usd']/1000:,.0f}k"),
             ('PAID ROAS',f"{kpi['paid_roas']:.2f}x"),('PAID MEDIA CAC',f"${kpi['paid_media_cac_usd']:.2f}"),
             ('CONTRIBUTION*',f"${kpi['contribution_proxy_usd']/1000:,.0f}k")]
    for i,(label,val) in enumerate(metrics):
        x=.05+i*.185
        fig.text(x,.833,label,fontsize=10,color='#546574')
        fig.text(x,.784,val,fontsize=24,weight='bold',color=navy)
    gs=fig.add_gridspec(2,2,left=.07,right=.97,bottom=.105,top=.71,wspace=.35,hspace=.60)
    ax=fig.add_subplot(gs[0,0])
    ax.barh(paid_s.campaign_name,paid_s.roas,color=palette)
    for i,v in enumerate(paid_s.roas): ax.text(v+.12,i,f'{v:.2f}x',va='center',fontsize=9)
    ax.set_xlim(0,max(paid_s.roas)*1.22); ax.set_title('Paid ROAS by campaign',loc='left',weight='bold')
    ax2=fig.add_subplot(gs[0,1])
    monthly=d.groupby('month')[['net_cents','spend_cents']].sum()/100/1000
    x=np.arange(len(monthly)); ax2.bar(x-.18,monthly.net_cents,.36,label='Net revenue',color=palette); ax2.bar(x+.18,monthly.spend_cents,.36,label='Media spend',color=amber)
    ax2.set_xticks(x,monthly.index); ax2.set_ylabel('USD thousands'); ax2.legend(frameon=False,fontsize=9); ax2.set_title('Monthly revenue & spend',loc='left',weight='bold')
    ax3=fig.add_subplot(gs[1,0])
    labels=['Sessions','Views','Carts','Checkouts','Orders']; vals=[total.sessions,total.views,total.carts,total.checkouts,total.orders]
    ax3.barh(labels,vals,color=palette); ax3.invert_yaxis(); ax3.set_xlim(0,max(vals)*1.25)
    for i,v in enumerate(vals): ax3.text(v+max(vals)*.018,i,f'{int(v):,}',va='center',fontsize=9)
    ax3.set_title('Session funnel | counts',loc='left',weight='bold'); ax3.xaxis.set_major_formatter(FuncFormatter(lambda x,_:f'{x/1000:.0f}k'))
    ax4=fig.add_subplot(gs[1,1])
    c=s.sort_values('contribution_usd')
    ax4.barh(c.campaign_name,c.contribution_usd/1000,color=palette); ax4.set_xlabel('USD thousands'); ax4.set_title('Contribution proxy by campaign*',loc='left',weight='bold')
    for a in [ax,ax2,ax3,ax4]:
        a.set_facecolor('#F4F7FA'); a.spines[['top','right','left']].set_visible(False); a.spines['bottom'].set_color('#CED8E0'); a.tick_params(length=0,labelsize=9); a.set_axisbelow(True); a.grid(axis='x' if a!=ax2 else 'y',alpha=.15)
    fig.text(.05,.035,'* Net revenue − net COGS − paid media spend; excludes overhead. Attribution is non-causal. Preview, not Power BI output.',fontsize=10,color='#586A77')
    fig.savefig(ROOT/'assets/dashboard_preview.png',dpi=150,bbox_inches='tight'); plt.close(fig)
    return kpi
if __name__=='__main__': print(analyze())

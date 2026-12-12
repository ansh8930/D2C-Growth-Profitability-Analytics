import numpy as np
import pandas as pd
from pathlib import Path

def generate(n=5000):
    r=np.random.default_rng(42)
    d=pd.DataFrame({'date':pd.Timestamp('2025-01-01')+pd.to_timedelta(r.integers(0,365,n),unit='D'),'customer_id':r.integers(1,1800,n),'category':r.choice(['Skincare','Haircare','Bodycare'],n),'channel':r.choice(['D2C','Marketplace','Offline'],n),'variant':r.choice(['Control','Promotion'],n),'list_price':r.choice([399,599,799,999],n)})
    d['discount']=np.where(d.variant=='Promotion',.15,0)
    p=1/(1+np.exp(-(-.6+1.8*d.discount-.001*(d.list_price-599))))
    d['converted']=r.binomial(1,p)
    d['revenue']=d.converted*d.list_price*(1-d.discount)
    d['cogs']=d.converted*d.list_price*.35
    d['fulfillment']=d.converted*55
    d['marketing']=r.uniform(15,65,n).round(2)
    d['contribution']=d.revenue-d.cogs-d.fulfillment-d.marketing
    return d
if __name__=='__main__':
    Path('data').mkdir(exist_ok=True)
    generate().to_csv('data/sessions.csv',index=False)

import sqlite3
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep
from generate import generate

def analyze(d):
    with sqlite3.connect(':memory:') as db:
        d.to_sql('sessions',db,index=False)
        channels=pd.read_sql_query('SELECT channel, SUM(revenue) revenue, SUM(contribution) contribution, SUM(marketing) marketing, AVG(converted) conversion FROM sessions GROUP BY channel',db)
    g=d.groupby('variant').converted.agg(['sum','count','mean'])
    a,b=g.loc['Promotion'],g.loc['Control']
    z,p=proportions_ztest([a['sum'],b['sum']],[a['count'],b['count']])
    ci=confint_proportions_2indep(int(a['sum']),int(a['count']),int(b['sum']),int(b['count']),compare='diff')
    logit=smf.logit('converted ~ discount + list_price + C(channel) + C(category)',data=d).fit(disp=False)
    ols=smf.ols('contribution ~ discount + list_price + C(channel) + C(category)',data=d).fit(cov_type='HC3')
    return channels,g,p,ci,logit,ols
if __name__=='__main__':
    d=generate(); channels,g,p,ci,logit,ols=analyze(d)
    print(channels.to_string(index=False)); print(g); print('A/B p-value:',p,'95% CI:',ci); print(logit.summary()); print(ols.summary())

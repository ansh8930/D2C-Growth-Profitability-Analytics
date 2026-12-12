import streamlit as st
import pandas as pd
import plotly.express as px
from generate import generate
from analysis import analyze
st.set_page_config(page_title='D2C Growth Analytics',layout='wide')
st.title('D2C Growth & Profitability Analytics')
st.caption('Synthetic beauty-commerce data • illustrative analysis, not Honasa internal data')
d=generate(); channels,g,p,ci,logit,ols=analyze(d)
selected=st.sidebar.multiselect('Channel',sorted(d.channel.unique()),default=sorted(d.channel.unique()))
f=d[d.channel.isin(selected)]
if f.empty: st.stop()
rev=f.revenue.sum(); contribution=f.contribution.sum()
cols=st.columns(4)
for c,(name,value) in zip(cols,[('Revenue',f'₹{rev:,.0f}'),('Contribution',f'₹{contribution:,.0f}'),('Contribution margin',f'{contribution/rev:.1%}' if rev else 'N/A'),('Conversion',f'{f.converted.mean():.1%}')]): c.metric(name,value)
st.plotly_chart(px.bar(f.groupby(['channel','category'],as_index=False)[['revenue','contribution']].sum(),x='channel',y='contribution',color='category',barmode='group'))
monthly=f.assign(month=f.date.dt.to_period('M').astype(str)).groupby('month',as_index=False)[['revenue','contribution']].sum()
st.plotly_chart(px.line(monthly,x='month',y=['revenue','contribution']))
st.subheader('Customer and marketing metrics (selected channels)')
buyers=f[f.converted==1].groupby('customer_id').revenue.agg(['sum','count'])
st.write({'ROAS (simulated attributed revenue / marketing spend)':round(rev/f.marketing.sum(),2),'Repeat buyer rate':round((buyers['count']>1).mean(),3) if len(buyers) else None,'Observed revenue per buyer (not lifetime value)':round(buyers['sum'].mean(),2) if len(buyers) else None})
st.subheader('Randomized promotion experiment — full dataset')
st.dataframe(g); st.write(f'Conversion difference: {g.loc["Promotion","mean"]-g.loc["Control","mean"]:.2%}; p = {p:.4f}; 95% CI = [{ci[0]:.2%}, {ci[1]:.2%}]')
st.write('Compare contribution per session before recommending rollout:',d.groupby('variant').contribution.mean())
st.subheader('Regression models — full dataset')
st.text(logit.summary().as_text()); st.text(ols.summary().as_text())
st.download_button('Export selected sessions',f.to_csv(index=False),'sessions.csv','text/csv')

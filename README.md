# D2C Growth & Profitability Analytics
A reproducible portfolio project for beauty and personal care commerce using **synthetic** session-level data. No company data is used.

## Run locally
```bash
pip install -r requirements.txt
python generate.py
python analysis.py
streamlit run app.py
```
## Features
- Revenue, contribution margin, channel/category comparisons and monthly trends.
- Repeat buyer rate, observed revenue per buyer and illustrative ROAS.
- Randomized promotion experiment with two-proportion z-test and confidence interval.
- Logistic regression for conversion and linear regression for contribution.
- SQLite aggregation and interactive Streamlit/Plotly dashboard.

## Power BI / Excel
Import `data/sessions.csv` into Power BI or Excel. Create measures for total revenue, contribution and contribution margin (contribution / revenue), and charts by channel, category and month. No native PBIX is included. CAC and true CLV are not estimated because acquisition history and lifetime data are unavailable.

## Interpretation
Contribution subtracts simulated COGS, fulfillment and marketing costs; it is not net profit. A conversion lift alone does not justify a promotion: compare contribution per session and uncertainty. Synthetic results illustrate methods, not real business evidence. Session-level tests assume independent observations; real customer-level experiments should account for repeated customers and randomization unit.

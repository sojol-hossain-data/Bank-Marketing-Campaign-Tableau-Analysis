# Bank Marketing Campaign: Tableau Analysis

A Tableau story that measures how well a bank's term-deposit phone campaign worked, finds which customers said yes, and recommends who to call next time.

![Campaign overview](images/dashboard_1_campaign_overview.png)

## Business problem

A bank phoned 45,211 customers to sell a term deposit. Only **11.7%** subscribed. The marketing team wants to know:

1. **How effective was the campaign overall?**
2. **Which audience segments responded well, and where did it fail?**
3. **What should the next campaign do differently?**

## What's in the workbook

`workbook/Bank_Marketing_Campaign_Analysis.twbx` was built in Tableau Desktop 2026.2. It opens in the free [Tableau Public](https://public.tableau.com/app/discover) app and holds 15 worksheets, 4 dashboards and a 4-point story:

| Story point | Dashboard | Shows |
|---|---|---|
| Only 11.7% subscribed, but past subscribers said yes 64.7% of the time | 1. Campaign Overview | KPIs, previous campaign result, calls and rate by month |
| Older, younger, wealthier and loan-free customers respond best | 2. Who Subscribes | Job, age, education, balance, loans |
| Fewer, longer calls on mobile work best | 3. How We Contacted Them | Channel, number of calls, call length |
| Three priority segments: 42% of customers, 66% of subscribers | 4. What To Do Next | Priority segments and recommendations |

Every bar chart shows the **subscription rate** rather than raw counts, so segments of different sizes compare fairly. Bars are blue when the segment is at or above the 11.7% average, and grey when below.

| Who subscribes | How we contacted them |
|---|---|
| ![Who subscribes](images/dashboard_2_who_subscribes.png) | ![How we contacted them](images/dashboard_3_how_we_contacted.png) |

![What to do next](images/dashboard_4_what_to_do_next.png)

## Key findings

Overall subscription rate: 11.7% (5,289 of 45,211 customers).

| Area | Strong segment | Weak segment |
|---|---|---|
| Previous campaign | Said yes last time: **64.7%** | Not contacted before: 9.2% (82% of customers) |
| Age | 65+: **42.1%**, 18–24: 25.6% | 35–54: about 9.5% |
| Job | Students **28.7%**, retired 22.8% | Blue-collar 7.3% |
| Balance (avg yearly, €) | €2,001–5,000: **17.1%** | €0 or less: 6.9% |
| Education | Tertiary: **15.0%** | Primary: 8.6% |
| Loans | No loans: **18.2%** | Housing + personal loan: 6.1% |
| Channel | Mobile: **14.9%** | Not recorded: 4.1% |
| Calls this campaign | 1 call: **14.6%** | 6 or more calls: 5.8% |
| Call length | Over 10 minutes: **48.4%** | Under 2 minutes: 1.5% |
| Month | Mar 52.0%, Sep 46.5%, Dec 46.7%, Oct 43.8% | May: 6.7%, yet May had **30%** of all calls |

**The two hypotheses from the brief**
- **Education:** supported. Tertiary-educated customers subscribe at 15.0%, almost double the 8.6% for primary.
- **Balance:** supported. Subscription rises from 6.9% (€0 or less) to 17.1% (€2,001–5,000).

## Recommendations

Customers fall into four priority segments, checked in order:

| Segment | Customers | Subscription rate |
|---|---|---|
| 1. Said yes last time | 1,511 (3.3%) | 64.7% |
| 2. Students, retirees, 60+ | 3,558 (7.9%) | 20.6% |
| 3. No housing or personal loan | 13,759 (30.4%) | 13.0% |
| 4. Everyone else | 26,383 (58.4%) | 6.8% |

Segments 1–3 are **41.6% of customers but 66% of subscribers.**

1. Call segments 1–3 first, in that order.
2. Stop after 3 calls: 4–5 calls convert at 8.6%, and 6 or more at 5.8%.
3. Move volume out of May (30% of calls, 6.7% rate). March, September, October and December converted well, but on small volumes, so test them before scaling up.
4. Use mobile, and record the channel for every call.

> **Call duration caveat:** call length is only known after the call ends, so it explains results but can't be used to choose whom to call. Use it for caller coaching, not targeting.

## How it was built

| Step | Detail |
|---|---|
| Connect | `bank-marketing.csv` as a text-file source |
| Core calculations | `Subscribed = IF [response]="yes" THEN 1 ELSE 0 END` and `Subscription Rate = SUM([Subscribed]) / COUNT([response])` |
| Groupings | Calculated fields for age band, balance band, loan profile, contact channel, calls this campaign, call length, month and priority segment |
| Highlighting | `Vs Average` compares each segment's rate with the overall rate using a FIXED level-of-detail expression |
| Checking | `analysis/segment_analysis.py` recomputes the numbers in pandas, and they match the Tableau views |

## Dataset

`data/bank-marketing.csv`: 45,211 rows × 19 columns. It's a course version of the **Bank Marketing** dataset by Moro, Cortez & Rita (2014), from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/222/bank+marketing) (CC BY 4.0), with added `salary` and `targeted` fields. The brief and data dictionary are in [`docs/Problem_Statement.docx`](docs/Problem_Statement.docx).

## Repository structure

```
├── workbook/Bank_Marketing_Campaign_Analysis.twbx   Tableau workbook: 15 sheets, 4 dashboards, story
├── data/bank-marketing.csv                          Dataset
├── analysis/segment_analysis.py                     Recomputes every number in this README
├── images/                                          Dashboard exports
└── docs/
    ├── Problem_Statement.docx                       Brief and data dictionary
    └── PROJECT_PLAN.md                              Project plan
```

## Tools

Tableau Desktop · Python (pandas) · Git and GitHub

## Author

**Md Sojol Hossain**, IT graduate (Kent Institute Australia), incoming Master of Data Science student at Macquarie University, Sydney.
[LinkedIn](https://www.linkedin.com/in/sojol-hossain-data) · [GitHub](https://github.com/sojol-hossain-data) · [SQL portfolio](https://github.com/sojol-hossain-data/sql-portfolio)

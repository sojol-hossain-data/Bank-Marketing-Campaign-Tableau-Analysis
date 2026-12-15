# Project Plan: Bank Marketing Campaign Analysis (Tableau)

Built in Tableau Desktop 2026.2 by Md Sojol Hossain, run as a real-world analytics project: business question → data → analysis → story → recommendations → delivery.

## 1. Brief

| Item | Detail |
|---|---|
| Stakeholder | Bank marketing manager |
| Business question | How effective was the term-deposit campaign, and which segments should the next campaign target? |
| Main KPI | Subscription rate = customers who said yes ÷ customers contacted (overall 11.7%) |
| Data | `bank-marketing.csv`: 45,211 customers, 19 fields |
| Deliverable | Tableau workbook (15 sheets, 4 dashboards, 4-point story), README, GitHub repo, LinkedIn post |

## 2. Build steps in Tableau

| # | Step | Detail | Status |
|---|---|---|---|
| 1 | Connect | Text file → `bank-marketing.csv`; check field types (`day` stays a number, not a date) | Done |
| 2 | Calculated fields | `Subscribed` = `IF [response]="yes" THEN 1 ELSE 0 END`; `Subscription Rate` = `SUM([Subscribed]) / COUNT([response])` (format as %) | Done |
| 3 | Groups and bins | Age bands <25, 25–34, 35–44, 45–54, 55–64, 65+; balance bands; call length <2, 2–5, 5–10, 10+ min; calls this campaign 1, 2, 3, 4–5, 6+ | Done |
| 4 | KPI sheets | Customers contacted, subscribers, subscription rate | Done |
| 5 | Segment sheets | Rate by: previous outcome, education, balance band, age band, job, housing and personal loan, contact channel, month, calls this campaign, call length | Done |
| 6 | Dashboards | 1 Campaign overview · 2 Who subscribes (customer profile) · 3 How we contacted them (channel, month, calls) · 4 What to do next (target segments) | Done |
| 7 | Story | 4 points, one per dashboard, each caption stating the finding | Done |
| 8 | Polish | Navy header, white cards, blue/grey bars against the 11.7% average, labelled bars instead of axes, no gridlines | Done |
| 9 | Publish | Dashboard images in the README, GitHub repo, LinkedIn post. Next: Tableau Public link | Done |

## 3. Hypotheses to test

| # | Hypothesis | What the data shows |
|---|---|---|
| H1 | Higher education → higher subscription | Tertiary 15.0% vs primary 8.6% |
| H2 | Higher balance → higher subscription | 6.9% (€0 or less) up to 17.1% (€2,001–5,000) |
| H3 | Past "yes" customers say yes again | 64.7% |
| H4 | More calls → more sales | No: 14.6% after 1 call, 5.8% after 6+ |
| H5 | Customers with loans subscribe less | Housing loan 7.7% vs 16.7% without |
| H6 | Timing matters | May had 30% of calls but the lowest rate (6.7%) |
| H7 | Mobile beats landline | Mobile 14.9% vs landline 13.4%; "unknown" channel 4.1% |

All seven results are shown in the workbook and recomputed in `analysis/segment_analysis.py`.

## 4. Timeline

| When | Milestone |
|---|---|
| 15 Dec 2026 | Steps 1–9 done: workbook built, checked, published to GitHub and LinkedIn |
| Next | Publish to Tableau Public and add the live link here |

## 5. Optional extension

A logistic regression in Python that ranks the drivers of "yes", leaving out call duration because it's only known after the call. This bridges BI work to data science for the Macquarie MDS.

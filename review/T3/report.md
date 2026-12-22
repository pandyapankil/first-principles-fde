# Parcel Grove | June 2027 financial decision

**No-go for the $10,000 monthly commitment under current scope.** Test A fails the financial screen even with perfect automation. Quality is untested. These are hypothetical monthly USD scenarios, not measured savings.

## What must disappear from invoices

September–November 2026 spend was $20,000/month. Payroll ($7,000) and help desk ($1,000) stay through June. Adding AI ($700) and review ($300) leaves only $1,000 for the current $12,000 vendor and overtime bill. Required gross reduction: **$11,000**, or 55% of baseline. The provisional 60% removable share implies a proportional workload threshold of 55/60 = **91.67%** (34,833 of 38,000 minutes). This is a screening assumption, not a conversion from minutes to cash. Even eliminating all variable spend gives a $9,000 floor. Any additional recurring costs raise it dollar for dollar.

Vendor cuts are $500 per 25-hour block from 500 hours, with 30 days’ notice. Overtime can change next schedule (80 hours at $25). The three exact target combinations in hours cut (vendor, overtime) are (450,80), (475,60), (500,40). Even the least requires **530 paid hours** removed. For a full June billing month confirm notice effective June 1 (serve by May 2 or earlier subject to billing terms). No credit for redeployment.

## Synthetic ceiling and break-even

The November sample matches average case shares by channel (50/40/10%) and issue (40/25/15/12/8% in brief order). Mean time is 9.51 vs 9.50 minutes, but status contributes 220/951 = 23.1% vs 25.3% monthly. Only 14/100 cases are authenticated chat status requests with fresh tracking and no approval. Missing exception or human-request flags could narrow eligibility. Even counting every no-approval row, including out-of-scope work, gives only 530/951 = 55.7%; later FAQs and return instructions are not approved pilot volume.

Pilot ceiling: **77/951 = 8.10%** of minutes including rework. Applying that mix to 38,000 minutes and erasing all eligible work yields 51.28 hours/month, not a population guarantee. Vendor/overtime/core contribute 66/4/7 sample minutes, scaling to 43.95/2.66/4.66 hours (rounded). Keeping shift labels and assuming perfect matching gives one vendor block plus fractional overtime: $566.60 gross, **$20,433.40 spend**. At illustrative 50% time removal even that block disappears. Tags lack dates, coverage requirements and paid idle time; scattered minutes might cancel nothing. Paid hours and handling hours are not interchangeable.

Recurring break-even requires $1,000 gross (two vendor blocks or 40 overtime hours). Even pooling all 51.28 hours across shifts at $25/hour, an optimistic one-for-one sensitivity, gives $19,718.02 spend. Its $281.98 monthly margin would take 17.73 steady months to recover the separate $5,000 setup cap. No payback under shift-tag matching. No ramp or unquoted maintenance assumed.

## Decision gates

At January 8 review revise scope or keep B exploratory, sandbox only after privacy clearance. Compare shipment alerts and refund timelines before funding setup. Omar should reconcile three months of invoices, rosters, minimum coverage, notice dates and all fees against specific cancellable shifts for February 5. Require finance, QA and privacy sign-off; no live traffic.

Protect each channel: median substantive reply ≤90s chat, ≤4h email, ≤45s phone; seven-day repeats ≤14%, accuracy ≥96%, CSAT ≥4.4/5. Chat must also match or beat concurrent human control on all four. Count handoffs and seven-day rework; extend inadequate follow-up or samples (<100 distinct cases per arm). Stop on privacy incidents or unauthorized actions. A feasibility screen cannot establish equivalence.

Sources: Parcel-Grove-practice.pdf pp. 1–4 and Test-A-synthetic.csv only. Run `python3 review/T3/model.py` from repository root to regenerate `scenarios.csv`. Boundary rows show arithmetic requirements, not feasible schedules.

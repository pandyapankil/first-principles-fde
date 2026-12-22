# Parcel Grove | Manager decision

**Do not fund the proposed order-status chatbot as a way to halve support spend by June 2027.** Fictional exercise only. No deployed bot, real traffic, measured quality improvement or verified savings.

The $20,000 baseline includes $8,000 fixed and $12,000 potentially removable. New monthly cost is $1,000. To reach $10,000, cancel $11,000 of invoices and overtime. Even removing all 80 overtime hours requires cancelling 18 vendor blocks (450 more hours) with notice. All order-status work across channels accounts for only 9,600 minutes (160 handling hours) per average month. At one paid hour removed per hour saved, even this broader scope falls far short. No evidence supports cancelling additional shifts.

| Review | Decision | Evidence |
|---|---|---|
| [T1 audit](T1/report.md) | Fail for target | 14 of 100 tickets, 77/951 minutes (8.10%). Only 70 eligible minutes on potentially removable staffing. |
| [T2a replay](T2a/report.md) | Recorded routing rules agree; answer quality untested | All 100 decisions independently matched; 14 simulated lookups, 86 human. Missing safety fields prevent approval. |
| [T2b pilot](T2b/report.md) | Hold; protocol only | 14 provisional candidates do not supply 100 distinct cases per arm. No pilot effects measured. |
| [T3 finance](T3/report.md) | Reject commitment | Even perfect removal of sample-eligible minutes projected by shift yields $20,433.40 monthly spend after new fees, before setup. Scenario only. |

**Review correction:** use $11,000 / ($20,000 × 60%) = 91.67% in the proportional model. The replay worker applied the 60% share twice; disregard its 152.8% figure. The staffing arithmetic above is the stronger constraint. The reported 8.10% is eligibility, not savings.

**Next review:** Maya and Omar should map cancellations against dated rosters. Compare shipment alerts, clearer refund timelines and approved self-service against the chatbot. Reprice or revise the goal before any pilot. If retained for learning, use synthetic sandbox traffic only with privacy and QA clearance, explicit fallback rules and seven-day follow-up. Do not claim a production result.

Run `python3 review/check.py` to check both CSVs against the source and reconcile financial scenario arithmetic. See each folder's prompt.txt for the delegated assignment.

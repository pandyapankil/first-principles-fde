## T3 — Financial validation complete

**Verdict: NO-GO for the $10,000/month target by June 2027 under the current pilot scope.** Test A fails the financial feasibility screen even assuming perfect automation. Service quality remains unverified.

### Financial evidence

| Metric | Result |
|---|---:|
| Current monthly spend | $20,000 |
| Fixed monthly spend | $8,000 |
| Provisionally removable spend | $12,000 |
| New monthly AI and review costs | $1,000 |
| Required gross monthly reduction | $11,000 |
| Required workload reduction under proportional model | 91.67% |
| Eligible synthetic cases | 14/100 |
| Eligible workload | 77/951 minutes (8.10%) |
| Minimum paid hours requiring removal | 530 hours |
| Sample-based maximum eligible hours | 51.28 hours/month |

### Modeled scenarios

| Hypothetical scenario | Monthly spend | Above target |
|---|---:|---:|
| No cancellable shifts | $21,000.00 | $11,000.00 |
| 50% eligible time removal, shift-matched | $20,966.70 | $10,966.70 |
| 100% eligible time removal, shift-matched | $20,433.40 | $10,433.40 |
| Perfect pooling at highest hourly rate | $19,718.02 | $9,718.02 |

**Break-even:** The pilot must remove $1,000/month in expenses merely to cover recurring costs. Even perfect eligible-work removal under the sampled shift allocation falls short. The separate $5,000 setup investment has no payback under that scenario.

### Limitations and next step

- Synthetic eligibility is not evidence of actual savings.
- Shift labels cannot establish cancellable staffing capacity, coverage requirements or contractual availability.
- Quality, escalation, repeat-contact and customer satisfaction outcomes remain untested.

**Recommendation:** Revise scope at the January 8 review or designate Test B exploratory only. Have finance reconcile invoices, staffing schedules and contractual cancellation windows before approving any investment. Evaluate shipment alerts and refund timelines as alternatives.

### Deliverables

All outputs are inside `review/T3/`:

- [report.md](review/T3/report.md) — Financial decision, calculations, limitations and quality gates.
- [scenarios.csv](review/T3/scenarios.csv) — Ten modeled scenarios, including contractual target boundaries and break-even.
- [model.py](review/T3/model.py) — Reproducible Python standard-library calculator.

Only the two authorized source files were used. No actual savings are claimed.

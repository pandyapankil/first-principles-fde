## T2a verdict: FAIL — not ready for pilot

The proposed scope cannot support reducing monthly spending from **$20,000 to $10,000 by June 2027**, including new AI and oversight costs.

### Offline replay results

| Check | Result |
|---|---:|
| Cases replayed | 100/100 |
| Provisionally eligible | 14 |
| Routed to humans | 86 |
| Eligible agent minutes | 77/951 (8.1%) |
| Disallowed routes against recorded rules | 0 |
| Missing supplied input values | 0 |

**Financial feasibility:** The required gross monthly savings are $11,000 after accounting for $1,000 in new recurring costs. **Manager correction:** The provisional 60% applies once to the $20,000 baseline. The required proportional workload reduction is $11,000 / $12,000 = 91.67%, far above 8.10% eligibility. 

**Limitations:** This replay validates deterministic routing against available fields. It does not establish model answer quality, protected service quality, actual time reductions or realized cash savings. Language, human-help requests, identity concerns and other safety exclusions remain unverified.

**Next step:** Revise scope and financial assumptions before Test B. Any subsequent pilot should be exploratory only, subject to privacy clearance, verified safety gates, human fallback and controlled quality measurement.

### Artifacts

- [report.md](review/T2a/report.md) — verdict, calculations, evidence gaps and pilot requirements.
- [replay.csv](review/T2a/replay.csv) — all 100 cases with eligibility, route and explanation.
- [replay.py](review/T2a/replay.py) — reproducible deterministic replay and validation checks.

Only the two authorized source files were used. No live traffic, external contact or commits.

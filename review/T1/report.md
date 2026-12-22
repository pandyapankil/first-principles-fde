# Parcel Grove | Test A — fail for current scope

**Do not rely on order-status chat to reach $10,000/month by 30 June 2027.** Even eliminating every eligible sampled minute would remove only **77/951 (8.10%)**, versus **91.67%** required under the provisional proportional model. No savings or quality outcomes were measured.

## Cash hurdle

The $10,000 net monthly saving plus $700 AI and $300 review requires $11,000/month in actual cuts. With 60% of $20,000 provisionally removable, the screen requires $11,000/$12,000 = 91.67% of workload (about 34,833 of 38,000 monthly minutes) if removable spend falls proportionally. Setup is separate, capped at $5,000.

The dollar hurdle is firm; the minutes conversion is not. Fixed payroll and help desk ($8,000) plus new costs leave only $1,000 for vendor and overtime combined. Even cutting all 80 overtime hours ($2,000) requires cancelling 450 of 500 vendor hours (18 × 25-hour blocks at $20/hour, 30 days’ notice). That is 530 hours minimum, versus just 160 monthly hours for **all** order status across channels. No shift cancellations are established; redeployment saves no cash.

## November synthetic audit

`audit.csv` preserves all 100 unique rows and records every observed failure. Assume English per exercise scope. Eligibility requires order-status chat, authentication, fresh tracking and no approval. Tracking N/A outside order status is not stale. Repeat contact alone does not disqualify: 2 of 13 repeats qualify (8 of 100 repeat-case minutes). Minutes already include rework. Language, detailed causes, exceptions, explicit human requests and identity concerns cannot be independently checked from these fields; route any such unresolved safety flags to people.

| Sample group | Cases | Minutes | Eligible cases | Eligible minutes |
|---|---:|---:|---:|---:|
| Vendor | 70 | 644 | 12 | 66 |
| Overtime | 8 | 93 | 1 | 4 |
| Core | 22 | 214 | 1 | 7 |
| Total | 100 | 951 | 14 (14%) | 77 (8.10%) |

Only 70/951 minutes (7.36%) qualify on potentially reducible staffing; 7 are fixed core. Shift labels do not prove billable hours can be removed.

**Overlap:** 60 non-status cases and 50 non-chat cases overlap by 31, excluding 79 unique cases (844 minutes). Of 21 status chats (107 minutes), 3 stale (14 minutes), 2 unauthenticated (7) and 3 approval-required (12) exclude 7 unique cases (30): SIM-002 fails both authentication and approval (3). Across the full sample, exactly 1/2/3/4 rules fail for 35/37/13/1 cases respectively, totaling 86 excluded (874 minutes).

## Sample versus operating baseline

Sample ticket percentages match September–November monthly averages (4,000 cases; November alone 4,200): chat/email/phone 50/40/10%, with 458/369/124 sampled minutes. No baseline channel minutes supplied.

| Issue | Ticket share, both | Sample minutes (%) | Monthly average minutes (%) |
|---|---:|---:|---:|
| Order status | 40% | 220 (23.1%) | 9,600 (25.3%) |
| Returns | 25% | 268 (28.2%) | 10,000 (26.3%) |
| Product information | 15% | 117 (12.3%) | 4,800 (12.6%) |
| Payment issues | 12% | 184 (19.3%) | 7,200 (18.9%) |
| Damaged items | 8% | 162 (17.0%) | 6,400 (16.8%) |

Matching margins do not establish random selection, population eligibility or time saved. The monthly category ceiling alone fails the screen.

## Decision for 8 January review

Revise scope with Maya and have Omar map removable shifts to demand before B. Separately assess shipment alerts and refund timelines against AI, and screen approved product FAQs and standard return instructions. Even 15 otherwise qualifying non-chat status cases (88 minutes) are outside this pilot. Do not count later opportunities as savings.

If retained, B is exploratory, synthetic only, after privacy clearance. Compare read-only lookup with human fallback against concurrent human control, counting escalations and seven-day rework. Require chat median substantive reply ≤90s, seven-day repeats ≤14%, accuracy ≥96%, CSAT ≥4.4/5 and no worse than control on each. Maintain all channel limits (email ≤4h, phone ≤45s median). Stop on privacy incidents or unauthorized actions. No live use or expansion without required reviews.

Sources: Parcel-Grove-practice.pdf pp. 1–4; Test-A-synthetic.csv.

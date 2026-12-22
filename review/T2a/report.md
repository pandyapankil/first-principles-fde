# Parcel Grove | Test A offline replay

**Fail on workload even under favorable assumptions. Not ready for a target-validating pilot.** The current scope does not support $10,000/month all-in by 30 June 2027. Full safety eligibility remains inconclusive.

## Replay evidence

`python3 review/T2a/replay.py` from the repository root reproduces `replay.csv` from Test-A-synthetic.csv using Parcel-Grove-practice.pdf pp. 1–4. All 100 unique cases routed: 14 simulated lookups (77/951 agent minutes including rework, **8.1%**), 86 human (874 minutes). Zero lookup routes violated the five recorded conditions: chat, order status, authenticated, fresh tracking, no approval. Zero missing supplied input values; 60 tracking N/A values were all outside order status. The initially empty eligible/reason columns are outputs.

“Yes” is provisional. Language, explicit human requests, identity concerns, exceptions and refund intent lack separate evidence. Verify before lookup; unknown or disallowed means human. No independent route labels, detailed root causes or carrier timestamps were supplied. This checks rule execution, not model answers, resolution, time saved or cash savings.

Channel and issue shares match monthly case shares (50/40/10% chat/email/phone; 40/25/15/12/8% status/returns/product/payment/damage). Mean minutes 9.51 vs 9.50; random selection unverified. Separately, 35 no-approval returns/product cases (341 minutes) merit screening for standard instructions or approved FAQs only; none counted as eligible.

## Economics and decision

Fixed costs $8,000 plus budgeted AI $700 and review $300 leave $1,000 for $12,000 of vendor and overtime spend. Required gross cut: $11,000/month. **Manager correction:** The provisional 60% applies once to the $20,000 baseline. The required proportional workload reduction is $11,000 / $12,000 = 91.67%, far above 8.10% eligibility. Setup capped at $5,000 separately. These are scenarios, not measured savings.

Independently, even removing all 80 overtime hours requires cutting 450 vendor hours (18 blocks of 25, 30 days’ notice), or 530 hours total. All order status across channels averages only 160 hours/month before exclusions. Omar should verify bills, cancellable shifts, maintenance and fees; redeployment does not count.

## Next gate

Maya and Omar should revisit scope and target before B. Exploratory simulation only after missing gates, Nina’s privacy clearance, read-only sandbox and human fallback are verified. No live use. Stop on privacy incidents or unauthorized actions.

Randomize eligible customers 1:1, keep repeats together, ≥100 distinct cases per arm, extend for inadequate sample or seven-day follow-up. Leo should score every answer. Require chat median substantive reply ≤90s, repeats ≤14%, accuracy ≥96%, CSAT ≥4.4/5 and no worse than concurrent humans on each. Preserve other channel limits too (email 4h, phone 45s). Record CSAT counts, handoffs and minutes per resolution including escalation and rework. None of these pilot outcomes has been measured.

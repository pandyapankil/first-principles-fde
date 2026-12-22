# B runbook — conditional, synthetic only, not executed

## Before enrollment

1. Record A status, mode and finance-approved workload weight W (eligible baseline minutes / all support minutes) and required reduction T. Unknown A blocks start. Failed A requires revised scope and reassessment or explicit exploratory designation, never a target pass. Missing W or T bars a financial verdict.
2. Maya freezes the sampling frame, language and routing checks, carrier freshness rule and case-resolution rubric. Leo freezes scoring and stop rules; Nina must approve isolation, transient synthetic linkage, access and deletion. MDE verifies read-only tracking, approved FAQ only, synthetic Zendesk, working agent fallback and no writes to support systems, raw IDs or external uploads. Dry-check routing before enrollment. Any missing prerequisite: hold.
3. Require distinct synthetic customers, episode timestamps, cross-channel repeat linkage and seven days of observable follow-up. Confirm comparable survey and human timing evidence can be collected; generated satisfaction or assumed response times do not qualify. No live traffic. If unavailable, report missing endpoints, not proxies as passes.

## Allocation and controls

- Proposed intake 11–24 January 2027 inclusive, follow through 31 January. Screen consecutive new authenticated English order-status chats with a verified fresh carrier event, no approval or judgment needed. Route all other cases, payments, refunds, exceptions, damage, identity doubts, stale/unknown data and human requests to people. Recheck before each AI reply; post-assignment exclusions become handoffs, not deletions.
- MDE prepares concealed random permutations of two human and two AI allocations per block using a system random generator. Reveal next slot only after eligibility locks. One index episode per synthetic customer; keep assignment in a restricted ephemeral map across channels. Same-issue returns attach to that episode, never count as new enrollment. Unrelated contacts follow normal routing without re-randomization. Purge linkage and case detail after QA and follow-up; retain aggregates only.
- Current human support vs AI-first with immediate human fallback. Same intake hours, staffing access, information, clocks, survey invitation and resolution rules. Freeze versions and log aggregate deviations. Leo scores every substantive answer in both arms against timestamped tracking and approved policy, masking arm where possible. Any incorrect, unsupported or materially incomplete answer fails. Analyze as assigned including fallback, failures and unresolved work. Report shift mix by arm.

## Locked scorecard (proposed rules to approve before B)

Use the same 168 hours from index arrival for both arms. A resolution requires the requested status or an appropriate completed human resolution, with no outstanding same-issue work at cutoff. Count all same-issue work across channels. Calculate on unrounded values.

|Endpoint|Definition|AI must meet both limits|
|---|---|---|
|First reply|Median seconds from arrival to first substantive answer including waits; no greeting or routing acknowledgment; unanswered = infinite wait|≤90 s and ≤human|
|Repeat|Index cases with ≥1 new same-issue contact within 168 h / all assigned cases|≤14% and ≤human|
|Accuracy|Correct substantive answers / all substantive answers; 100% scored|≥96% and ≥human|
|CSAT|Mean of one valid 1–5 response per index; invite all identically at closure, report invited, responses and response rate|≥4.4 and ≥human|
|Human effort|All human minutes including initial work, handoffs, operational review and repeat/rework, including unresolved work, divided by resolved cases|AI < human and W × (1 − AI/human) ≥ T|
|Escalation|Cases needing transfer to another handler or AI-to-human fallback / assigned; count once|Report both rates and handoff minutes; investigate increases before recommendation|

Report resolution fraction and total minutes too. Separate research-only scoring time from recurring effort; reconcile review cost once, not twice. Do not interpret unresolved backlog as efficiency: lower AI resolution fraction blocks a positive recommendation pending review. Check absolute quality floors for both arms; human baseline miss triggers investigation, not a relaxed floor. Monitor channel aggregates separately with the same absolute limits except email median ≤14,400 s and phone ≤45 s. Unobserved channels remain unverified; chat cannot certify broader quality.

## Monitoring, power and decision

- Immediately stop on any privacy incident or unauthorized action; isolate sandbox, notify Nina and Leo, route to humans and invalidate run pending review. Pause immediately for unsafe routing, fallback failure, lost linkage, assignment contamination or missing QA coverage. Leo can halt at any time. Daily review errors and handoffs; from 20 mature cases per arm, pause on any observed quality-limit miss for QA investigation. This is an operational precaution, not a significance test. No pooling after material changes; require fresh clearance and a new run.
- Use the full fixed intake window. Require ≥100 distinct index cases per arm, complete 168-hour observation and all answers scored. If short, predeclare another two-week intake block with seven-day tail before examining comparative benefit; extend observation for immature cases. Do not extend to chase favorable results. Missing denominators, incomplete follow-up, invalid survey evidence or missing controls mean inconclusive. Report response imbalance and possible nonresponse bias even with valid responses.
- Precision illustration only: at 100 independent observations per arm, approximate 95% difference half-width `1.96 × sqrt(2p(1−p)/100)` is 9.6 percentage points for repeats at 14% and 5.4 points for accuracy at 96% assuming one answer per case. Sparse errors, correlated answers, interim checks and selective CSAT response limit inference. No variance or meaningful effect margin supplied for minutes, median latency or CSAT; no defensible power claim. Report descriptive differences and uncertainty (Wilson intervals for arm repeat proportions); never infer equivalence from nonsignificance.
- MDE and Leo review 1 February or defer if extended. Safety stop overrides all; confirmed quality miss or missed workload threshold fails B. Only complete data meeting every gate support a feasibility pass, not equivalence or cash savings. Exploratory runs stay exploratory. Omar reconciles C; Ava chairs 5 February review or records deferral. No expansion without finance, QA and privacy sign-off; no live use under this protocol.

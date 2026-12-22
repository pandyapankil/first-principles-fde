# First Principles Panel for FDEs

Can a chatbot cut a $20,000 monthly support bill in half? Open [index.html](index.html) locally in a browser after downloading or cloning the repository. No server, API key or build is needed.

1. **First Principles:** Follow the outcome, facts, assumptions and tests. Assign reviewers and record evidence before selecting a result.
2. **Client Questions:** Verify answers against sources. The email includes outstanding questions only.
3. **Savings Calculator:** Explore three scenarios or enter your own costs. Estimates do not change the reported client baseline.
4. **Download FDE handoff:** Export the current brief as text. The saved example below is the starting state, not a live record.

[Full example handoff](FDE-support-review.txt) · [Assumptions and math](ASSUMPTIONS.md) · [Prompts](PROMPTS.md) · [Reusable skill](skills/first-principles/SKILL.md)

The HTML is specific to the support case. The Markdown skill works with other problem statements. Browser storage is local, not shared. Exports include internal notes. Keep customer records and populated handoffs out of Git.

![Workflow preview](preview.png)

## License

[MIT](LICENSE) © 2026 Pankil K. Pandya

## FDE manager skill

[Installable workflow and commands](skills/fde-manager/SKILL.md) · [Four-session launcher](skills/fde-manager/dispatch.py)

Requires Freehand and Python 3.9+. Copy `skills/fde-manager/` into `~/.freehand/skills/` and start a new chat. Supply your own approved brief and case CSV; or use the synthetic files below.

> Use fde-manager to prepare four independent assignments for this brief and sample. Show me the prompts before launching.

After review, ask it to launch and reconcile the workload audit, offline replay, pilot readiness and financial validation. Launch uses four model sessions, not a live pilot. Use a private working directory outside this public checkout for client data and logs.

## Parcel Grove practice engagement

This is a fictional exercise. No real client data or live pilot results are included.

1. Download the [practice workspace](practice.html) and open it locally. Compare the [initial handoff](FDE-support-review.pdf) with the [completed questionnaire](Parcel-Grove-practice.pdf).
2. Audit the [100 synthetic cases](Test-A-synthetic.csv) before checking the [manager decision](review/decision.md).
3. Browse the [four worker assignments and reports](review/) or download the [review package](Parcel-Grove-review.zip). The controlled pilot is a protocol with a blank results template, not an executed trial.
4. Run `python3 review/check.py` from the repository root to verify the routing and financial calculations.

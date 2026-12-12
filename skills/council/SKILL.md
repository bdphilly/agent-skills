---
name: council
description: Convene an explicitly requested read-only panel for a design decision or code review. Compare independent evidence and report disagreements and a recommendation.
---

# Council

Identify the question, decision criteria, alternatives or change under review. Use the current thread and relevant local files. If there are several plausible targets and no clear one, ask which to review. Keep this assessment read-only. Avoid code edits, tracker changes, commits, external posts and paid services.

## Independent perspectives

When the user requests a panel and delegation is allowed, launch up to three independent reviewers in parallel, within the available limit. Use distinct providers or models when available and permitted, honoring any requested lineup. If the user requires specific reviewers, disclose missing ones without silently substituting. With one provider, use separate agents with different perspectives and disclose the shared provider. If delegation is unavailable, give a clearly labeled single-agent assessment.

Give each reviewer the same decision criteria, relevant constraints, paths and revision or design. For code, include staged, unstaged and relevant untracked work within scope. Have each draw an initial conclusion without seeing other opinions. Prohibit edits and further delegation. Assign a different emphasis to each seat, adapted to the question.

- **Behavior** — trace the user outcome and find a realistic failing case.
- **Reliability** — examine state transitions, failure recovery, concurrency and compatibility.
- **Design** — compare the simplest viable alternative, implementation cost and future maintenance.

Ask for a recommendation, strongest contrary argument, supporting locations or evidence, and one check that could change the conclusion. For a design, distinguish measured facts from forecasts. For code, request a trigger and observable consequence for each defect.

## Resolve the decision

Verify important claims against the same revision with read-only inspection or safe isolated checks. If it changed, identify the stale evidence. Combine duplicates. Decide based on evidence and the user's priorities, even when a minority reviewer found the decisive issue. For a material disagreement, allow one focused follow-up with the disputed evidence. Leave unverifiable questions open. Never infer consensus from a missing reply.

Lead with a recommended decision and the condition that could reverse it. Summarize each actual reviewer's perspective, material dissent, risks and the next useful verification. Stop after reporting. Implementation requires its own request.

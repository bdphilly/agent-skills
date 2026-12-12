---
name: deep-review
description: Run a bounded independent review of a local change with a different-model reviewer (GPT Sol in Codex), triage reproducible findings and recheck fixes. Use for a requested deep review or Sol loop.
---

# Deep Review

Separate review from repair. For a review alone, inspect and report. The Deep Review preset requests local repairs. Preserve any narrower user limits. Keep the work local. Use the project's tracking rules for implementation. Reviewers never edit files or update the tracker.

## Establish the revision

Identify the requested behavior, workspace, relevant paths and base from the thread and local evidence. If unclear, ask for the target. In Git inspect status, staged and unstaged changes, and relevant untracked files. Compare against HEAD for uncommitted work, or the agreed local base for committed changes. Without Git, use the available baseline and state any limits. Exclude unrelated work. Record enough to detect concurrent changes, including edits that leave HEAD unchanged.

Run relevant safe checks and record any pre-existing failures. Give the reviewer a stable revision, acceptance criteria, checks already run and scope exclusions. Avoid editing those paths until review returns. Discard stale verdicts if the revision changes.

## Review loop

1. Use one independent reviewer per round, with no further delegation. When requested and permitted, prefer a reviewer on a different model from the author: in Codex, an available GPT Sol model from the runtime's model list; in Claude Code, a subagent on another model or an installed external reviewer CLI such as codex. If unavailable, disclose it and use another permitted independent reviewer unless Sol was required. If delegation is unavailable, label the result a self-review. Never claim independent approval from a self-review. If a required reviewer is unavailable, report that gap.
2. Ask for a read-only review of the whole change in round one. Request a file and line, trigger, expected and observed behavior, impact, and a minimal reproducer for each finding. Seek a counterexample to the intended behavior. Separate blockers, other reproducible defects and optional polish. A failed or empty review gives no verdict.
3. Keep a short record per finding with stable ID, severity, evidence, disposition and round. Check each claim against the code and try to reproduce it. Reject weak findings with reasons. Prioritize actual failures over stylistic preferences. For review-only requests, stop here and report.
4. For authorized repairs, make the smallest in-scope correction. Show the failed case passing, check adjacent behavior and rerun relevant project gates. Prefer direct runtime evidence for interface changes. Send only the delta, unresolved findings and verification evidence for subsequent rounds.
5. Stop when there are no actionable defects, progress stalls, the user stops, or the review budget is reached. Default to three rounds total. Respect any smaller limit. Never count a timeout or an unreviewed final edit as approval.

Report the revision, reviewer actually used, rounds, findings by disposition, checks with results, and any remaining uncertainty. Distinguish a verified repair from an independent sign-off.

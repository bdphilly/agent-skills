---
name: resume-work
description: Recover an interrupted local task from the current thread, workspace and optional Beads history. Use to resume or catch up on a specific unfinished objective.
---

# Resume

Recover the most recent unfinished objective in scope. For a catch-up or status request, summarize only. The Resume preset requests continuation. Honor the latest corrections, pauses, boundaries and approvals. Do not start unrelated backlog work, publish, clean up another session or infer new permissions.

1. **Reconstruct intent.** Read the thread or supplied handoff for the task ID, workspace, acceptance checks, work already attempted, and why it stopped. Treat historical notes as evidence. A fresh thread may lack that context. Ask for the task ID or intended outcome when evidence is ambiguous.
2. **Reconcile state.** Inspect relevant local files and existing changes, including staged and untracked paths. Check whether the intended behavior already works. Verify any previously running process or delegated job using its recorded identity before restarting it. Never assume interrupted writes failed or rerun a non-repeatable action blindly.
3. **Check ownership.** In a Beads project use its skill when available and follow its instructions. Run bd prime when needed, bd show ID and bd list --status=in_progress --json. Compare notes, affected paths, dependencies and active owners with this thread. A matching account alone does not identify the session. Claim an open, unowned task before edits where required. Respect supervisor ownership and avoid overlapping writers. Without Beads, use the project's own records and current workspace. If a required tracker is unavailable, report the gap.
4. **Choose the next step.** If complete, verify and report without redoing the work. If superseded, paused, assigned elsewhere or ambiguous, explain why and request only the missing decision if necessary. If blocked, check whether the blocker persists and continue independent steps of this objective only. If active and authorized, briefly state what remains, then continue from the first unverified step. Keep earlier edits intact.
5. **Verify and hand off.** Reproduce the intended outcome, exercise relevant edge cases and run applicable project checks. Reconcile the final changes with the original scope. Record the result using local tracking rules and close only verified work you own. Report what was recovered, what changed, evidence and remaining blockers.

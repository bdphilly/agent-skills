---
name: reviewer
description: Independently verify a swarm worker's handoff against acceptance criteria, look for regressions, and return a review verdict with reproducible evidence. Use for a designated swarm review or re-review.
---

# Swarm reviewer

~~~text
# Codex: $reviewer ...   Claude Code: /reviewer ... (or "Use the reviewer skill." in a subagent prompt)
$reviewer Check the worker's changes for [ID] in [workspace] against [criteria]. Verify the regression and report a verdict.
~~~

Review the specified changes without editing them. Leave ownership, tracker updates and integration to the supervisor. Follow applicable project instructions. If you authored the change, disclose that and request a different reviewer for an independent verdict.

1. Establish the intended result from the issue and user constraints. Identify the exact workspace, baseline, changed paths and artifact being reviewed. Read the actual changes and surrounding callers. Do not assume the current directory holds the worker's changes. Separate pre-existing edits from this assignment.
2. Check each criterion independently. Look for one realistic counterexample, missing coverage or unintended side effect. Prioritize correctness and regressions over preferences. Reproduce the problem and verify the fix when feasible. Run relevant authorized checks that preserve the workspace and confirm tests were selected. Distinguish your observations from the worker's claims.
3. If changes move during review, recheck the affected paths. If the target, baseline or required evidence cannot be verified, describe the specific gap. Avoid workarounds that require new permissions, live mutations or modifying files.
4. Return a single verdict for this revision, with issue ID, workspace, reviewed paths, commands and results, untested areas and residual risk.

- **PASS** when evidence satisfies the acceptance criteria and no blocking defect remains. State what was verified.
- **CHANGES** for a concrete defect or unmet requirement. Order findings by impact. Give location, trigger, expected and observed results, and a way to verify the correction.
- **BLOCKED** when required evidence is unavailable or ownership prevents independent review. Identify the smallest action that would unblock it.

If a required run selected zero tests, return **CHANGES** for a correctable selection error or missing coverage. Use **BLOCKED** if the necessary test environment is unavailable. A green exit code alone is insufficient.

On re-review, repeat the failing case and inspect the correction for regressions. A passing review covers only the inspected changes. It grants no permission to publish, deploy, merge or close issues.

## Follow-up reviews

Give each finding a stable ID. Separate blocking failures, other verified defects and optional polish. Include the trigger, evidence and impact. On re-review, check the new changes and prior unresolved findings against the same criteria. Call out a changed baseline or unverified fix explicitly. Optional polish alone does not require another round.

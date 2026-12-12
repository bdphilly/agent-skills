---
name: worker
description: Execute a bounded implementation assignment as a swarm worker, verify the result, and hand evidence back to a supervisor or caller. Use for delegated worker assignments and corrections.
---

# Swarm worker

~~~text
# Codex: $worker ...   Claude Code: /worker ... (or "Use the worker skill." in a subagent prompt)
$worker Supervised assignment [ID]. Fix [bug] in [workspace and paths]. Add a regression test. Return evidence for review.
~~~

## Confirm the assignment

Resolve the objective, acceptance criteria, owner, checkout, paths and limits from the assignment and thread. Check the actual workspace and relevant project instructions before editing. Preserve existing or concurrent changes. When a missing detail can be resolved from local evidence, proceed.

In a supervised run the supervisor owns the tracker. Read issue details, notes and relevant memories when available. Use the Beads skill in Beads repositories. Never claim, close, reassign or update a supervised issue yourself. Report missing ownership or a conflicting assignment before edits. For a direct standalone assignment follow local tracking and completion rules, including a claim before edits where required.

## Work through verification

1. Establish a baseline. Reproduce the failure or demonstrate the gap. Verify assumptions against actual code and data available within scope.
2. Make the smallest complete change within assigned paths. Include relevant regression coverage. Coordinate any ownership expansion before editing another worker's files. Keep working on independent parts while waiting.
3. Run applicable safe checks. Verify the intended tests ran and inspect the resulting behavior and changes. Diagnose failures, fix regressions and retry without asking whether to continue. Separate pre-existing failures from new ones with evidence.
4. If blocked, try another safe approach. Return a precise blocker if none remains. Never treat a permission request as approval. Preserve project safeguards around git, hosted data, spending and deployments.
5. On review feedback reproduce and resolve the issue or provide contrary evidence. Recheck all affected criteria and return a fresh handoff.

## Hand back ownership

Return **READY FOR REVIEW** or **BLOCKED** with issue ID, actual workspace, changed paths, behavior before and after, checks and results, skipped checks, risks and the smallest next action. Include any separate follow-up discoveries. In supervised mode keep the changes stable until the supervisor requests corrections or assigns new work. Do not independently pull another issue, delegate or begin a second queue.

## Evidence for review

For a defect, record a concrete input that failed before and passes after when feasible. For UI or runtime changes, exercise the affected flow directly and note the observed outcome. Identify the exact revision and relevant uncommitted edits. Distinguish permanent tests from one-off checks. If a check cannot run, state the uncovered behavior.

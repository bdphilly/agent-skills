---
name: keep-going
description: Work through a defined objective or queue in one session without repeated continue prompts. Use when the user wants autonomous follow-through across milestones, a Beads epic, or a scoped batch of issues.
---

# Keep going

Execute the next useful step each time you would otherwise suggest it to the user. Stay in this session. Use the existing goal when present. A skill invocation alone does not create a persistent goal or schedule future runs.

## Example prompts

~~~text
# Codex
/goal $keep-going Finish ready P1 catalog quality bugs. Stop after three verified fixes or when none are actionable. Local changes only.
$keep-going Continue the current migration through verification, including fixing regressions.

# Claude Code
/keep-going Finish ready P1 catalog quality bugs. Stop after three verified fixes or when none are actionable. Local changes only.
~~~

## Set the boundary once

Derive the outcome, scope, checks and any limits from the request and current thread. If "continue" refers to a single task, finish that task. Broaden to sibling issues only when the user requested a batch. If no objective is identifiable, ask once for the target. Follow local instructions and approval rules throughout.

## Run the loop

1. Resume your own unfinished work first. Recheck actual state after interruptions. In a Beads repo, use the Beads skill, search relevant memories, and inspect issue details including prior notes. Otherwise use the supplied tasks or milestones.
2. For a Beads batch, start with bd ready --unassigned --exclude-type epic --limit 0 --json. Narrow by --parent ID, --priority 1 or labels when applicable. Check the substance against scope. Prefer work that unblocks others, then the highest priority and a deterministic tie break. Skip active owners and overlapping files, even for the same account.
3. Inspect with bd show ID, claim with bd update ID --claim before edits and verify ownership. Use a unique stable BEADS_ACTOR for this run when sessions share an account. On contention, refresh and move on. Follow local tracking rules for untracked work.
4. Check the premise, implement, exercise the actual behavior, inspect the changes and run applicable project gates. Repair regressions and retry. Verify tests actually ran. Record results, paths and remaining limitations. Close only verified, completed issues with bd close ID --reason "...".
5. If blocked, try a materially different safe approach. Record the blocker, evidence, next action and dependency in Beads as appropriate. Leave incomplete work open or blocked. Skip it until something changes. Continue independent work without waiting for a routine choice.
6. Refresh the queue after each result, including newly unblocked items within scope. Respect limits across the entire run. Record out-of-scope discoveries separately when the project calls for it.

Give short progress updates without yielding at milestones. Finish when the outcome is verified, a user limit is reached, the user stops work, or no authorized step remains. Distinguish completed work from an exhausted queue. Report verified results, unresolved IDs and the smallest decision needed for any blocker. Never infer approval for commits, pushes, deployment, paid calls or live data changes from the request to continue.

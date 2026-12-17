---
name: merge-to-main
description: Merge worktree branches into the default branch, or push already committed work when the user asks to push. In T3, delegate routine Git operations to Luna.
---

# Merge worktree branch(es) into main

## Scope and T3 delegation

Apply the user's limits throughout. A local-only merge ends before any push. For a push-only request, use the push-only procedure below and skip both merge cases.

In T3, keep the current thread model. Unless the user requests otherwise, delegate routine execution to one Luna agent using `delegate_task` with `isolation: "shared"` and `target.model: "gpt-6-luna"`. Consult `orchestrator_capabilities` once per thread and select the current provider when it offers Luna. If Luna is unavailable in T3, report that and ask before substituting another model. Outside T3, execute directly.

Give the agent the checkout path, intended branches, exact authorized operations, checks and applicable procedure below. Delegated agents execute directly and never delegate again. Wait for the result without running concurrent Git writes. Have Luna return conflicts, divergent history, uncertain file ownership or failed checks to the parent with the current Git state. The parent handles judgment and repairs within scope before resuming. Report checks, commit IDs and remote verification.

## Push only

Check the requested branch, remote, outgoing commits and working tree. Preserve uncommitted changes. Push only the intended existing branch with a normal push. Verify the remote ref against the intended commit using `git ls-remote`. Skip staging, committing, merging, pulling and branch sweeps.

## Merge workflow

Determine the repository's default branch (`main` or `master`, via `git symbolic-ref refs/remotes/origin/HEAD` or local branch check) and your current branch (`git branch --show-current`).

## Case 1: You are in a worktree on a feature/task branch (not the default branch)
1. Check `git status`. If there are completed uncommitted edits, stage and commit them with a concise commit message. Do not commit obvious scratch files or secrets.
2. Fetch the latest default branch (`git fetch origin`) and locate the main checkout path via `git worktree list`.
3. In the main checkout, ensure the default branch is up to date (`git pull --ff-only`), then merge this worktree's branch into it (`git merge --no-ff <branch>` or clean fast-forward if linear).
4. If there are merge conflicts, resolve them carefully, preserving the intent of both sides.
5. Run the project's test suite / typecheck / build if configured, and fix any issues before pushing.
6. If authorized, push the default branch to `origin` and verify the remote commit. Then report the merged commit(s) and test results.

## Case 2: You are on the default branch (`main` / `master`)
1. Run `git worktree list` and `git branch --no-merged` to find all unmerged task/worktree branches (such as `t3/*`).
2. For each unmerged worktree, check its `git status`. If it has completed uncommitted edits, commit them on its branch first (skip empty or clearly abandoned/broken worktrees and note why).
3. Pull the latest default branch (`git pull --ff-only`), then merge each ready branch into the default branch one by one, resolving any conflicts cleanly.
4. Run the project's test suite / typecheck / build once merges are complete, and fix any failures.
5. If authorized, push the default branch to `origin` and verify the remote commit. Then report which branches were merged, any branches skipped, and the test results.

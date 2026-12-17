# Agent presets

Seven work modes and eight reusable skills that work in both **Codex** and **Claude Code**. The repo holds no account data or project history.

| # | Mode | Codex | Claude Code | Behavior |
| --- | --- | --- | --- | --- |
| 1 | Autonomous | `/presets` slot 1 | `/mode-autonomous` | Continue one objective through verification with `keep-going`. |
| 2 | Swarm | slot 2 | `/mode-swarm` | Coordinate up to three helpers through `supervisor`, `worker` and `reviewer`. |
| 3 | Backlog | slot 3 | `/mode-backlog` | Work through actionable Beads issues locally with the swarm. |
| 4 | Deep Review | slot 4 | `/mode-deep-review` | Up to three rounds of independent review and local fixes. Prefers a different-model reviewer. |
| 5 | Council | slot 5 | `/mode-council` | Up to three independent read-only perspectives and a recommendation. |
| 6 | Resume | slot 6 | `/mode-resume` | Recover and continue the last unfinished local objective. |
| 7 | Find 10x | slot 7 | `/mode-10x` | Investigate a possible 10x runtime speedup and verify gains on a representative workload. |

Find 10x is a standalone prompt. Run it in context or specify a workload, for example `/mode-10x CSV import` in Claude Code.

Each skill can also be called directly: `$council` in Codex, `/council` in Claude Code.

Use `$merge-to-main` in Codex or `/merge-to-main` in Claude Code. Specify a branch to limit the merge. On the default branch, the full workflow considers all unmerged worktrees. A push-only request skips commits and merges.

In T3, the skill delegates routine Git operations to Luna and returns conflicts and failed checks to the parent thread. It asks before substituting another model if Luna is unavailable. Outside T3, the current agent runs the workflow directly.

## Install

Clone the repo and use Python 3.11 or newer. The installer uses only the standard library. On Windows, use `py -3` instead of `python3`.

```sh
python3 install.py --target both --dry-run   # preview
python3 install.py --target both             # Codex + Claude Code
python3 install.py --target codex            # default when --target is omitted
python3 install.py --target claude
```

| Target | Installs into | Writes |
| --- | --- | --- |
| `codex` | `$CODEX_HOME` or `~/.codex` | `skills/*` and preset slots in `config.toml` |
| `claude` | `$CLAUDE_CONFIG_DIR` or `~/.claude` | `skills/*/SKILL.md` and `commands/mode-*.md` |

Use `--home PATH` with a single target, or `--claude-home PATH` with `--target both`, to install into a separate profile.

The installer preserves unrelated settings and upgrades unmodified files from earlier releases. If a slot or skill file has been customized, installation stops before anything is written. Compare the listed entries with this repo and resolve them before retrying. Changed files are backed up in a private `before-agent-presets-*` folder under the target home.

Afterwards, start a fresh session. In Codex, type `/presets`. In Claude Code, type `/mode-`.

### Claude Code plugin (alternative)

This repo is also a Claude Code plugin marketplace. Instead of running `install.py --target claude`:

```text
/plugin marketplace add <owner>/<repo>
/plugin install agent-presets@agent-presets
```

Plugin commands are namespaced, for example `/agent-presets:mode-swarm` and `/agent-presets:council`. Pick one install method so the skills are not loaded twice.

## Layout

| Path | Used by |
| --- | --- |
| `skills/*/SKILL.md` | Both agents. The single source of truth for behavior. |
| `skills/*/agents/openai.yaml` | Codex display metadata only |
| `presets.toml` | Codex preset slots |
| `commands/mode-*.md` | Claude Code preset commands |
| `.claude-plugin/` | Claude Code plugin and marketplace manifests |
| `install.py` | Installer for either agent |

When you edit a mode, update both `presets.toml` and the matching `commands/mode-*.md`.

## Requirements and limits

- **Codex:** use a Codex CLI with [terminal presets](https://developers.openai.com/codex/config-reference/) and goals support.
- **Claude Code:** Codex's `/goal` has no direct equivalent. The modes run within the current session. For recurring runs, combine them with `/loop`.
- **Both:** subagent availability and model choices depend on the runtime. Deep Review prefers a reviewer on a different model: GPT Sol in Codex, and another model or an installed `codex` CLI in Claude Code. Council can use different perspectives on the same provider and discloses the limited coverage. For review without edits, use Council or explicitly request a read-only review.

Backlog mode requires an initialized Beads project and the `bd` CLI. Project-specific instructions and tracker data stay with the project. To resume on a second machine, supply the project and the relevant handoff or issue ID separately. Chat history and active sessions do not transfer.

## Credits

Deep Review, Council, Resume and the swarm verification guidance adapt ideas from [Theo Browne’s Tstack](https://github.com/t3dotgg/tstack) skills `sol-loop`, `council`, `catch-up` and `full-send`. See [the upstream MIT license](TSTACK-LICENSE.txt). These adaptations omit GitHub publishing, automatic merging and cleanup of prior work.

# Project Takeover

[简体中文](README.zh-CN.md) · [Download v1.0.0](https://github.com/Yocaihua8/project-takeover/releases/download/v1.0.0/project-takeover.zip) · [Standalone prompt](prompts/project-takeover.md) · [MIT](LICENSE)

A Codex skill for taking over an existing codebase. Ask the agent to recover the user contract, reproduce failures and verify a refactor against the original behavior. Use it when inheriting a project from another model or team.

**What does “saved” mean?** If you edit a note while its previous version is being saved, a green check mark can hide lost text. Project Takeover asks the agent to replay the sequence, reopen the note and compare its actual contents. [Try this and two more examples](examples/README.md).

## Start here

Download the [skill ZIP](https://github.com/Yocaihua8/project-takeover/releases/download/v1.0.0/project-takeover.zip) and extract its `project-takeover` folder into `$CODEX_HOME/skills` (default `~/.codex/skills`). The resulting path should end in `skills/project-takeover/SKILL.md`. If a copy already exists, compare local changes before replacing it. For a fresh installation with Git, choose one command below.

**PowerShell**

```powershell
$root = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
git clone --depth 1 --branch v1.0.0 https://github.com/Yocaihua8/project-takeover.git (Join-Path $root 'skills/project-takeover')
```

**macOS / Linux**

```sh
git clone --depth 1 --branch v1.0.0 https://github.com/Yocaihua8/project-takeover.git "${CODEX_HOME:-$HOME/.codex}/skills/project-takeover"
```

Open a new Codex session in the target repository. The default mode edits local files. Start with an audit when you want findings first.

```text
$project-takeover Audit only. Investigate data loss during saves.
Show a minimal counterexample and leave the workspace unchanged.
```

```text
$project-takeover Take over this repository. Compare relevant GitHub projects,
improve the architecture and core workflows, and verify the changes locally.
Preserve public interfaces. Report evidence and unresolved risks in English.
```

The modular instructions are in Chinese. Ask for output in your language. For an English-only workflow, give a coding agent the [English prompt](prompts/project-takeover.md). The [Chinese prompt](prompts/project-takeover.zh-CN.md) includes every reference inline. Both work as plain text in editors such as Cursor. Actual editing and testing require access to the project and suitable tools.

## Choose the scope

| Request | Expected result |
|---|---|
| Full takeover | Baseline, peer research, implementation, regression checks and a review of the actual product |
| Audit only | Ranked findings and reproducible counterexamples, with no writes to the original workspace |
| Focus on one subsystem | Changes limited to that scope with checks at dependency boundaries |
| Resume earlier work | Compare the handoff with current files, preserve local edits and recheck stale claims |

No permission to publish, deploy or change production data is implied. For offline work, say “work offline.” The agent should identify research and tests it could not perform.

## How it works

[SKILL.md](SKILL.md) routes work to six focused guides.

| Guide | Question |
|---|---|
| [Research](references/research.md) | Which peer implementation solves the same constraint, and what did it cost? |
| [Correctness](references/correctness.md) | Which reachable sequence breaks the rule? What has actually been proved? |
| [Experience](references/experience.md) | Which step can disappear without losing user control? |
| [Architecture](references/architecture.md) | Who owns each state transition, including failed migrations? |
| [Agent guidance](references/agent-guidance.md) | Can a recurring mistake be prevented by construction? |
| [Verification](references/verification.md) | Can someone else reproduce the benefit and identify untested paths? |

Try a 100× performance target, challenge half the production code, generalize past bugs into properties and seek proofs or counterexamples for hidden invariants. These experiments guide investigation. No deletion quota or speedup is guaranteed.

## Reproduce the release

With Python 3.10+ and no third-party packages, run the following at the repository root.

```sh
python scripts/build.py
python -m unittest discover -s tests -v
python examples/replay.py
```

The build checks local Markdown links and Chinese prompt consistency, then writes the installable ZIP, both prompts and SHA-256 sums to `dist/`. After changing the skill or its guides, run `python scripts/build.py --write` and review the independently authored English edition. CI tests packaging and examples. It does not evaluate live model behavior.

## Credits

Inspired by [Lauren Tan’s four challenges](https://github.com/cursor/plugins/issues/1376) and [pstack](https://github.com/cursor/plugins/tree/main/pstack). This independent adaptation runs without that plugin. [Changes](CHANGELOG.md) · [MIT license](LICENSE)

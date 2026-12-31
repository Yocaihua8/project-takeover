# Project Takeover

[简体中文](README.zh-CN.md) · [Standalone prompt](prompts/project-takeover.md) · [Examples](examples/README.md)

Open your project in Codex and send the message below. **The default mode edits local files.** Choose audit only if you want findings first.

```text
$project-takeover
```

## Research and business examples

```text
$project-takeover Reassess our channel research. We can pilot one channel. Recompute contribution, challenge the recommendation and revise the memo and comparison table.
```

```text
$project-takeover Improve this returns process. Trace missed handoffs and duplicate claims, revise the rules and replay exceptions. Leave software unchanged.
```

## Seven software use cases

Copy one message and add any scope limits or acceptance criteria.

| Goal | Message to send |
|---|---|
| Full upgrade | `$project-takeover Take over this project. Compare relevant GitHub projects, improve the architecture and core workflows, then run and verify the result.` |
| Audit only | `$project-takeover Audit only. Rank findings by impact, cite source locations and give minimal counterexamples. Leave the workspace untouched.` |
| Architecture | `$project-takeover Remove duplicate state and redundant abstractions. Preserve public interfaces and test compatibility.` |
| User experience | `$project-takeover Simplify the main user journeys. Exercise loading, failure, retry and recovery states.` |
| Correctness | `$project-takeover Find implicit invariants. Prove them or show counterexamples, turn historical bugs into property tests and flag open questions.` |
| Performance | `$project-takeover Challenge the core path to run 100 times faster. Compare identical workloads before and after and verify output quality.` |
| Resume with a new model | `$project-takeover Pick up the previous model’s work. Check local changes and prior claims, rerun key tests and continue.` |

## Example · From investigation to a verified fix

A note looks saved, but reopening it loses the last edit. Start by isolating the failure.

```text
$project-takeover Audit only. Save B, then type C before the write finishes.
When B completes, close and reopen the note. Compare the save indicator,
close confirmation and actual stored text.
```

Then narrow the change to the behavior you observed.

```text
$project-takeover Fix only the save issue we reproduced. Keep typing enabled.
Test consecutive saves, out-of-order completion and retry after failure.
Report the before and after results.
```

Add “work offline” to prohibit network access. The default scope excludes pushes, releases and production writes. You can also give the [standalone prompt](prompts/project-takeover.md) to a coding agent with project access.

## How it works

[SKILL.md](SKILL.md) routes work to eight focused guides.

| Guide | Question |
|---|---|
| [Market research](references/market.md) | Which evidence would change the decision? |
| [Business workflows and deliverables](references/outcomes.md) | Can the intended recipient complete the task and recover from failure? |
| [Software research](references/research.md) | Which peer implementation solves the same constraint, and what did it cost? |
| [Correctness](references/correctness.md) | Which reachable sequence breaks the rule? What has actually been proved? |
| [Experience](references/experience.md) | Which step can disappear without losing user control? |
| [Architecture](references/architecture.md) | Who owns each state transition, including failed migrations? |
| [Agent guidance](references/agent-guidance.md) | Can a recurring mistake be prevented by construction? |
| [Verification](references/verification.md) | Can someone else reproduce the benefit and identify untested paths? |

Try a 100× performance target, challenge half the production code, generalize past bugs into properties and seek proofs or counterexamples for hidden invariants. These experiments guide investigation. No deletion quota or speedup is guaranteed.

## Reproduce the release

With Python 3.10+ and no third-party packages, run the following at the repository root.

```sh
python scripts/build.py --check
python scripts/build.py
python -m unittest discover -s tests -v
python examples/replay.py
```

`--check` validates the source and prompts without writing. Use `python scripts/build.py --installed <skill-directory>` to compare an installed skill with the packaged files, including through a shared directory link. The default build writes the installable ZIP, both prompts and SHA-256 sums to `dist/`. Supply `--output-dir` to build elsewhere. Put each guide link on its own line and keep any conditions on separate lines. After changing the skill or its guides, run `python scripts/build.py --write` and review the independently authored English edition. CI tests packaging and examples. It does not evaluate live model behavior.

## Credits

Inspired by [Lauren Tan’s four challenges](https://github.com/cursor/plugins/issues/1376) and [pstack](https://github.com/cursor/plugins/tree/main/pstack). This independent adaptation runs without that plugin. [Changes](CHANGELOG.md)

## License

This branch uses the source-available [MIT + NO CLAUDE license (MITNC-1.0)](LICENSE). Section 2 excludes Anthropic, its affiliates and systems such as Claude operating for their benefit. It covers prompts, code and documentation. Section 2(c) preserves independent users’ choice of tools for their own non-Anthropic purposes.

[Community license source](https://github.com/the-shop/mitnc/tree/c60939f0d38bcd3368c16680de33d2cf96adb87a) · [Original MIT terms for v1.0.0](https://github.com/Yocaihua8/project-takeover/blob/v1.0.0/LICENSE)

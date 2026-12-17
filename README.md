# 觉醒的熊Bear进化引擎

**Evolution Engine for Codex** · [简体中文](README_CN.md) · [Experiment guide](docs/guide.md) · [MIT](LICENSE)

Would you ship a compressor that shrinks a log from 300 bytes to 15, but inflates a one-byte flag to nine? This skill asks Codex to show the worst case alongside the average before recommending a change.

It saves a baseline, tests competing ideas under the same conditions and leaves a decision log. Use it for code, prompts, workflows or skills. The default budget is two rounds.

## Install in one project

From your project root, run the following in a POSIX shell with Git installed.

```sh
mkdir -p .agents/skills
git clone https://github.com/shizhihe1997-glitch/evolution-engine.git .agents/skills/evolution-engine
```

Open the project in Codex and try this prompt. The skill instructions are in Chinese. You can request an English report.

> $evolution-engine Reduce the size of our JSON exports. Preserve every field and value. Compare the same fixtures, report the worst case and keep a rollback copy. Stop after two rounds. Report in English.

## Run the demo without an AI account

From the cloned skill directory, use Python 3.11 with the standard library.

```sh
python3 examples/demo.py
python3 -m unittest discover -s tests
```

| Experiment | Bytes before → after | Decision |
| --- | --- | --- |
| Compact two JSON fixtures | 21 → 18, 9 → 7 | **adopt** · both round-trip |
| Remove all spaces | 8 → 7, 5 → 3 | **keep** · “New York” loses a space |
| Compress a log and a flag | 300 → 15, 1 → 9 | **review** · the flag grows |

These are small reproducible examples of the [comparison script](scripts/compare.py). They measure bytes on fixed inputs. They cannot predict how well an AI agent will perform on your tasks. Compression sizes can vary by zlib version.

## Contribute

Open an issue with a minimal example, fixed inputs, the expected decision and what actually happened. Remove secrets and private records first. For changes to the evaluator, include a regression test with an independently chosen expected outcome.

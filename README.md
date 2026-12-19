# 觉醒的熊Bear进化引擎

**让 Codex 用同一组样本对比新旧版本，告诉你哪里变好了，哪里退步了。**

[中文使用说明](README_CN.md) · [Experiment guide](docs/guide.md) · [MIT](LICENSE)

**Evolution Engine** is a Codex skill for comparing changes to code, prompts, workflows and other skills. You get a working candidate, a record of what changed and a way back to the original.

## Would you ship this change?

A compressor cuts total size from **301 bytes to 24**. Look at the two inputs separately.

| Input | Original | Compressed |
| --- | ---: | ---: |
| Log | 300 bytes | 15 bytes |
| Flag | 1 byte | 9 bytes |

The verdict is **review**. If most of your traffic consists of small flags, the total for this sample could lead you to the wrong decision. Try a representative batch before switching.

## 快速开始 · Quick start

Run these commands from your project root in a POSIX shell with Git installed.

```sh
mkdir -p .agents/skills
git clone https://github.com/shizhihe1997-glitch/evolution-engine.git .agents/skills/evolution-engine
```

Open the project in Codex and try one of these prompts. The [skill instructions](SKILL.md) are in Chinese. You can request an English report.

**Code · Reduce export size**

> $evolution-engine Reduce the size of our JSON exports. Preserve every field and value. Compare the same files before and after, show the worst case and explain how to roll back. Report in English.

**Writing · 比较两个文案开头**

> $evolution-engine 保留这段课程介绍的原稿，再写两个开头。一个从家长的疑问切入，一个从孩子的作品切入。核对课程事实，给出一份不标版本的读者盲评稿。拿到反馈前，先别宣布哪个更好。

## How it works

1. **Set the test.** Save the original, choose a metric and agree on what must stay intact and how much improvement would matter.
2. **Compare versions.** Try a change on the same inputs. Check the worst case and revisit earlier failures.
3. **Record the decision.** Keep the evidence, unresolved questions and rollback steps with the project. By default, Codex stops after at most two rounds, or sooner if it meets the goal or runs out of useful tests.

## Reproduce the decisions locally

From the project root after installation, run the demo and tests with Python 3.11. They use only the standard library and require no API key.

```sh
cd .agents/skills/evolution-engine
python3 examples/demo.py
python3 -m unittest discover -s tests
```

| Demo | Bytes before → after | Why the script chose this result |
| --- | --- | --- |
| Compact JSON | 21 → 18, 9 → 7 | **adopt** · Both inputs shrink and round-trip exactly. |
| Strip spaces | 8 → 7, 5 → 3 | **keep** · “New York” becomes “NewYork”, breaking the preservation rule. |
| Compress a log and a flag | 300 → 15, 1 → 9 | **review** · The average improves, but the flag grows. |

The [demo](examples/demo.py) checks the [comparison script](scripts/compare.py) on fixed inputs. Compression sizes can vary by zlib version. These examples measure bytes and cannot predict AI performance on your tasks.

## Contribute

Open an issue with a minimal example, the expected decision and the actual result. Remove secrets and private records first. For changes to the evaluator, include a regression test with an independently chosen expected outcome.

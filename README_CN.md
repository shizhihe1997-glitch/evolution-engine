# 觉醒的熊Bear进化引擎

**让 Codex 用同一组样本检验改动，留下证据和可回退的版本。** · [English](README.md) · [实验手册](docs/guide.md) · [MIT](LICENSE)

一段日志从 300 字节压到 15 字节，一个开关却从 1 字节涨到 9 字节。平均值很好看，这个改动该上线吗？进化引擎会把出现退步的样本单独列出来，提醒你复核。

适合迭代代码、提示词、工作流和技能。默认最多两轮，达标或缺少有效验证时提前停止。

## 安装与调用

在项目根目录打开终端，使用 Git 和兼容 POSIX 的命令行运行以下命令。

```sh
mkdir -p .agents/skills
git clone https://github.com/shizhihe1997-glitch/evolution-engine.git .agents/skills/evolution-engine
```

在 Codex 中打开项目，试试以下指令。

> $evolution-engine 优化项目里的 JSON 导出体积，字段和值必须完整。用相同样本对比新旧版本，给出最差个案和回退方法，最多两轮。

也可以用于主观任务。

> $evolution-engine 为这段课程介绍写两个开头，分别从家长的疑问和孩子的作品切入。保留课程事实，设计盲评问题。没有读者反馈时，请把结论标为待验证。

## 先跑一次本地演示

进入下载的技能目录。演示用 Python 3.11 标准库，无需 API 密钥。

```sh
python3 examples/demo.py
python3 -m unittest discover -s tests
```

| 实验 | 两个样本的字节变化 | 结果 |
| --- | --- | --- |
| 压紧 JSON | 21 → 18，9 → 7 | **adopt** · 两个样本均可还原 |
| 删除所有空格 | 8 → 7，5 → 3 | **keep** · New York 丢失空格，保留原版 |
| 压缩日志和开关 | 300 → 15，1 → 9 | **review** · 小样本变大，需要复核 |

[演示代码](examples/demo.py) 实测的是固定样本的字节数，压缩结果可能随 zlib 版本变化。这些数据只验证比较逻辑，无法证明 AI 在其他任务上的提升幅度。

欢迎用 Issue 分享能复现的失败案例。请附上脱敏样本、预期判断和实际结果。修改评价脚本时，请同时提交独立确定预期结果的回归测试。

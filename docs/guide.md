# 实验手册 · Experiment guide

[中文首页](../README_CN.md) · [English](../README.md)

```mermaid
flowchart TD
    A[Freeze baseline and criteria] --> B[Predict and build a candidate]
    B --> C[Repeat the same tests]
    C --> D{Hard constraints met?}
    D -->|No| E[Keep baseline]
    D -->|Yes| F[Check gain and worst case]
    F --> G[Record evidence and decision]
    E --> G
    G -->|Budget and useful test remain| B
    G -->|Done| H[Deliver result and rollback path]
```

## 数值比较 · Paired measurements

Save this as `trial.json` in a working copy. Run `python3 scripts/compare.py trial.json` there. The example returns `review` because sample B grew.

在工作副本中把以下内容保存为 `trial.json`，运行上述命令。样本 B 变大，结果为 `review`。

```json
{
  "before_ids": ["A", "B"],
  "after_ids": ["A", "B"],
  "before": [300, 1],
  "after": [15, 9],
  "direction": "min",
  "min_gain": 1,
  "constraints_ok": true,
  "evidence": "test"
}
```

Use unique IDs in matching order and equal weights in one unit. Choose `min` for smaller or `max` for larger. The mean gain must be positive and reach the absolute threshold. Evidence labels are `test`, `observed` and `blind`. Read the decision on stdout and the reason on stderr. Invalid input can produce `review` with exit status zero.

样本 ID 必须唯一、顺序一致，指标同单位且等权。越小越好用 `min`，越大越好用 `max`。平均改善必须为正且达到绝对门槛。证据类型依次为可复跑测试、实测和盲评。请读取标准输出的判断和标准错误的原因，退出码为零也可能需要复核。

A failed constraint vetoes adoption. Insufficient gain keeps the baseline. A passing mean with any regression triggers review. Even an adopt verdict needs a check for noise, representativeness and correct labels before use.

硬约束失败或收益不足就保留原版。平均达标但存在退步时复核。数值通过后仍须核实噪声、样本代表性和证据来源。

## 每轮记录 · Round log

Keep this in your project alongside the baseline and candidate. 每轮在项目内追加一条记录。

- Goal, metric, minimum gain / 目标、指标、最低收益
- Constraints, budget, stop rule / 硬约束、预算、停止条件
- Prediction and failure signal / 预测与失败信号
- Inputs, command, evidence path / 输入、复跑命令、证据路径
- Worst case and unknowns / 最差个案与未知项
- Decision, rollback, next test / 决定、回退方法、下一次实验

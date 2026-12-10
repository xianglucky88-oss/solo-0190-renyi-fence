# Renyi Fence

按 Rényi 阶数编制高斯查询的组合隐私账，按人群并行界和 epsilon 预算放行阶段。

## Linux 运行

使用 Python **3.11.2**，仅依赖标准库。在仓库根目录执行以下命令。

```sh
python3 --version
python3 -m compileall -q renyifence
python3 -m renyifence.demo all
```

## Python 接口

```python
from renyifence import Event, Limit, gaussian, propose, start
grid = (2, 4, 8, 16)
receipt = propose(start(grid), [Event('training', gaussian(grid, 1, 4))], Limit(2, .001))
assert receipt.accepted
```

## 工作流

| 命令 | 验证内容 |
| --- | --- |
| `python3 -m renyifence.demo curve` | 单步隐私界与敏感度；重数、零成本和不兼容阶数 |
| `python3 -m renyifence.demo ledger` | 组内累加、组间取最坏并签发回执 |
| `python3 -m renyifence.demo budget` | 在目标 ε 下事务式接受或拒绝候选 |
| `python3 -m renyifence.demo calibrate` | 反求重复 Gaussian 查询达到门槛的噪声 |
| `python3 -m renyifence.demo review` | 估计可公开的最坏分组并对照回放 |
| `python3 -m renyifence.demo privacy` | 随机响应、无事件预算及 δ 误差边界 |

输入约束及模块索引见 [PROJECT_SPEC.md](PROJECT_SPEC.md)。

## 多阶段 Rényi 发布计划

按重叠人群与 Rényi 阶维护 Pareto 状态，保留阶段级可选变体、强制约束、状态上限、完整近优候选及反事实更换结果。epsilon 使用离散阶网格。

阶级和人群账不可先折叠为单个 ε；状态超限后可复验已有完整策略，最优性仍未知。

| 已验证工作流 | 行为 |
| --- | --- |
| `python3 -m renyifence.demo optimize_variants` | 组合预算内的最大效用变体集 |
| `python3 -m renyifence.demo reject_mandatory_release` | 强制发布阶段的不可行结论 |
| `python3 -m renyifence.demo cap_release_search` | 状态预算下返回完整候选计划 |
| `python3 -m renyifence.demo compare_replacements` | 固定其余阶段的反事实账本 |

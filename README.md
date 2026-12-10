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

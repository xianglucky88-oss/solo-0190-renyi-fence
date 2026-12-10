# Renyi Fence 算法规格

账本输入是机制、敏感度、噪声标准差和预先划定的人群。共享查询作用于所有人，命名人群须互斥，组内成本按阶相加；各人群可独立选使 ε 最小的阶，最终取最大 ε。候选批次按完整账本检查，失败时返回原快照。校准返回搜索区间内的接受点；浮点值代表离散网格估计，调用方负责邻接模型、互斥声明与部署余量。

## 模块索引

| 模块 | 职责 |
| --- | --- |
| `renyifence/apply.py` | Apply a stage without mutating any existing snapshot. |
| `renyifence/bisect_scale.py` | Find an accepting upper bracket for a decreasing cost function. |
| `renyifence/calibrate.py` | Find a sufficient common Gaussian noise level for a repeated stage. |
| `renyifence/calibration.py` | Result of a monotone budget search. |
| `renyifence/common_order.py` | Calculate the stricter single-order population comparison. |
| `renyifence/consistency.py` | Rebuild and compare a snapshot against its event record. |
| `renyifence/contributions.py` | Explain one published order using additive stage contributions. |
| `renyifence/curve.py` | Immutable privacy costs on one order grid. |
| `renyifence/delta.py` | Normalize the additive privacy slack. |
| `renyifence/envelope.py` | Pointwise conservative bound over disjoint participant classes. |
| `renyifence/epsilon.py` | Select the smallest RDP conversion bound on the supplied grid. |
| `renyifence/event.py` | One immutable mechanism execution declaration. |
| `renyifence/gaussian.py` | Rényi divergence for a Gaussian mechanism with known sensitivity. |
| `renyifence/limit.py` | The release limit shared by a batch of proposals. |
| `renyifence/logsum.py` | Stable aggregation of a pair of log likelihood terms. |
| `renyifence/match_grid.py` | Check comparability before any elementwise combination. |
| `renyifence/orders.py` | Finite Rényi order grids used for discrete minimization. |
| `renyifence/population.py` | Resolve the total curve experienced by each participant class. |
| `renyifence/propose.py` | Check a batch atomically against the release budget. |
| `renyifence/receipt.py` | Decision and projected bound for a submitted batch. |
| `renyifence/repeat.py` | Compose repeated uses of the same mechanism. |
| `renyifence/replay.py` | Replay declared stages using the same immutable event transition. |
| `renyifence/report.py` | Report a uniform epsilon via class-specific order minimization. |
| `renyifence/residual.py` | Compute available headroom in the published budget units. |
| `renyifence/response.py` | Rényi divergence for symmetric binary randomized response. |
| `renyifence/scales.py` | Validation for mechanism scales and budgets. |
| `renyifence/sequential.py` | Compose privacy curves for mechanisms affecting the same participant. |
| `renyifence/start.py` | Create an empty accountant. |
| `renyifence/state.py` | Committed privacy accounting state. |
| `renyifence/times.py` | Integer multiplicity validation. |
| `renyifence/zero.py` | Construct the identity for sequential composition. |

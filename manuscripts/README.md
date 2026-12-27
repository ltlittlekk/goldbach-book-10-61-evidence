# 10.61 的原始中文手稿

**2026 年 12 月 27 日，Goldbach 已验收原题的否定。** [官方记录](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/54162174da76d7c8eb5545c8cae47d3e819a8598)与[最终定理](../lean/Conjectures/Cuts/Refute9d23e16de781e80561548adf.lean)可直接核对。

[原书第 222 页](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf#page=240)的 10.61 询问，当底数是大于 2 的 Pisot 数时，限制在相应康托集中的点是否一概不可能有模一均匀分布的幂轨道。一个底数配上一个点，且同一个点对全部闭区间都给出正确频率，就能反驳这个全称断言。

## 三份原稿

| [v1 清单](../EVIDENCE-v1.json) | 文件 | 作用 |
| --- | --- | --- |
| manuscript-001 | [General22](General22.md) | 先取得有限阶逼近 |
| manuscript-002 | [Coupling22](Coupling22.md) | 对固定底数同时消去全部非零整数频率 |
| manuscript-003 | [Review22](Review22.md) | 复核依赖关系，另给出一个论证 |

这三份稿件按最初留证的字节原样保存，题头所述状态和文内轮次均保留原貌。[旧版首页](https://github.com/ltlittlekk/goldbach-book-10-61-evidence/blob/01baf67f97d6fab96a307727235969e17954a547/README.md)记录了当时的状态。本说明及下列两个导航页为后来补写，不属于 v1 原件。

- [平稳律记号的出处](Chains21.md)
- [早期高次数逼近的范围](Limit20.md)

[英文研究说明](../note/Pisot-Cantor-1061.pdf)整理了定性论证。正式核验对象是 [v3](../EVIDENCE-v3.json) 的 Lean 证明。手稿、论文说明和 Lean 文件之间存在技术差异，例如初始律的构造和平滑估计。正式验收并不意味着文中每个中间估计都经过平台形式化核验。

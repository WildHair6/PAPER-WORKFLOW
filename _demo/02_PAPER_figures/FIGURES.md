# 图目录(Provenance 记录)

## fig01_feasibility_scaling

- **生成脚本**: `figures/src/fig01_feasibility_scaling.py`
- **输入数据**: `code/results/exp01_feasibility_scaling.csv`
- **生成命令**: `python figures/src/fig01_feasibility_scaling.py`(脚本内部按相对路径定位仓库根,任意机器可重跑)
- **上游实验**: `code/python/experiments/exp01_feasibility_scaling.py`(单轴 bang-bang 可行时间下界估计,$\theta_0=1.2$rad, $J=15$kg·m², $\tau_{\max}=0.15$N·m)
- **论文引用位置**: 待正式写作时填(测试稿暂未引用)
- **Caption 草稿**: "Feasible terminal time ratio $T_{f,\min}^{\mathrm{fault}}/T_{f,\min}^{\mathrm{healthy}}$ as a function of the post-fault actuator authority factor $k$ on the affected axis. The ratio scales as $k^{-1/2}$."
- **状态**: 通过视觉自检(matplotlib 渲染清晰、矢量、色盲安全单色、图例数学符号正确)
- **已知缺口**: 期刊规格用的是 scipilot 内置 IEEE 预设(单栏 3.5in),因为该 skill 目前没有 AIAA 专属预设——这与此前 skill 核查阶段"需自行补 AIAA/IEEE 图规格"的结论一致,数值上 AIAA 单栏与 IEEE 接近(~3.5in),可接受但非精确匹配。

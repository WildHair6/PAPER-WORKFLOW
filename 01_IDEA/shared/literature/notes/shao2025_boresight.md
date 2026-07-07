# Shao, Yang, Li, Zuo, Romero, Hu (2025) — Prescribed-Time Boresight Control of Spacecraft Under Pointing Constraints

- **来源**: arXiv:2504.04312v4 (2025-04), IEEE journal format
- **BibTeX key**: `shao2025boresight`(见 refs.bib)
- **原文**: `pdf/shao2025_boresight.pdf`;数学公式请读 `pdf/shao2025_source/bare_jrnl_new_sample4.tex`(pymupdf4llm 转出的 MD 公式全部丢失,不可用)

## 解决了什么
双回路方案:①制导律引导 boresight 向量从任意初始姿态在**预设时间**内到达目标邻域,同时全程避开带安全裕度的禁止区域(pointing constraint);②基于扰动观测器(PTDO)的简化姿态跟踪控制器,在"安全管道"内实现预设时间跟踪。

## 假设是什么
- 提出新的 C¹ 连续、饱和的 PTA(prescribed-time adjustment)函数(称 PPTA),解决传统 lead-switching 方法只能做到不连续或不可微的问题——这对二阶及以上系统的控制器设计是硬约束。
- 扰动可通过 PTDO 在预设时间内精确重构(暗含扰动有界且变化率有界的假设,需查原文确认具体条件)。

## 它自己承认的局限
- 论文标题聚焦 "boresight"(指向轴,简化姿态,2 自由度),而非完整三轴姿态——回避了三轴执行器分配和饱和的耦合问题。
- 未见对执行器(反作用轮/推力器)本身的力矩/动量饱和做显式处理——这是与 EPTPAC 系列工作的核心差异点。

## 对我可复用的技巧
- **PPTA 函数构造思路**(C¹ 连续 + 饱和)可能是解决"execution 阶段执行器故障时如何保持预设时间收敛不发散"的关键素材——需要在 idea-A 沙箱里详细验证其饱和机制是否可以叠加到 EPTPAC 的双回路结构上。
- 制导+跟踪双回路架构与我们 EPTPAC 论文思路同构,可作为最新的直接竞争工作,写入 novelty_check.md。

## 引用状态
`verified`(doi.org 直接返回 BibTeX,来源为 arXiv 官方 API,可信)

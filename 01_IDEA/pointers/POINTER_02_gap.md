---
step: I-2
title: Gap 分析
status: in_progress
depends_on: [I-1]
next: I-3
gate: none
---

## 本步骤做什么
把文献压成一张"方法 × 维度"对比矩阵,空白格即候选 gap;每个 gap 必须通过"重要且困难"检验。

## 核心要义
1. 维度按控制论文的评审关注点取:收敛保证类型 / 约束处理(执行器/状态)/ 保守性 / 参数整定难度 / 计算负担 / 实验验证水平。
2. 每个候选 gap 强制回答:"为什么重要"(不重要的空白不是 gap)和"为什么难"(不难的空白早被做了)。
3. 产出进 `shared/gap_analysis.md`(事实层);由 gap 引出的**具体 idea 主张不写在这里**,写进各自沙箱。

## 产出物
- [ ] shared/gap_analysis.md(矩阵 + gap 候选清单)
- [ ] shared/questions.md(暂不成 idea 的开放问题,入池)

## 完成标记
矩阵覆盖 I-1 全部精读文献;至少 2 个 gap 通过"重要且困难"检验;decisions.md 记录取舍理由。

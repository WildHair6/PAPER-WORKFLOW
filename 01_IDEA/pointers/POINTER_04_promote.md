---
step: I-4
title: 晋升门禁
status: todo
depends_on: [I-3]
next: P-1
gate: HUMAN 🔒
---

## 本步骤做什么
从 validated 沙箱中选定进入正式写作的 idea,人工确认后晋升。

## 核心要义
1. **本步骤 AI 无权标 done。** AI 只准备决策材料:创新点草案(≤3条)、与最近工作的差异表、预估工作量、目标期刊建议(影响写作风格与篇幅)。
2. 人工确认后:①IDEA_FINAL.md 定稿;②git merge 该 idea 分支到 main;③decisions.md 记录"为什么选它、为什么现在"。
4. 未晋升但 validated 的沙箱保留原状(不杀),标 `on-hold`。

## 产出物
- [ ] IDEA_FINAL.md(问题定义 + 创新点 ≤3 条 + 目标期刊)
- [ ] decisions.md 新条目(人工签字段:由用户本人填写日期确认)

## 完成标记
IDEA_FINAL.md 存在且 decisions.md 有用户确认条目;02_PAPER/POINTER_01 解锁。

---
step: P-5
title: 投稿冻结
status: todo
depends_on: [P-4]
next: P-6
gate: HUMAN 🔒 + repro-audit
---

## 做什么
冻结投稿包:working/ 快照复制到 submitted/,配 cover letter 与推荐审稿人。

## 核心要义
1. 冻结前跑 repro-audit:论文中每个数字/每张图 ↔ code/results 对账,不一致即阻断。
2. cover letter 三段式(EPTPAC 模板):技术动机(2段)→ 方案概述(1段)→ 原创性/无利益冲突声明;一页以内。
3. 推荐审稿人按细分方向精确匹配(每个方向一位),邮箱需人工核实。
4. **人工门禁**:冻结动作由用户确认执行;AI 只准备清单。

## 产出物
- [ ] submitted/{source/, main.pdf, cover_letter.md}
- [ ] suggested_reviewers.md
- [ ] repro-audit 通过记录

## 完成标记
用户在 decisions.md 确认投出;CHANGELOG 记录冻结 commit hash。

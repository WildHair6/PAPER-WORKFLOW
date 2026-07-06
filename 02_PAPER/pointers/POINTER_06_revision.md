---
step: P-6
title: 修回(可重入,每轮复制一节)
status: todo
depends_on: [P-5]
next: —
gate: HUMAN 🔒(每轮提交前)
---

## 每轮修回 SOP(R1/R2/R3 同构)
1. 意见信原样存 `RX/decision_letter.md`(不许改写)。
2. 拆解成 `RX/comments_table.md`:每条意见一行 [原文|类型(方法/实验/表述)|回应策略|改动位置|状态]。这张表是本轮总控清单。
3. 在 working/ 改稿;每条改动在表中登记位置。
4. `latexdiff <上轮冻结版> working → RX/revised_markup/`(R1 基线是 submitted/,R2 基线是 R1/revised_clean/)。
5. 写 response letter:逐条 Comment → Response → Change(注明"第X页第Y段",与 markup 页码对齐);措辞用 review-response skill 规范。
6. 冻结 RX/revised_clean/ + resubmission cover letter;人工确认后提交。

## 核心要义
- 审稿人问到的每个问题,回应里必须有"改了什么"或"为什么不改"之一,不许含糊。
- notes/reviewer_qa.md 里写作期攒的预判弹药此时兑现。

## —— R1(待开启) ——
status: todo

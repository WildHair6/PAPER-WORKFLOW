---
step: I-1
title: 文献调研
status: in_progress
depends_on: []
next: I-2
gate: none
---

## 本步骤做什么
围绕候选方向做三层漏斗式文献调研:AI 初筛(标题/摘要)→ 下载转 MD(skill)→ 人工精读笔记。

## 核心要义
1. 双线检索:问题域(spacecraft attitude / prescribed-time / actuator saturation)× 方法域(PTC 缩放函数 / 时变高增益 / 轨迹规划+跟踪)。
2. WoS 查已发表(用 literature-download),**arXiv 查最新预印本**(novelty 的生死线,WoS 收录有滞后)。
3. 每篇精读笔记必答四问:解决了什么 / 假设是什么 / 它自己承认的局限是什么 / 对我可复用的引理或技巧。
4. 引文纪律:只有进了 `shared/refs.bib` 且带 `verified` 标记的文献才允许被后续任何文档引用。

## 产出物
- [ ] shared/literature/pdf+md+notes(每篇一份笔记)
- [ ] shared/refs.bib(doi.org 自动生成,人工核对)

## 完成标记
覆盖两条检索线、近 5 年顶刊 + 最近 6 个月 arXiv;notes 数量 ≥ 精读目标数;00_WORKFLOW.md 表格更新。

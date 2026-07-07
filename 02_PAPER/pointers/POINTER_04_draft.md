---
step: P-4
title: 全文初稿
status: todo
depends_on: [P-3]
next: P-5
gate: self-review + citation-audit
---

## 做什么
在 manuscript/working/ 完成全文;顺序:Related Work/Intro(第二遍)→ Abstract → Conclusion。

## 核心要义
1. 语言规范(EPTPAC 定型风格):定义句现在时;推导衔接 yields/we obtain 分层;每个新符号紧跟 where 从句;贡献声明主动语态;禁空洞形容词,优势用数字。
0. **图片路径**:导言区用 `\graphicspath{{../../figures/output/}}` 统一声明,`\includegraphics` 只写文件名,不手写相对路径——实测证实同一张图在 working/(2层)、R1/revised_markup/(3层)等不同快照深度下相对路径不同,极易出错且编译前无预警(2026-07-07 实测中两次因此编译失败)。
2. 写完跑三道自检:paper-self-review(结构/overclaim 审查)→ writing-anti-ai(去 AI 腔)→ citation-verification(引文核对,refs.bib 逐条 verified)。
3. 导师意见进 working/feedback/ 按日期存,改动记 CHANGELOG.md。

## 产出物
- [ ] manuscript/working/ 完整可编译(latexmk 通过)
- [ ] 三道自检记录

## 完成标记
latexmk 零错误编译;三道自检全过;CHANGELOG 记录里程碑。

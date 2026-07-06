---
step: P-3
title: 仿真实验与图表
status: todo
depends_on: [P-2]
next: P-4
gate: provenance-check
---

## 做什么
每个实验一个脚本(exp01_xxx.py / exp02_xxx.m),原始数据落 `code/results/`(语言无关格式),图从 results 生成,一图一脚本。

## 核心要义
1. **可审计产物**(采纳 Claude Science):FIGURES.md 每张图必填四字段——生成脚本 / 输入数据 / 生成命令 / 论文引用位置。审稿人要求改图时能一键重生成。
2. 对比实验必须含最强 baseline;消融说明每个模块必要性;计算时间表注明硬件。
3. 图规格:矢量 PDF/EPS,期刊单双栏尺寸(用 scipilot-figure-skill,出图后走其视觉自检闭环)。
4. 仿真先跑退化情形对账(已知结论复现)再跑新方法。

## 产出物
- [ ] code/python|matlab/experiments/expXX_*.py|m
- [ ] code/results/(csv/npz/mat)
- [ ] figures/src/*.py + figures/output/*.pdf
- [ ] figures/FIGURES.md(provenance 齐全)

## 完成标记
FIGURES.md 无空字段;任一图可从命令一键重生成;README 的"脚本→数据→图表"总表完整。

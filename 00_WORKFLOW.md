# 总控指针(Master Pointer)

> 任何新会话先读本文件。规则:①每步工作按对应 POINTER 执行;②status 只能按 todo → in_progress → done 推进;③带 🔒 的步骤为人工门禁,AI 不得自行标 done;④idea 相关一切产物只能写入其沙箱文件夹。

## 当前状态

- **活跃阶段**: 01_IDEA
- **当前指针**: `01_IDEA/pointers/POINTER_03_incubate.md`
- **活跃 idea 沙箱**: idea-A_pt-wheel-failure

## 步骤总表

| # | 指针 | 阶段 | status | 产出物 |
|---|------|------|--------|--------|
| I-1 | POINTER_01_literature | IDEA | in_progress | shared/literature/, refs.bib |
| I-2 | POINTER_02_gap | IDEA | in_progress | shared/gap_analysis.md |
| I-3 | POINTER_03_incubate | IDEA | in_progress | ideas/<slug>/(推导+toy 仿真+novelty) |
| I-4 🔒 | POINTER_04_promote | IDEA | todo | IDEA_FINAL.md(人工确认) |
| P-1 | POINTER_01_outline | PAPER | todo | 骨架 + notes/symbols.md |
| P-2 | POINTER_02_method | PAPER | todo | 方法推导(过证明对抗审查后 done) |
| P-3 | POINTER_03_experiments | PAPER | todo | code/ + results/ + figures/ |
| P-4 | POINTER_04_draft | PAPER | todo | manuscript/working/ 全文 |
| P-5 🔒 | POINTER_05_submit | PAPER | todo | submitted/ 冻结包(人工确认) |
| P-6 | POINTER_06_revision | PAPER | todo | R1/R2/... 修回包 |

## Idea 沙箱看板

> **隔离机制 = 目录边界,不是 git 分支。**(实测发现分支切换会导致 untracked 沙箱文件夹从工作区消失的风险,已改用单分支+目录隔离,见 TEST_REPORT.md)

| 沙箱 | 状态 | 备注 |
|------|------|------|
| idea-A_pt-actuator-fault | incubating(风险标记,分叉待决策) | toy 推导显示单轴 T_f,min blowup 温和(1/√k),证据不足以 validated;三轴耦合分析未做 |
| ~~idea-B_formation-eptpac~~ | killed → graveyard | 共享 T_f 下"精确同步"是自动的,非真实分布式挑战;已审计共享层污染并修正 gap_analysis.md |

## 核心追溯链(采纳自 claude-scholar)

question → evidence(文献) → experiment(代码+数据) → analysis(图表) → claim(论文断言) → writing
每个 claim 必须能沿链条回溯;断链 = 不能写进论文。

---
step: I-3
title: Idea 孵化(沙箱)
status: in_progress
depends_on: [I-2]
next: I-4
gate: auto(每个转移条件见下)
---

## 本步骤做什么
每个候选 idea 开独立沙箱(文件夹+git 分支),按状态机推进:candidate → incubating → validated;任一门禁失败即执行杀死 SOP。

## 核心要义
1. **沙箱纪律**:该 idea 的推导、代码、图、草稿段落只能写在 `ideas/<slug>/` 内。
2. candidate→incubating 门禁:novelty check——与最近 3 篇工作的差异是本质的(方法/保证/问题设定),由独立上下文做证伪式审查。
3. incubating→validated 门禁:①核心引理/定理草稿通过证伪审查(每个条件都被用到、每步放缩成立);②toy 仿真支持理论预期(先用退化情形验证代码正确,再测新理论)。
4. 杀死 SOP:POST_MORTEM.md(死因/死在哪步/复活条件)→ 整体移入 graveyard → git tag `killed/<slug>` → 共享层污染审计。

## 产出物(每个沙箱)
- [ ] IDEA.md(一句话主张 + 预期贡献)
- [ ] novelty_check.md(攻防记录)
- [ ] derivation/(推导草稿)
- [ ] toy_exp/(代码+图,含退化情形对照)
- [ ] STATUS.md(状态流转记录,含时间和依据)

## 完成标记
至少一个沙箱达到 validated;死亡沙箱均有完整 POST_MORTEM;00_WORKFLOW.md 看板同步。

---
step: P-2
title: 方法推导
status: todo
depends_on: [P-1]
next: P-3
gate: proof-check(对抗审查)
---

## 做什么
把沙箱推导升级为正式定理链:Assumption → Lemma → Theorem → Proof,每个数学对象出场前定义。

## 核心要义
1. 定理陈述里每个条件必须在证明中被用到,用不到就删(EPTPAC 教训)。
2. 新增系数/符号同步三处:Nomenclature、正文定义处、全部用到的证明步(EPTPAC 的 ν̂ᵢ 教训:改一处漏两处)。
3. Remark 只放工程直觉(参数怎么选、条件何时易满足),不混证明内容。
4. **完成门槛不是"写完",是"通过证明对抗审查"**:用 proof-checker skill 在独立上下文逐步证伪。

## 产出物
- [ ] manuscript/working/sections/method.tex
- [ ] 证明对抗审查记录(每个定理一份:通过/修正记录)

## 完成标记
全部定理过审;symbols.md 与正文零冲突。

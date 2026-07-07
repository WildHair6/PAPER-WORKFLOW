# Temple Workflow 实测报告

> 实测日期 2026-07-07。方法:真装 skill、真跑命令、真建产物,不模拟不省略。发现问题即改,改不完的记录待办。

## 严重发现:「一个 idea 一个 git 分支」设计有缺陷 —— 已改用替代方案

### 复现步骤
```
git checkout -b idea/A-pt-actuator-fault   # 在此分支写 idea-A 沙箱内容并 commit
git checkout master
git checkout -b idea/B-formation-eptpac
git ls-tree master -- 01_IDEA/             # 结果:master 树里根本没有 01_IDEA/ideas 目录
```

### 根因
`01_IDEA/ideas/idea-A_.../` 这类沙箱文件夹在写入时**从未被 git add**,所以对 git 而言它是 untracked 文件。untracked 文件不受 `git checkout` 分支切换影响——文件夹留在磁盘上纯粹是巧合,不是设计生效。如果按最初设计"每次到沙箱工作时都在该 idea 分支上 commit",那么:
1. 只要中途 `git add -A` 把沙箱内容纳入跟踪并提交到 idea-A 分支,一旦切到 idea-B 分支,**idea-A 的沙箱文件夹会从工作目录消失**(除非它也存在于 idea-B 分支的历史里)。
2. 这对用户极度危险——非 git 重度用户很容易在切分支后惊慌"我的推导文件没了"。
3. 更根本的问题:「一个 idea 一个分支」假设 idea 之间是互斥的替代方案(像代码的 feature branch),但实际上多个 idea 需要**同时在磁盘上并存、随时对照查看**(这是 §2 设计里"沙箱"一词的本意——物理隔离,不是时间线隔离)。

### 修正方案
**放弃「idea 分支」,改为「idea 文件夹 + 单一 git 历史」**:
- 所有 idea 沙箱文件夹**始终**在 master(或唯一工作分支)上同时存在、同时可见。
- 隔离机制**仅靠目录边界**(`ideas/idea-A_xxx/` vs `ideas/idea-B_xxx/`),不再需要靠分支切换。
- git 的作用退化为「线性历史记录」,不作为隔离手段:每次沙箱内有实质性推进就提交,commit message 标注是哪个 idea(如 `idea-A: toy feasibility derivation, round 1`),需要回看某个 idea 在某个时间点的状态时用 `git log --all -- 01_IDEA/ideas/idea-A_xxx/` 而不是切分支。
- 杀死一个 idea 时,`git mv` 整个文件夹到 `graveyard/` 并提交,**不是**打 tag 到某个要被抛弃的分支——这样 graveyard 里的死 idea 和存活 idea 永远在同一棵树上共存,天然防止"忘记自己还有个分支没合并"这类 git 卫生问题。
- 仅在"两个 idea 需要真正并行修改同一份共享文件(罕见)"时才考虑临时分支,且必须记得合并或明确放弃。

### 状态
✅ 已在下方重新执行 idea-B 全流程时改用新方案验证。原 idea-A 分支的历史予以保留作为可读记录,但后续统一在 master 工作。

---

（后续发现持续追加于此文件）

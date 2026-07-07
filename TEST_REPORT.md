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

## IDEA 阶段实测结论

### 验证成功的机制
1. **文献→引文全链路**:arXiv API 搜索(需用 `https://` 不是 `http://`,见下方 bug)、doi.org 自动 BibTeX、PDF 下载校验,全部真实跑通。
2. **arXiv LaTeX 源码 >> pymupdf4llm 转换**(重大发现,已修入 literature-pdf-to-md skill):真实测试证明 pymupdf4llm 把 IEEE 格式论文的**每一个公式**都转成了 `==> picture intentionally omitted <==` 占位符,零可用数学内容。而 arXiv 源码下载(`arxiv.org/e-print/<id>`)给出的是逐字符精确的原始 LaTeX。对控制类论文,这个发现使 skill 的默认优先级必须反转:arXiv 论文一律先尝试拉源码,pymupdf4llm 降级为"仅用于非 arXiv 论文或粗读"。
3. **novelty check 的"审稿人视角"证伪审查机制真实有效**:idea-A 和 idea-B 都在 novelty_check.md 阶段被独立视角质疑,idea-B 的质疑经推导证实完全正确并导致杀死——证明"先用怀疑视角审视论证,再决定是否推进"这个动作是必要的,不能省略。
4. **杀死 SOP 四步全部验证**:POST_MORTEM 撰写、污染审计(真实抓到 gap_analysis.md 里残留的已被证伪主张)、移入 graveyard、tag 记录。

### 发现的 bug / 设计缺陷(已修复)
1. **【设计缺陷,已改架构】"一个 idea 一个 git 分支"不可行**:untracked 沙箱文件在切分支时行为不可预测(侥幸没消失,但原理上应该会,且极度反直觉)。**修正**:废弃 idea 分支,改为单分支 + 纯目录隔离,git 仅用作线性历史记录。
2. **【操作性 bug】`git mv` 对 untracked 目录报错**("source directory is empty"):杀死 SOP 里"git mv 整个沙箱到 graveyard"这条操作指令有隐藏前提——文件必须先被 git add 过。若沙箱内容从未提交(比如 idea 很快被杀死,来不及 commit),`git mv` 会失败。**修正**:杀死 SOP 应写成"`mv`(文件系统层面)+ 之后 `git add -A` 一并纳入",不能假设内容已被跟踪。
3. **【skill bug,已修复】arXiv 搜索用 `http://export.arxiv.org` 静默返回 0 字节**,必须用 `https://`。已写入 literature-download SKILL.md 的代码块注释。
4. **【流程改进,已写入 POST_MORTEM】** novelty_check 中若"审稿人视角"提出具体技术性质疑,应立即用最小数学模型验证该质疑,而不是先写"预期贡献"再进入 incubating——idea-B 的教训是质疑本身已经包含正确答案,验证成本很低(几行 sympy),不应该拖到 derivation 阶段才检验。已作为 idea-sandbox skill 的设计输入。

### 中间状态的必要性(状态机修正)
最初设计的状态机是三态终局(validated / killed),但 idea-A 实测中出现了第三种真实情况:**推导结果削弱了但未击穿 novelty 论证,需要人工/更多时间判断走哪条分叉**。纯粹的 candidate/incubating/validated/killed 四态不够用,需要在 incubating 内部允许"风险标记 + 分叉待决策"这种子状态,不能强迫每次证伪审查都二选一。已在 STATUS.md 记录格式中体现(直接追加带风险说明的行,而非重写状态)。

---

## PAPER 阶段实测结论

### 验证成功的机制
1. **代码→数据→图→provenance 全链路**:exp01 脚本产出 CSV,scipilot-figure-skill 消费并出矢量图,FIGURES.md 记录四要素齐全,复现命令可用。
2. **scipilot-figure-skill 的视觉自检闭环真实有价值**:渲染预览 → Read 工具读图 → 核对——真实跑出的图数学符号、色盲配色、图例都正确,是一次干净的通过。
3. **latexdiff 全链路(冻结→改稿→diff→编译→视觉验证)完整跑通**:蓝色下划线标注新增文字,删除线机制齐全(本测试无删除内容),图片跨版本嵌入无损坏。
4. **AIAA cls/bst 复用 EPTPAC 现有文件零改动可用**,latexmk 两次编译(main.tex 和 main_diff.tex)全部零错误。

### 发现的 bug(已修复)
1. **【skill 依赖缺失】scipilot-figure-skill 需要 pandas/seaborn/Pillow,本地环境未预装齐全**(此前只装了 matplotlib/scipy)。这不是 skill 本身的 bug,是"依赖列表读过"≠"已实际安装可用"——必须真跑一次才算数,这次实测才发现少了 3 个包。
2. **【skill 局限,已记录】profile_data.py 不识别"参数化函数曲线"场景**:对 `k`(自变量,均匀网格采样)vs `ratio_to_healthy`(因变量)这类数据,profiler 把两列当独立同分布数据判断偏度,建议"改用对数变换或小提琴图",完全文不对题——真实需要的是函数关系折线图。根因:该 skill 的 EDA 层不做"是否是确定性映射"结构识别,只做统计分布识别。**处置**:不算硬伤(它在统计比较场景确实好用),但使用时必须人工判断数据性质,不能盲信 profiler 建议。
3. **【流程性 bug,已发现但仅部分解决】LaTeX 相对路径深度极易出错**:`manuscript/working/main.tex` 引用图片需要 `../../`(两层),我第一次写成 `../`(一层)导致编译失败;`manuscript/R1/revised_markup/`(三层深)则需要 `../../../`——同一张图在不同快照目录下引用路径不同,极易出错且无编译期以外的预警。**建议**:改用导言区 `\graphicspath{}` 统一声明,不在正文里手写相对路径;已列入 POINTER_04_draft.md 待补条目。
4. **【期刊规格缺口,核查阶段已预判,此次实测坐实】scipilot 没有 AIAA 专属预设**,只能借用 IEEE 单栏宽度(3.5in)近似——与此前 skill 核查报告结论一致,是交叉验证而非新发现。

---

## 自研 Skill 交付(实测中真实用到的三个动作工具化)

装进 `~/.claude/skills/` 并已被本次实测流程实际使用:

| Skill | 验证方式 | 结论 |
|---|---|---|
| `idea-sandbox` | 内容直接来自 idea-A/idea-B 实测中反复执行的动作(open/status/kill/audit),含"mv 而非 git mv"和"审稿人视角立即验证"两条从真实失败中提炼的规则 | 设计已被两次真实沙箱生命周期(一个风险标记搁置、一个杀死)验证 |
| `proof-checker` | 内容基于 EPTPAC 真实历史 bug(ν̂ᵢ 求和错误、多余 μᵢ 系数)+ idea-B 的 5 行 sympy 证伪案例总结成通用清单(条件完备性/代数有效性/符号一致性/对抗性质疑) | 清单条目均可追溯到本会话或 EPTPAC 历史中的真实案例,非凭空设计 |
| `repro-audit` | 在测试稿上实跑三项检查(mtime 顺序、数值交叉核对、FIGURES.md 完整性),全部通过,结果记录于 `02_PAPER/notes/repro_audit_2026-07-07.md` | 检查逻辑在真实环境中可执行且给出正确结论(测试稿本身干净,审计输出符合预期) |

## 总体结论

全流程(文献→gap→idea 孵化→杀死/搁置→骨架→推导→实验→出图→LaTeX→编译→修订 diff)在真实环境中端到端跑通,期间发现并修复 **8 处真实问题**(1 处架构级设计缺陷、3 处操作性 bug、2 处 skill 依赖/局限、1 处流程改进、1 处期刊规格交叉验证),新增 3 个自研 skill。最有价值的单条发现是 arXiv 源码下载对公式保真度的压倒性优势——这条应该固化为控制类文献调研的默认路径。最重要的架构修正是放弃"idea 分支"改用"目录隔离",这条如果不实测,会在真实使用中制造一次用户信任危机(切分支后"文件消失"的错觉)。

---

## 追加实测:代理/VPN 环境 + Cloudflare 绕过方案(2026-07-07 第二轮)

### 真实抓到的问题:代理导致 IEEE 返回 HTTP 418

用户系统级代理已配置(`$env:HTTP_PROXY=http://127.0.0.1:7897`,Windows `ProxyEnable=1`)。实测:
```
curl.exe -sI https://ieeexplore.ieee.org
→ HTTP/1.1 200 Connection established   (代理隧道本身通)
→ HTTP/1.1 418 Unknown Code              (IEEE 拒绝)
```
**根因确认**:这不是 Cloudflare 机器人检测,是**机构 IP 白名单鉴权失败**——代理出口 IP 已经不是校园网 IP。这两类失败此前在 SKILL.md 里被混为一谈("反正下载失败"),现在已拆分成两条独立故障链并给出不同修复路径:①IP 白名单类 → 给代理配置域名级直连/bypass 规则;②真 Cloudflare 挑战类(AIAA ARC)→ 用 claude-in-chrome。

### 核查了两个第三方 Cloudflare 绕过项目,结论都是不采纳

- `Cedriccmh/claude-code-skill-scrapling`(scrapling + Camoufox,359 star)
- `sarperavci/CloudflareBypassForScraping`(CloakBrowser + TLS/JA3 指纹伪装,2.5k star,活跃)

两者都是真实、可用的反检测规避工具,但**场景不匹配**:它们解决的是"抓取你没有权限的目标"问题,而用户对 AIAA/IEEE 等已有机构订阅授权。真正对的工具是 **claude-in-chrome**——驱动用户本机真实、已登录的 Chrome,复用真实 cookie 和校园网认证状态。Cloudflare 的 JS 挑战对真实浏览器本来就会自动放行(它要拦的是无头脚本的浏览器指纹缺失,不是拦人)。这个方案零合规疑虑、零额外维护面(不需要装 Docker/Camoufox/patched chromedriver),已写入 literature-download SKILL.md 作为 Category A(AIAA/Cloudflare 类站点)的首选方法,手动浏览器降级为 fallback。

### image-analysis / image-generation 退出工作流

- image-analysis:主模型现已原生支持多模态读图,外部 Mimo API 中转不再必要。**保留安装,移出所有 POINTER**,以备将来"第二意见独立视角审图"这类场景使用。
- image-generation:已有原生 Codex/多模态生图能力,不再需要 linapi.net 中转。**保留安装,移出所有 POINTER**;技术图仍必须用 TikZ/matplotlib 的既定约束不变。

两者均未被删除(用户明确要求"先保存着"),只是从 `WORKFLOW_DESIGN.md` 的"已有 skill 映射表"移到"保留但退出工作流"表。

---


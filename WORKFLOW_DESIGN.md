# 理工科论文 Workflow 完整设计(控制/轨迹规划方向)

> 设计日期:2026-07-06。基于 EPTPAC 论文复盘 + Claude Science 设计思想 + 对 GitHub 上 auto-research 生态的深度调研。
> 核心设计原则(来自所有成功项目的共性):**质量不靠模型写得好,靠流水线里插足够多"不信任模型"的校验门。**

---

## 1. 总体架构

```
<论文项目>/
├── 00_WORKFLOW.md              # 总控指针:当前步骤、各步 status 一览表
├── 01_IDEA/                    # 第一部分:选题与 idea 孵化(含沙箱与回退机制)
└── 02_PAPER/                   # 第二部分:正式写作(仅接收"晋升"后的 idea)
```

三大机制贯穿全程:

1. **文件指针**:每步一个 `POINTER_xx.md`(frontmatter: step/status/depends_on/next),写清"做什么、核心要义、产出物 checklist、完成标记"。
2. **门禁(Gate)**:关键节点的 `status: done` 必须**人工确认**,AI 无权自标完成。门禁节点:IDEA 晋升、投稿冻结、每轮修回提交。(借鉴 AutoResearchClaw 的 gate stages)
3. **可审计产物(Auditable Artifacts)**:每张图、每个数字必须带 provenance——生成它的代码、数据、命令。(借鉴 Claude Science:"figure 不匹配其底层代码"是 reviewer agent 明确要抓的错误)

---

## 2. 01_IDEA/ 结构 —— 含沙箱与回退机制

```
01_IDEA/
├── pointers/
│   ├── POINTER_01_literature.md      # 文献调研
│   ├── POINTER_02_gap.md             # Gap 分析
│   ├── POINTER_03_incubate.md        # idea 孵化(沙箱内推演+toy实验)
│   └── POINTER_04_promote.md         # 晋升门禁(人工确认)
│
├── shared/                           # ★共享层:只放"验证过的事实",append-only
│   ├── literature/
│   │   ├── pdf/                      # 原文(literature-download)
│   │   ├── md/                       # 转换稿(literature-pdf-to-md)
│   │   ├── notes/                    # 单篇精读笔记(方法/假设/结论/自认局限)
│   │   └── refs.bib                  # 统一 BibTeX,每条带验证状态标记
│   ├── gap_analysis.md               # 方法对比矩阵(已有方法 × 维度)
│   ├── questions.md                  # 开放问题池(领域无主 idea 的问题)
│   └── facts.md                      # 领域公认事实/常用引理清单(带出处)
│
├── ideas/                            # ★沙箱层:每个 idea 候选一个独立文件夹
│   ├── idea-A_<slug>/
│   │   ├── IDEA.md                   # 一句话主张 + 预期贡献 + 当前状态
│   │   ├── novelty_check.md          # 与最近工作的差异论证(攻防记录)
│   │   ├── derivation/               # 数学推演草稿(Lyapunov/收敛性/可行性)
│   │   ├── toy_exp/                  # 快速验证性仿真(代码+图,只许放这里)
│   │   └── STATUS.md                 # 状态机记录(见 §3)
│   ├── idea-B_<slug>/ ...
│   └── graveyard/                    # ★墓地:被杀死的 idea 整体移入,不删除
│       └── idea-X_<slug>/
│           └── POST_MORTEM.md        # 死因 + 失败在哪一步 + 复活条件
│
├── decisions.md                      # 方向决策日志:每次选择/放弃,附理由和日期
└── IDEA_FINAL.md                     # 晋升产物:问题定义+创新点(≤3条)+目标期刊
```

### 防污染规则(核心)

1. **共享层 append-only、只放验证过的事实**。文献笔记、公认引理可进 `shared/`;某个 idea 的推测性解读**必须**留在自己的沙箱里。
2. **idea 的一切派生物锁死在自己的文件夹内**:推导、代码、图、乃至"如果成了要怎么写"的草稿段落。禁止提前往 `02_PAPER/` 写任何东西。
3. **一个 idea 一个 git 分支**(`idea/A-slug`),主分支只 merge 晋升存活者。文件系统沙箱防"内容污染",git 分支防"历史污染"。(对应 Claude Science 的 "fork the session at any point to compare approaches without losing previous work")

### 杀死一个 idea 的标准操作(SOP)

发现思路不行时(推导不成立/仿真证伪/novelty 被击穿),执行四步:

1. **写 POST_MORTEM.md**:死因是什么、死在哪一步(推导第几节/哪个仿真)、复活条件(如"若能证明引理 X 在饱和下仍成立则可复活")。失败原因本身是知识,防止数月后再次走进同一条死路。
2. **整个沙箱文件夹移入 `ideas/graveyard/`**,不删除。
3. **git 分支保留不删**,打 tag `killed/<slug>`。
4. **共享层审计**:检查 `shared/` 和 `decisions.md` 是否被该 idea 写入过未验证内容,有则回滚或加"已证伪"标注。

### 复活机制

墓地里的 idea 若复活条件达成,从 graveyard 移回 `ideas/`,git 分支续用,POST_MORTEM 保留在内作为历史。

---

## 3. IDEA 状态机(写入每个 idea 的 STATUS.md)

```
candidate ──→ incubating ──→ validated ──→ promoted(晋升到 02_PAPER)
    │              │              │
    └──────────────┴──────────────┴──→ killed(→ graveyard,可复活)
```

状态推进条件(每一步都是校验门):

| 转移 | 门禁条件 | 用什么工具校验 |
|---|---|---|
| candidate → incubating | novelty check 通过:与最近 3 篇工作差异是本质的 | 跨模型对抗(一个模型提,另一个专门证伪);deep-research 查有没有撞车 |
| incubating → validated | ①数学骨架成立(核心引理/定理草稿通过证伪审查);②toy 仿真支持理论预期 | proof-checker 式审查(独立上下文逐步验证放缩);toy_exp 数值对账 |
| validated → promoted | **人工门禁**:你本人确认创新点、工作量、目标期刊 | 无自动化,写入 decisions.md |
| 任意 → killed | 任一门禁失败且无修补方案 | 执行 §2 杀死 SOP |

---

## 4. 02_PAPER/ 结构(此前已定稿,摘要)

```
02_PAPER/
├── pointers/ (01_outline → 02_method → 03_experiments → 04_draft → 05_submit → 06_revision)
├── code/{python/, matlab/, results/(共享数据层), README.md}
├── figures/{src/(一图一脚本), output/, FIGURES.md}
├── manuscript/
│   ├── working/(唯一活跃 LaTeX 工程 + feedback/)
│   ├── submitted/(投稿快照 + cover_letter)
│   ├── R1/ R2/ .../(decision_letter + comments_table + response_letter
│   │                + revised_markup(latexdiff) + revised_clean + cover_letter)
│   └── CHANGELOG.md
└── notes/{symbols.md, reviewer_qa.md}
```

写作期新增三个校验门(从 EPTPAC 教训 + 调研提炼):

| 校验门 | 位置 | 内容 | 思路来源 |
|---|---|---|---|
| **证明对抗审查** | POINTER_02 完成门槛 | 独立上下文逐条验证:定理每个条件是否都被用到;每步不等式放缩是否成立;新增符号是否全文同步(EPTPAC 的 μ̂/ν̂ 教训) | ARIS `/proof-checker` + `/kill-argument` |
| **引文四状态审计** | POINTER_04/05 之间 | 每条 bib:verified / unverified / pending / error;对 Semantic Scholar/Crossref 程序化核对 | ARIS `/citation-audit`、Imbad0202 确定性校验门 |
| **复现性审计** | 投稿冻结前 | 论文里每个数字/每张图 ↔ 代码/数据对账(论文说 T_f=120s,代码是不是 120) | flonat reproducibility-auditor + Claude Science reviewer agent |

---

## 5. IDEA 生命周期模拟推演(工具 × 问题 × 对策)

以"考虑执行器动态的预设时间轨迹跟踪"为假想 idea 走一遍:

| 步骤 | 用什么工具 | 会出什么问题 | 对策(流程/工具) |
|---|---|---|---|
| 方向调研 | deep-research、literature-download(WoS) | 文献太多,精读不过来 | 三层漏斗:标题摘要初筛(AI)→ 下载转MD(skill)→ 精读笔记(人审) |
| 文献消化 | literature-pdf-to-md → notes/ | AI 幻觉引用("某某2024做过X"实际没有) | 引文只有进过 `shared/refs.bib` 且带 verified 标记的才可引用 |
| Gap 分析 | scientific-problem-selection 框架 | "没人做"可能因为"不重要" | gap_analysis.md 强制一列:"为什么重要且困难" |
| idea 提出 | claude-scholar research-ideation | 看似新颖实为换皮 | novelty 门禁:跨模型证伪 + 检索最近预印本 |
| 数学推演 | 沙箱 derivation/ | 推三页发现关键不等式不成立 | **回退点1**:执行杀死 SOP;推导失败模式记入 POST_MORTEM |
| toy 仿真 | MATLAB MCP / python;沙箱 toy_exp/ | 仿真与理论不符——分不清代码 bug 还是理论错 | "对账"步骤:先用已知成立的退化情形验证代码,再测新理论 |
| 中途证伪 | — | 已产生代码/图/草稿段落,散落各处会污染后续 | **回退点2**:一切在沙箱内,整体入 graveyard,共享层审计 |
| 晋升 | 人工门禁 | AI 过度乐观自标完成 | promoted 状态只能由人写入 decisions.md |

---

## 6. Skill 配置清单

### 已有(本机 ~/.claude/skills)
| skill | 用途 | 插入位置 |
|---|---|---|
| literature-download | WoS 检索 + 校园网 PDF 下载 + BibTeX | IDEA 文献层 |
| literature-pdf-to-md | PDF 批量转 Markdown | IDEA 文献层 |
| md2docx | Markdown 转 Word(给导师看) | 手稿协作 |
| deep-research | 多源检索+对抗验证+引用报告 | 方向调研/novelty |

### 保留但退出工作流(2026-07-07)
| skill | 状态 | 原因 |
|---|---|---|
| image-analysis | 保留安装,不进入任何 POINTER | 主模型现已原生支持多模态读图(Read 工具直接显示图片给模型),外部 Mimo API 调用不再必要;保留代码以备将来需要"第二意见"式独立视角审图场景 |
| image-generation | 保留安装,不进入任何 POINTER | 已有原生 Codex/多模态生图能力,不再需要 linapi.net 中转;技术图仍应用 TikZ/matplotlib,这条约束不变 |

### 建议安装(2026-07-06 逐个核查后的结论)

**第一梯队:直接装,无风险**
| skill/工具 | 核查结论 | 装法 |
|---|---|---|
| anthropics 官方 skills(docx/pptx/pdf/xlsx + doc-coauthoring) | 官方维护,159k star;document-skills 为 source-available(非开源)但可直接用 | `/plugin marketplace add anthropics/skills` → `/plugin install document-skills@anthropic-agent-skills` + `example-skills@...` |
| claude-scholar(**选择性安装**) | 支持 4 种装法;Windows 需 Git Bash/WSL 跑安装器,但 **plugin marketplace 方式可绕过**;hooks 为跨平台 Node.js。CS/ML 导向,但以下 skill 领域无关可直接用:research-ideation、citation-verification、paper-self-review、review-response、writing-anti-ai、latex-conference-template-organizer。**其自带 citation-verification,自研清单里的 citation-audit 可先不做** | `/plugin marketplace add Galaxy-Dawn/claude-scholar`,只启用上述 6 个;不用 Obsidian 则跳过 4 个 KB skill,ml-paper-writing/kaggle-miner 不装 |
| scipilot-figure-skill | 纯 pip 依赖(matplotlib/seaborn/pandas),跨平台无碍;8 步流程含"主动拦截不当图表"+AI 视觉自检;矢量 PDF/SVG/EPS 输出;v2.1.0 活跃 | `git clone` 到 `~/.claude/skills/` + `pip install -r requirements.txt`;装后需自补 IEEE/AIAA 期刊规格(其内置 journal specs 偏生物医学) |
| zotero-mcp(54yyyu,**仅当用 Zotero**) | Windows 兼容确认(uv/pip/pipx + 一键脚本);local mode 免 API key(需 Zotero 7 桌面版);语义检索+PDF 注释提取 | 若装 claude-scholar 则用其配套的 Galaxy-Dawn/zotero-mcp,勿装两个 |
| simulink-agentic-toolkit(MathWorks 官方) | 需 MATLAB R2023a+;经 MATLAB MCP Server 桥接;MATLAB Add-On 形式跨平台。社区扩展 simulink/skills(调试/性能分析)是补充件,后装 | 下载 .mltbx → `setupAgenticToolkit("install")` |
| **claude-in-chrome**(会话已连接的 MCP 工具) | 2026-07-07 新增结论:对付 AIAA 等 Cloudflare 网关的**首选方案**,已写入 literature-download SKILL.md。原理是驱动你本机**真实、已登录**的 Chrome(含校园网/VPN 认证状态和 cookie),Cloudflare 的 JS 挑战对真实浏览器自动通过,不存在"检测规避"问题——因为这不是抓取,是替你点击。同时天然规避了"代理出口 IP 不是校园 IP"导致的 418/403(如果按平时习惯用浏览器直连或按需切代理规则)。**结论:不需要装任何第三方 Cloudflare-bypass 库**,详见下方"评估但不采纳"。 | 已连接,ToolSearch 加载 `tabs_context_mcp,navigate,computer,find,tabs_create_mcp` 即可用 |

**评估但不采纳(2026-07-07 新增核查)**
| 候选 | 核查结论 | 为什么不用 |
|---|---|---|
| `Cedriccmh/claude-code-skill-scrapling`(基于 scrapling + StealthyFetcher/Camoufox,359 star) | 真实存在的 Claude Code skill,内置 Cloudflare/WAF 绕过("Site Pattern Library"),需 `pip install scrapling[fetchers]` + `scrapling install` 装浏览器组件;是否支持 `HTTP_PROXY` 环境变量未在文档中找到明确说明,需要额外验证 | **场景不匹配**:这类工具是为"抓取你没有权限的目标"设计的匿名规避方案。你对 AIAA/IEEE 等已有机构订阅授权,真正需要的是"用你自己已登录的浏览器点一下",而不是"伪装成不像机器人的浏览器指纹"——claude-in-chrome 更简单、更可靠、且零合规疑虑 |
| `sarperavci/CloudflareBypassForScraping`(CloakBrowser + TLS/JA3 指纹伪装,2.5k star,活跃维护) | 明确支持通过 `proxy` 参数/`x-proxy` 请求头路由代理;Docker 化跨平台 | 同上,属于反检测规避工具,解决的是不同的问题;而且引入 Docker + 独立浏览器内核会增加这套 workflow 的维护面,与"不重复造轮子、优先用已有能力"的原则相悖 |

**第二梯队:有条件/抄思路优先**
| skill/工具 | 核查发现的问题 | 处置 |
|---|---|---|
| latex-document-skill | **Windows 硬伤**:setup.sh 仅支持 apt/brew/pacman/apk,官方不支持 Windows;依赖 2-3GB。但你已有 TeX Live+latexmk 工作流,其核心增值只剩 latex_diff.sh(409 行 latexdiff 包装,支持 git 版本对比+8 种标注样式) | **不整装**。latexdiff 是 TeX Live 自带的 perl 脚本,直接在 Git Bash 用;需要时只抄 latex_diff.sh 单个脚本 |
| academic-pptx-skill(Gabberflast) | **License 为 Proprietary(非开源)**;依赖 LibreOffice+Poppler(Windows 需手动装)。设计理念极好:action titles、ghost deck test(只读标题应能看懂全部论证)、一页一图一 insight | **抄理念进自己的 PPT 指针**,安装前先读其 LICENSE.txt |
| claude-skill-academic-ppt(PHY041) | 自述 early-stage,"产出是初稿不是成品";依赖纯 Python 跨平台 OK;Gemini 可选(Mermaid 兜底);输入 LaTeX/PDF 正好匹配从 main.tex 出答辩 PPT | 答辩/组会前再装,预期管理:产出后需 15-30 分钟人工润色 |
| scientific-visualization(davila7) | 与 scipilot 功能重叠;期刊预设为 Nature/Science/Cell/PLOS,**无 IEEE/AIAA**;依赖 helper 脚本非纯 markdown | **不装**(同类 skill 装两个会导致触发冲突)。只抄其 journal_requirements.md 思路,给 scipilot 补 IEEE/AIAA 规格 |

**skill 冲突管理原则(核查中发现的新问题)**
1. **同一功能域只装一个 skill**,否则 Claude 触发时无所适从:绘图=scipilot(唯一)、PPT=官方 pptx(+自己的学术规范指针)、文档转换=官方 docx。
2. **已有 md2docx 与官方 docx skill 重叠**:约定分工——md2docx 管"给导师的快速 Word 转换",官方 docx 管复杂文档创建;或在 md2docx 描述里写明只处理 md→docx 单向转换。
3. refs.bib 唯一权威源:literature-download 生成的 BibTeX 与 zotero-mcp(若用)不得双头维护。

### 需自研(调研确认无现成轮子)
| 自研件 | 说明 | 借鉴来源 |
|---|---|---|
| **idea-sandbox skill** | 一条命令完成:新建沙箱+分支 / 杀死(POST_MORTEM 模板+移墓地+tag+共享层审计) / 复活 | Claude Science fork 语义 + AutoResearchClaw checkpoint |
| **proof-checker skill** | 控制论文定理证伪审查(条件完备性/放缩合法性/符号一致性) | ARIS /proof-checker、/kill-argument |
| ~~citation-audit skill~~ | **暂缓自研**:claude-scholar 自带 citation-verification,先用它;若其校验源不够(需 Semantic Scholar/Crossref 双源)再自研四状态版 | ARIS /citation-audit、Imbad0202 |
| **repro-audit skill** | 论文数字/图 ↔ code/results 对账清单 | flonat reproducibility-auditor、Claude Science reviewer agent |
| **指针骨架本身** | 00_WORKFLOW.md + POINTER 模板 + 门禁规则 | 本设计核心原创 |

### 领域适配说明
调研过的 auto-research 项目(ARIS、AutoResearchClaw、AI-Researcher、Sibyl)全部以 ML 实验为中心(GPU 训练/benchmark 循环),**不适合直接装**——控制论文的核心资产是定理推导而非训练曲线。故取其机制(对抗审查、门禁、知识分类、checkpoint),弃其实现。

---

## 7. Claude Science 借鉴要点(2026-06-30 发布)

1. **Auditable artifacts**:每个产物带完整 provenance(代码+环境+决策历史),"数月后仍可复现"。→ 落地为 FIGURES.md 强制字段 + code/README 对应表。
2. **Reviewer agent**:专职找"错误引用、无来源数字、图-代码不匹配"。→ 落地为三个校验门(§4)。
3. **Fork sessions**:任意点分叉比较不同方案,互不污染。→ 落地为 idea 沙箱 + git 分支(§2)。
4. **User-defined skills**:把重复流程沉淀为可复用 skill。→ 落地为四个自研 skill(§6)。
5. (其 60+ 预置技能以生物医药为主,内容层不可复用,只借架构。)

# _demo/ — 全流程压力测试留存,非模板一部分

这个目录是 2026-07-07 对整套 Temple workflow 做端到端压力测试时产生的**真实测试数据**,不是给新论文复制用的骨架内容。保留它是因为:

- `01_IDEA_ideas/` — 两个真实 idea 沙箱案例(idea-A 推导后停在"风险标记"状态;idea-B 被 5 行 sympy 代码真实证伪并走完杀死 SOP,含完整 POST_MORTEM),用于验证 idea 生命周期机制确实可行
- `01_IDEA_literature/` — 一次真实的 arXiv 论文下载 + 转换 + 精读笔记,验证文献层工作流
- `02_PAPER_code/`、`02_PAPER_figures/`、`02_PAPER_manuscript/` — 一篇端到端跑通的测试稿(代码→图→LaTeX→编译→latexdiff 修订),验证 PAPER 阶段全链路
- `gap_analysis.md`、`decisions.md`、`questions.md`、`symbols.md`、`repro_audit_*.md` — 与上述测试配套的产出物

**新建论文项目时不要复制这个目录**,只复制骨架部分:`00_WORKFLOW.md`、`01_IDEA/pointers/`、`02_PAPER/pointers/`。完整的测试结论和踩过的坑记录在仓库根目录的 `TEST_REPORT.md` 里,那份文档值得每次开新项目前过一遍。

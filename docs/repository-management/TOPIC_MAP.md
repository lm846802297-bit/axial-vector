# Axial-vector 仓库分类导航

先按**文件用途**选入口，再按**物理专题**找证据。当前研究状态见 [PROJECT_STATUS](../../PROJECT_STATUS.md)；历史版本以各目录的归档说明为准。

## 按用途找文件

| 类别 | 目录 | 用途 |
| --- | --- | --- |
| 论文源码与构建依赖 | [overleaf-source](../../overleaf-source) | Overleaf 论文源码快照；实际改稿前确认作者当前选定版本。 |
| 审稿与交付 | [审稿意见-gpt](../../审稿意见-gpt) · [deliverables](../../deliverables) · [导出](../../导出) · [附件](../../附件) | 分别保留内部执行资料、可用交付包、历史导出与附件。正式回复信及构建依赖保留在根目录原位。 |
| 研究与复现 | [research](../../research) · [results](../../results) · [计算脚本](../../计算脚本) | 优先从下方专题进入；独立运行归档与早期脚本分别定位。 |
| 历史记录 | [archive](../../archive) · [work](../../work) · [弃用](../../弃用) | 可追溯，不作为当前论文、研究结果或流程的权威入口。 |
| 自动化与仓库管理 | [.github](../../.github) · [.freebuff](../../.freebuff) · [docs](../../docs) | 包含验证流程、工具配置、项目规范和审查记录。 |

- **论文**：[Overleaf v6 源码快照](../../overleaf-source/README.md)。带署名的 v6 基线 PDF 不在当前分支。
- **回复信**：[正式回复 TeX](../../Replies_to_Referee_3_referee_facing_2026-11-04.tex) · [配套 PDF](../../Replies_to_Referee_3_referee_facing_2026-11-04.pdf) · [构建依赖与历史交付区别](../../deliverables/README.md)。
- **审稿与正文内部同步**：[审稿资料索引](../../审稿意见-gpt/README.md) · [修订任务与内部执行](../../审稿意见-gpt/当前执行/README.md)。不要把内部清单当作正式回复信。
- **查某个脚本或结果**：先从专题 README 找脚本、输入和适用边界；然后查看同专题的输出与验证记录。[早期脚本索引](../../计算脚本/README.md) 只在需要追溯时使用。
- **运行归档**：[Croon/Lai C1 10 MeV 纯矢量基准](../../results/C1-10MeV-45229265669-a1/README.md) · [运行清单](../../results/C1-10MeV-45229265669-a1/run_manifest.json) · [验证报告](../../results/C1-10MeV-45229265669-a1/validation_report.json)。纯矢量基准不是轴矢量限制。

### 常用资料的实际位置

本地旧副本与 GitHub 的目录结构可能不同。在 GitHub 上，按以下路径找已有文件，不需要把本地副本再上传一份：

- **当前回复与进度**：[正式 TeX](../../Replies_to_Referee_3_referee_facing_2026-11-04.tex)、[配套 PDF](../../Replies_to_Referee_3_referee_facing_2026-11-04.pdf)、[项目状态](../../PROJECT_STATUS.md)、[正文同步清单](../../审稿意见-gpt/当前执行/论文修改与一致性核查/2026-11-03/论文正文待同步修改清单_2026-11-03.md)。同步清单是内部工作记录，不是给审稿人的回复信。
- **审稿资料与论文基线**：[审稿原始材料说明](../../审稿意见-gpt/原始审稿材料/README.md)、[Overleaf 源码归档说明](../../overleaf-source/README.md)。带个人信息的本地稿件、投稿记录和 Windows 快捷方式不属于公开导航。
- **专题研究与计算**：[Higgs–singlet 混合](../../research/major1-higgs-scalar-mixing-20261109/README.md)、[中微子与可选 seesaw](../../research/major3-neutrino-response-optional-seesaw-20261117/README.md)、[恒星冷却](../../research/stellar-cooling-constraints-20261105/README.md)、[计算脚本索引](../../计算脚本/README.md)。
- **历史版本和工作规范**：[旧回复信](../../archive/reply-letter/versions)、[早期逐条审稿分析](../../archive/referee-analysis/2026-10)、[Higgs 旧稿、讲解与独立复核](../../archive/research/major1-higgs-scalar-mixing/2026-10)、[回复写作规范](../../审稿意见-gpt/写作规范/审稿回复写作原则.md)。归档只用于追溯，不作为当前版本。

## 按物理专题查阅

| 专题 | 入口 | 内容与边界 |
| --- | --- | --- |
| 标量扇区与 Higgs portal | [专题 README](../../research/major1-higgs-scalar-mixing-20261109/README.md) | Major 1：模型专用混合、阈值与复极点研究。 |
| 标量对撞机约束 | [专题 README](../../research/radial-scalar-collider-recast-2026-10-28/README.md) | 径向标量的直接搜索重铸；与 Higgs portal 匹配分开。 |
| 参数窗口与实验约束 | [专题 README](../../research/major2-parameter-window-20261117/README.md) | Major 2：基准、约束图参数空间与参数窗口核查。 |
| 中微子与质量机制 | [专题 README](../../research/major3-neutrino-response-optional-seesaw-20261117/README.md) | Major 3：回复专用中微子扩展与可选 seesaw；不与核心最小模型混为一谈。 |
| 诱导动能混合 | [专题 README](../../research/major4-2-kinetic-mixing-20261117/README.md) | Major 4.2：动能混合计算和交叉检查。 |
| 轴矢量超新星冷却 | [专题 README](../../research/stellar-cooling-constraints-20261105/README.md) | 固定剖面轴矢量 EFT、产生和吸收核及验证；此入口不等于最终排除曲线。 |
| 超新星文献／EFT 对照 | [专题 README](../../research/stellar-cooling-eft-literature-20261105/README.md) | 文献公式、输入假设及 EFT 对照。 |
| 超新星有限质量矢量／UV 模型 | [专题 README](../../research/stellar-cooling-original-uv-model-20261105/README.md) | 原 UV 模型研究路线；保持与纯矢量复现归档的出处区别。 |
| 超新星双 VEV 扩展 | [专题 README](../../research/stellar-cooling-two-vev-20261105/README.md) | 独立模型变体，不替代核心基准。 |
| 超新星共享资源 | [专题 README](../../research/stellar-cooling-shared-20261105/README.md) | 不同路线共用的公式、数据和技术记录。 |
| 超新星合作档案 | [专题 README](../../research/stellar-cooling-collaborator-archive-20261113/README.md) | 合作资料归档，按原记录追溯，不作为新的验收结论。 |
| VLL–Higgs–Singlet UV–EFT（RC-001） | [专题 README](../../research/rc001-vll-higgs-singlet-uv-eft/README.md) | 冻结的上游源码与结果快照；不是 Major 1 当前工作目录。 |

## 今后新增文件放哪里

- 能改变研究结论的推导、计算源码、模型输入和专题证据：放在对应的 `research/<专题>/`；不同模型或基准用不同说明。
- 有完整清单的独立计算运行：按该项目结果归档规范存放，入口放在 `results/`；不要把临时试算标作已验证运行。
- 审稿原文、逐条执行记录、正文同步清单：继续使用 `审稿意见-gpt/` 的各自子目录；正式回复的构建依赖沿用现有路径。
- 历史稿、废弃方案和旧脚本：保留原始出处和版本标记；不要混进当前交付包。
- 仓库为公开仓库。不要提交带私有邮箱、私人投稿信息或其他不准备公开的文件。

这份导航基于提交 `9f8d491` 的 Git 树编排，覆盖其 14 个顶层目录和 `research/` 的 12 个专题目录。原基线的 2,369 个文件保持原路径；此索引不代表对单项物理结果进行了重新验收。

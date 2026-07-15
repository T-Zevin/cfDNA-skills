<p align="center">
  <img src="assets/hero-ecosystem-gpt.png" alt="cfDNA Skills — 从样本到可复现的 cfDNA 结果" width="100%">
</p>

<p align="center">
  <a href="https://github.com/T-Zevin/cfDNA-skills/actions/workflows/validate.yml"><img src="https://github.com/T-Zevin/cfDNA-skills/actions/workflows/validate.yml/badge.svg" alt="Validation"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-0B7285.svg" alt="Apache-2.0 License"></a>
  <img src="https://img.shields.io/badge/AI%20Skills-8-6F42C1.svg" alt="Eight AI Skills">
  <img src="https://img.shields.io/badge/Canonical%20Routes-19-2357A6.svg" alt="19 canonical routes">
  <a href="literature/README.md"><img src="https://img.shields.io/badge/Literature%20Atlas-76%20reviewed-167D8D.svg" alt="76 reviewed literature records"></a>
</p>

<p align="center">
  <strong>面向 cfDNA 研究的应用型 AI Skill 生态。</strong><br>
  从问题、样本、数据或论文出发，得到明确的研究路线、可执行方案或可审计复现。
</p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="#一个入口八个-skill">Skills</a> ·
  <a href="#19-条标准路线">Routes</a> ·
  <a href="#evidence-atlas">Evidence Atlas</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="CONTRIBUTING.md">参与共建</a>
</p>

---

## 一个入口，八个 Skill

多数用户只需要调用 **`$cfdna-discovery`**。它会主动了解研究目的、样本和数据状态、先验信息与资源约束，判断就绪程度，然后把任务交给最合适的领域 Skill。

| 定位 | Skill | 核心产出 |
|---|---|---|
| 总入口 | [`cfdna-discovery`](skills/cfdna-discovery/SKILL.md) | 选择一条可靠路线，生成 **Discovery Brief** |
| 复现引擎 | [`cfdna-replay`](skills/cfdna-replay/SKILL.md) | 重建论文或经典方法，生成 **Replay Report** |
| 肿瘤早筛 | [`cfdna-cancer-screening`](skills/cfdna-cancer-screening/SKILL.md) | 设计早筛、多癌种检测和结节分诊流程 |
| 肿瘤特征分析 | [`cfdna-cancer-profiling`](skills/cfdna-cancer-profiling/SKILL.md) | 设计突变、CNV、甲基化与肿瘤分数流程 |
| 肿瘤纵向监测 | [`cfdna-cancer-monitoring`](skills/cfdna-cancer-monitoring/SKILL.md) | 设计 MRD、复发、疗效和耐药监测流程 |
| 器官移植 | [`cfdna-transplant`](skills/cfdna-transplant/SKILL.md) | 设计供体来源 cfDNA 与移植物损伤流程 |
| 产前研究 | [`cfdna-prenatal`](skills/cfdna-prenatal/SKILL.md) | 设计胎儿浓度、非整倍体与单基因病研究流程 |
| 组织与细胞来源 | [`cfdna-tissue-origin`](skills/cfdna-tissue-origin/SKILL.md) | 设计组织溯源、核小体、cfChIP 与器官损伤流程 |

```mermaid
flowchart LR
    U["问题 · 样本 · 数据 · 论文"] --> D["cfDNA Discovery"]
    D --> S["肿瘤早筛"]
    D --> P["肿瘤特征分析"]
    D --> M["肿瘤监测"]
    D --> T["器官移植"]
    D --> N["产前研究"]
    D --> O["组织来源"]
    R["cfDNA Replay"] <--> D
    A[("Evidence Atlas")] --> D
    A --> R
    A --> S
    A --> P
    A --> M
    A --> T
    A --> N
    A --> O
```

## 统一工作方式

每个领域 Skill 都支持三种入口：

- **Plan**：实验前完成采血、处理、检测、测序、生信和验证设计。
- **Run**：已有样本或数据，检查后形成可执行分析方案。
- **Replay**：先在公开数据或本地数据上复现经典方法，再进入新研究。

整个系统形成三类标准成果：

1. **Discovery Brief**：路线选择、关键假设、就绪关卡和精确交接指令。
2. **cfDNA Execution Pack**：从样本到结果的 protocol、pipeline、检查点、验证设计和交付物。
3. **Replay Report**：论文到实现的重建、检查点阶梯、等价性评估与结果记录。

## 19 条标准路线

公开层只有 8 个 Skill，具体玩法沉淀在内部 Route Pack。首版覆盖：

| 领域 | 标准路线 |
|---|---|
| 肿瘤早筛 | 低深度 WGS 片段组学、甲基化早筛、多模态早筛 |
| 肿瘤特征分析 | 靶向突变、全基因组 CNV/肿瘤分数、甲基化分型 |
| 肿瘤监测 | tumor-informed MRD、tumor-naive 监测、连续疗效/耐药监测 |
| 器官移植 | 肾、心、肺、肝移植 donor-derived cfDNA |
| 产前研究 | 非整倍体、胎儿浓度、单基因病产前研究 |
| 组织来源 | 核小体/WPS、甲基化去卷积、cfChIP/细胞状态推断 |

路线目录位于 [`skills/_shared/routes/catalog.json`](skills/_shared/routes/catalog.json)，可直接检索：

```bash
python skills/_shared/scripts/query_routes.py --text "early detection"
python skills/_shared/scripts/query_routes.py --skill cfdna-cancer-monitoring
python skills/_shared/scripts/query_routes.py --assay low-pass-wgs --format json
```

## 快速开始

```bash
git clone https://github.com/T-Zevin/cfDNA-skills.git
cd cfDNA-skills
bash scripts/install-codex-skills.sh
```

从总入口开始：

```text
使用 $cfdna-discovery。我有50例肝癌、50例健康人和5× paired-end血浆WGS。
请为我选择最合适的研究路线，并告诉我下一步需要补充的信息、分析、对照和验证。
```

也可以直接调用领域 Skill：

```text
使用 $cfdna-cancer-monitoring，设计一套 tumor-informed 的纵向 MRD 研究。
```

```text
使用 $cfdna-replay，复现这篇论文的 WPS 和末端基序分析，
明确输入、参数、检查点、预期输出和等价性验证。
```

检查本地安装是否与仓库一致：

```bash
bash scripts/install-codex-skills.sh --check
```

## Evidence Atlas

共享 [`Evidence Atlas`](skills/_shared/atlas) 把路线与方法、数据集、兼容性规则和原始文献连接起来。公开的 [cfDNA Literature Atlas](literature/README.md) 已收录 **1997–2025 年 76 篇审核文献**。

| 使用方式 | 打开 |
|---|---|
| GitHub 阅读地图 | [Markdown 索引](literature/cfdna-literature-index.md) |
| 可筛选研究表格 | [Excel 工作簿](literature/cfdna-literature-index.xlsx) |
| R/Python/数据库输入 | [TSV 索引](literature/cfdna-literature-index.tsv) |
| 文献管理器 | [BibTeX](literature/references.bib) |
| Agent 知识源 | [JSONL 注册表](skills/_shared/atlas/literature.jsonl) |

## 可运行工具

```bash
# 审查样本表和队列结构
python skills/cfdna-discovery/scripts/audit_manifest.py sample_manifest.csv

# 检查 BAM/CRAM 完整性和比对信息
python skills/cfdna-discovery/scripts/inspect_alignment.py sample.bam

# 清点论文代码、环境、许可和校验值
python skills/cfdna-replay/scripts/inventory_repository.py paper-code --format markdown

# 把结构化成果渲染成 GitHub 可直接阅读的 Markdown
python skills/_shared/scripts/render_artifact.py input.json output.md
```

## 示例成果

| 成果 | 场景 | 查看 |
|---|---|---|
| Discovery Brief | 50例肝癌、50例健康、5× WGS | [Markdown](examples/outputs/discovery-brief.md) · [JSON](examples/inputs/discovery-hcc.json) |
| cfDNA Execution Pack | 片段组学早筛路线 | [Markdown](examples/outputs/screening-execution-pack.md) · [JSON](examples/inputs/screening-fragmentomics.json) |
| Replay Report | WPS 与末端基序复现 | [Markdown](examples/outputs/replay-report.md) · [JSON](examples/inputs/replay-wps.json) |

## 仓库结构

| 目录 | 用途 |
|---|---|
| [`skills/`](skills) | 8 个公开 Skill，以及共享路线、证据、Schema 和工具层 |
| [`literature/`](literature) | 面向人和机器的 cfDNA 文献索引 |
| [`examples/`](examples) | 三类标准成果示例 |
| [`evals/`](evals) | 路线选择与领域判断评测案例 |
| [`docs/`](docs) | 设计原则、Atlas 字段与路线图 |
| [`scripts/`](scripts) | 安装、校验与导出工具 |
| [`tests/`](tests) | 确定性测试与测试数据 |

## 二创与共建

欢迎加入新的 Route Pack、论文复现检查点、基准案例、文献、公共数据、工作流适配器、翻译或垂直衍生 Skill。详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 质量验证

```bash
python scripts/validate_repo.py
python -m unittest discover -s tests -v
```

## 引用

如果 cfDNA Skills 支持了你的研究，请同时引用本仓库和实际使用的原始方法、软件与数据集。引用信息见 [`CITATION.cff`](CITATION.cff)。

## License

cfDNA Skills 采用 **[Apache License 2.0](LICENSE)**，可按许可条款使用、修改、分发，并开发学术或商业衍生作品。

---

<p align="center">
  Initiated by <strong>T-Zevin</strong> · Built for the cfDNA research community
</p>

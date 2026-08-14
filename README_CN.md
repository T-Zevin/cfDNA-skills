<p align="center">
  <img src="assets/hero-ecosystem-gpt.png" alt="cfDNA Skills — 从样本到可复现的 cfDNA 结果" width="100%">
</p>

<p align="center">
  <a href="https://github.com/T-Zevin/cfDNA-skills/actions/workflows/validate.yml"><img src="https://github.com/T-Zevin/cfDNA-skills/actions/workflows/validate.yml/badge.svg" alt="Validation"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-0B7285.svg" alt="Apache-2.0 License"></a>
  <img src="https://img.shields.io/badge/AI%20Skills-8-6F42C1.svg" alt="Eight AI Skills">
  <img src="https://img.shields.io/badge/Canonical%20Routes-19-2357A6.svg" alt="19 canonical routes">
  <img src="https://img.shields.io/badge/Workflow%20Archetypes-8-0F766E.svg" alt="Eight workflow archetypes">
  <img src="https://img.shields.io/badge/Executable%20Route-FASTQ%20QC-D97706.svg" alt="Executable FASTQ QC Route Pack">
  <a href="literature/README.md"><img src="https://img.shields.io/badge/Literature%20Atlas-76%20reviewed-167D8D.svg" alt="76 reviewed literature records"></a>
</p>

<p align="center">
  <strong>面向 cfDNA 研究的应用型 AI Skill 生态。</strong><br>
  Ask → Design → Protocol → Run → Report，从想法、样本、FASTQ/BAM、特征表、公开数据或论文进入。
</p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="#一个入口八个-skill">Skills</a> ·
  <a href="#19-条标准路线">Routes</a> ·
  <a href="#cfdna-flow">cfDNA Flow</a> ·
  <a href="#cfdna-bench">cfDNA Bench</a> ·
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

用户直接从自己现有的材料进入：

- 只有研究想法；
- 已有全血、血浆、cfDNA 或文库；
- 已有 paired FASTQ；
- 已有 BAM/CRAM；
- 已有特征表；
- 从公开数据开始；
- 从论文或方法复现开始。

选定路线后，按自由度逐层下降的三部分推进：

1. **研究设计**：临床问题、目标人群、对照、时间点、批次和验证队列，可根据用户资源灵活设计。
2. **Protocol Profile**：固定采血、血浆处理、提取、建库、测序和允许的偏差。
3. **可执行 workflow**：固定输入、软件版本、参考文件、命令、检查点、图表、论文文字和运行记录。

Agent 负责沟通与路线选择，Route Pack 负责把实验和分析稳定下来。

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

19 条路线复用 8 类工作流骨架：片段组 WGS、靶向突变、甲基化、混合比例、单倍型、CNV/染色体剂量、富集测序、多模态纵向分析。这样可以形成完整生态，又不需要复制 19 套 pipeline。路线与运行映射分别见 [`catalog.json`](skills/_shared/routes/catalog.json) 和 [`runtime-map.json`](skills/_shared/routes/runtime-map.json)。

```bash
python skills/_shared/scripts/query_routes.py --text "early detection"
python skills/_shared/scripts/query_routes.py --skill cfdna-cancer-monitoring
python skills/_shared/scripts/query_routes.py --assay low-pass-wgs --format json
python skills/_shared/scripts/run_route.py list
```

## cfDNA Flow

`screening-fragmentomics-wgs` 是第一条达到 `executable-smoke` 的 Route Pack，也是后续路线的标准样板。其依赖无关的 FASTQ 原始质控已在 CI 中测试；完整 Nextflow 特征流程仍需通过锁定参考包的预检和参考数据检查点后，才能标记为完整参考复现。它已经包含：

- 研究设计问答与 sample manifest；
- 以 Cristiano 等 2019 年研究为锚点的血浆 cfDNA WGS Protocol Profile；
- 已通过测试的 paired-FASTQ 原始质控；
- fastp、BWA-MEM2、samtools/mosdepth、FinaleToolkit 片段长度、DELFI、末端基序、可选 WPS 和 MultiQC 的 Nextflow 定义；
- QC 表格、SVG 图、Markdown 报告、Methods、Results 和输入 SHA-256 记录。

直接运行仓库自带的小型测试：

```bash
python skills/_shared/scripts/run_route.py run screening-fragmentomics-wgs \
  --stage raw-qc \
  --manifest skills/_shared/routes/packs/screening-fragmentomics-wgs/test/manifest.csv \
  --outdir results/fragmentomics-smoke
```

查看路线或检查自己的 sample manifest：

```bash
python skills/_shared/scripts/run_route.py describe screening-fragmentomics-wgs
python skills/_shared/scripts/run_route.py preflight screening-fragmentomics-wgs \
  --stage raw-qc --manifest /path/sample-manifest.csv
```

每一层都标注成熟度：`specified`、`protocol-locked`、`executable-smoke`、`validated-reference`。社区可以直接把某条路线从“已定义”推进到“完整参考复现”。

`profiling-targeted-mutation` 现已提供版本化的 UMI 靶向 cfDNA Route Pack：它锁定 Panel、UMI、WBC/CHIP 和 PoN 的研究设计契约，并开放同一原始 FASTQ 质控入口；共识序列、低频变异检测和注释仍明确标记为需要依据文库结构完成实现和参考检查点验证的阶段。

## cfDNA Bench

[`cfDNA Bench`](benchmarks/README.md) 为 19 条路线各准备了一个标准场景，覆盖想法、真实样本、FASTQ、BAM/CRAM、特征表、公开数据和论文复现。评测在完全相同模型和工具条件下比较：

1. 不安装 cfDNA Skills 的通用 AI；
2. 安装 Skills 与 Evidence Atlas 的同一 AI；
3. 再加入可执行 Route Pack 的同一 AI。

100 分盲评量表覆盖路线选择、研究设计、protocol 忠实度、数据就绪度、pipeline 具体性、执行成功、科学一致性和结果可追溯性。完整方案见 [benchmark protocol](docs/benchmark-protocol.md)。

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

# 列出、查看、预检或运行版本化 Route Pack
python skills/_shared/scripts/run_route.py list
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
| [`benchmarks/`](benchmarks) | 通用 AI、Skills 与可执行 Route Pack 的配对评测 |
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

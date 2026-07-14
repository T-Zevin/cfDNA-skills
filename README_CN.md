<p align="center">
  <img src="assets/hero-gpt.png" alt="cfDNA Skills — Research, Reproduce, Inspect" width="100%">
</p>

<p align="center">
  <a href="https://github.com/T-Zevin/cfDNA-skills/actions/workflows/validate.yml"><img src="https://github.com/T-Zevin/cfDNA-skills/actions/workflows/validate.yml/badge.svg" alt="Validation"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-0B7285.svg" alt="Apache-2.0 License"></a>
  <img src="https://img.shields.io/badge/AI%20Skills-3-6F42C1.svg" alt="Three AI Skills">
  <a href="literature/README.md"><img src="https://img.shields.io/badge/Literature%20Atlas-76%20reviewed-167D8D.svg" alt="76 reviewed literature records"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="Pull requests welcome"></a>
</p>

<p align="center">
  <strong>面向 cfDNA 研究的 AI Skills 与精选证据图谱。</strong><br>
  在一套可扩展系统中完成研究设计、论文方法重建和数据可分析性评估。
</p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="#三大-skill">Skills</a> ·
  <a href="#文献图谱">文献图谱</a> ·
  <a href="#evidence-atlas">Evidence Atlas</a> ·
  <a href="#成果示例">成果示例</a> ·
  <a href="CONTRIBUTING.md">参与共建</a>
</p>

---

## 三大 Skill

| | Skill | 核心能力 | 招牌成果 |
|---|---|---|---|
| 🧭 | [`cfdna-research`](skills/cfdna-research/SKILL.md) | 研究设计、方法优先级、公共数据复用、预算规划和验证体系 | **cfDNA Research Passport** |
| 🔁 | [`cfdna-reproduce`](skills/cfdna-reproduce/SKILL.md) | 从论文、补充材料、数据记录和代码仓库重建实验与计算方法 | **Reproducibility Passport** |
| 🔍 | [`cfdna-inspect`](skills/cfdna-inspect/SKILL.md) | 审查样本表、FASTQ/BAM/CRAM 元数据、批次结构和分析兼容性 | **Data Readiness Certificate** |

三者组成一个连续的研究系统：

```mermaid
flowchart LR
    Q[研究问题] --> R[cfDNA Research]
    P[论文或方案] --> X[cfDNA Reproduce]
    D[数据与元数据] --> I[cfDNA Inspect]
    A[(Evidence Atlas)] --> R
    A --> X
    A --> I
    X --> R
    I --> R
    R --> O[可决策的研究方案]
```

## 为什么选择 cfDNA Skills

- **领域原生能力**：覆盖片段组学、核小体足迹、末端基序、甲基化、CNV、肿瘤分数、突变、MRD、组织溯源、早筛、监测、产前和移植研究。
- **结构化科研成果**：每项任务都沉淀为可审阅、可分享、可版本化和可渲染的 Passport 或 Certificate。
- **证据溯源体系**：研究建议可连接到原始论文、官方仓库、软件版本、数据入口和核对日期。
- **兼容性判断引擎**：将方法与实验设计、文件类型、片段可观测性、参考资源、队列结构和研究目标进行匹配。
- **可重复检查工具**：样本表、比对文件头、论文代码仓库、数据索引和结构化成果均可自动校验。
- **面向二创设计**：可以继续加入疾病专属知识、数据集、质控规则、工作流适配器和新的 cfDNA Skill。

## 快速开始

### Codex

```bash
git clone https://github.com/T-Zevin/cfDNA-skills.git
cd cfDNA-skills
bash scripts/install-codex-skills.sh
```

安装后可直接调用：

```text
使用 $cfdna-research，为“50例肝癌、50例健康、5× paired-end WGS”
生成 cfDNA Research Passport。
```

```text
使用 $cfdna-reproduce，重建这篇论文的 WPS 和末端基序分析，
给出方法定义、依赖关系、中间结果和验收标准。
```

```text
使用 $cfdna-inspect，审查这个 BAM 与 sample_manifest.csv，
并生成适用于 DELFI 类片段组学的 Data Readiness Certificate。
```

检查本地 Skill 是否与仓库一致：

```bash
bash scripts/install-codex-skills.sh --check
```

### 其他支持 Skill 的 Agent

将 `skills/_shared` 和全部 `skills/cfdna-*` 目录保持同级安装。三个 Skill 将共享同一套证据政策、术语、Atlas、结构化 Schema 和确定性工具。

## 仓库结构

| 目录 | 用途 |
|---|---|
| [`skills/`](skills) | 三大 Skill，以及共享证据、Schema 与工具 |
| [`literature/`](literature) | Markdown、Excel、TSV、BibTeX 与机器可读文献索引 |
| [`examples/`](examples) | 三类招牌成果的可直接查看示例 |
| [`evals/`](evals) | 三大 Skill 的行为评测用例 |
| [`docs/`](docs) | 设计原则、Atlas 字段与路线图 |
| [`scripts/`](scripts) | 安装、校验与导出脚本 |
| [`tests/`](tests) | 确定性测试与测试数据 |

## 三类招牌成果

### cfDNA Research Passport

一份紧凑的研究档案，整合研究目标、现有证据、可行性边界、方法优先级、可复用数据集、验证体系、风险控制和下一步行动。

### Reproducibility Passport

一套论文到可执行方案的重建记录，包含工件清单、依赖链、参数地图、实现等价性、最小复现、完整复现和验收标准。

### Data Readiness Certificate

一份面向具体分析的数据就绪记录，包含文件与元数据发现、兼容性判断、队列结构、技术要求和放行条件。

## 文献图谱

[cfDNA Literature Atlas](literature/README.md) 把领域核心文献变成可直接复用的知识层：首版收录 **1997–2025 年的 76 篇已审核文献**，覆盖奠基研究、方法、独立验证、基准评测、资源、指南和综述。

| 使用方式 | 打开 |
|---|---|
| GitHub 阅读地图 | [Markdown 索引](literature/cfdna-literature-index.md) |
| 可筛选研究表格 | [Excel 工作簿](literature/cfdna-literature-index.xlsx) |
| R/Python/数据库导入 | [TSV 索引](literature/cfdna-literature-index.tsv) |
| 文献管理器导入 | [BibTeX](literature/references.bib) |
| Agent 知识源 | [JSONL 注册表](skills/_shared/atlas/literature.jsonl) |

每条记录均连接论文的角色、主题、应用、检测技术、DOI、PubMed，并在可用时提供官方代码与数据入口。

## Evidence Atlas

共享的 [`Evidence Atlas`](skills/_shared/atlas) 是 cfDNA Skills 的知识底座，包含：

- 方法记录：信号类型、输入、输出、实现、许可、运行要求与质量要点；
- 数据集记录：队列、检测类型、登录号、获取方式、复用场景和原始链接；
- 文献记录：连接奠基证据、方法、验证、基准评测、资源、代码与数据；
- 兼容性规则：把研究问题与所需数据、元数据和技术条件连接起来；
- 结构化 Schema、证据等级和统一决策术语。

本地检索：

```bash
python skills/_shared/scripts/query_atlas.py methods --text fragment --input-format bam
python skills/_shared/scripts/query_atlas.py datasets --disease cancer
python skills/_shared/scripts/query_atlas.py literature --topic methylation --role method
python skills/_shared/scripts/validate_atlas.py
```

新增文献、方法、数据集或兼容性规则时，可参考 [Atlas 字段与审核指南](docs/atlas-schema.md)。

## 可运行工具

```bash
# 审查重复样本、参与者划分、批次结构、组间平衡和元数据
python skills/cfdna-inspect/scripts/audit_manifest.py sample_manifest.csv

# 使用 samtools 检查 BAM/CRAM 完整性和比对元数据
python skills/cfdna-inspect/scripts/inspect_alignment.py sample.bam

# 清点论文代码、分析环境、许可和 SHA-256 校验值
python skills/cfdna-reproduce/scripts/inventory_repository.py paper-code --format markdown

# 将结构化 Passport 或 Certificate 渲染为独立 HTML
python skills/_shared/scripts/render_artifact.py input.json output.html
```

## 成果示例

| 成果 | 场景 | 查看 |
|---|---|---|
| Research Passport | 50例肝癌、50例健康、5× WGS | [HTML](examples/outputs/research-passport.html) · [JSON](examples/inputs/research-hcc.json) |
| Reproducibility Passport | WPS 与末端基序方法重建 | [HTML](examples/outputs/reproducibility-passport.html) · [JSON](examples/inputs/reproduce-wps.json) |
| Data Readiness Certificate | BAM 片段组学可分析性 | [HTML](examples/outputs/data-readiness-certificate.html) · [JSON](examples/inputs/inspect-bam.json) |

## 二创与共建

你可以在此基础上：

- 向 Evidence Atlas 增加高价值文献、方法和公共数据集；
- 制作特定癌种、检测技术或工作流的衍生 Skill；
- 贡献公开评测案例和不同实现之间的一致性比较；
- 将结构化成果接入 Nextflow、Snakemake、WDL、报告系统或网页应用；
- 为不同语言和科研社区制作本地化版本。

可以从 [CONTRIBUTING.md](CONTRIBUTING.md)、[设计原则](docs/design-principles.md)和[路线图](docs/roadmap.md)开始。

## 质量与测试

仓库内置 Skill 格式校验、Atlas 校验、确定性单元测试、行为评测、本地安装检查和 GitHub Actions 持续集成。

```bash
python scripts/validate_repo.py
python -m unittest discover -s tests -v
```

## 引用

如果 cfDNA Skills 支持了你的研究，请同时引用本仓库及分析中实际使用的原始方法、软件与数据集。引用信息见 [`CITATION.cff`](CITATION.cff)。

## License

cfDNA Skills 采用 **[Apache License 2.0](LICENSE)**。你可以在许可条款下自由使用、修改、分发，并开发学术或商业衍生作品。

Evidence Atlas 为原始项目和数据仓库保留直接链接，让引用、软件许可与数据获取条件能够随研究流程一同传递。

---

<p align="center">
  由 <strong>T-Zevin</strong> 发起 · 为 cfDNA 研究社区而建
</p>

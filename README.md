<p align="center">
  <img src="assets/hero.svg" alt="cfDNA Skills" width="100%">
</p>

<p align="center">
  <strong>把 cfDNA 文献、方法、数据与研究判断，变成可审计的 AI Skill。</strong><br>
  <a href="README_EN.md">English</a> · <a href="docs/design-principles.md">设计原则</a> · <a href="CONTRIBUTING.md">参与共建</a>
</p>

> **当前版本：0.1.0-alpha。** 首发版用于公开试用和共建，不替代原始论文、软件文档、统计审查或临床判断。

## 它不只是“cfDNA 工具列表”

cfDNA Skills 的目标不是让 AI 罗列几十种方法，而是回答三个更难、也更有价值的问题：

1. **这项研究在现有样本、数据和预算下，哪些结论真正成立？**
2. **一篇论文的方法能否被等价复现，缺失的定义和工件是什么？**
3. **手里的 BAM、CRAM、FASTQ 或样本表，究竟能不能支持目标分析？**

所有输出都区分 **Verified / Inferred / Assumed / Unknown**，并把分析判定为 **Supported / Conditional / Exploratory / Unsupported**。未知信息不会被 AI 自动补齐。

## 三大 Skill

| Skill | 解决的问题 | 招牌成果 |
|---|---|---|
| [`cfdna-research`](skills/cfdna-research/SKILL.md) | 研究设计、方法优先级、公共数据复用、预算与验证路线、风险审查 | **cfDNA Research Passport** |
| [`cfdna-reproduce`](skills/cfdna-reproduce/SKILL.md) | 从论文、补充材料和代码仓库重建可执行协议，判断实现等价性 | **Reproducibility Passport** |
| [`cfdna-inspect`](skills/cfdna-inspect/SKILL.md) | 样本表、BAM/CRAM/FASTQ 的可分析性、元数据缺口、泄漏与混杂 | **Data Readiness Certificate** |

三者共享一套可版本化的 **Evidence Atlas**：方法索引、数据集索引、兼容性规则、证据政策和统一术语。首批条目只是经过人工核对的种子集合，不宣称“收录全部”。

## 30 秒开始

### Codex

```bash
git clone https://github.com/T-Zevin/cfDNA-skills.git
cd cfDNA-skills
bash scripts/install-codex-skills.sh
```

重新打开 Codex 后，可以直接使用：

```text
用 $cfdna-research 为“50例肝癌、50例健康、5× paired-end WGS”生成 Research Passport。
```

```text
用 $cfdna-reproduce 重建这篇论文的 WPS 与末端基序分析，区分原文定义、代码实现和推断步骤。
```

```text
用 $cfdna-inspect 审查这个 BAM 和 sample_manifest.csv，输出 Data Readiness Certificate。
```

检查本地安装是否与仓库一致：

```bash
bash scripts/install-codex-skills.sh --check
```

### Claude Code 与其他支持 `SKILL.md` 的 Agent

将 `skills/cfdna-*` 与 `skills/_shared` 一起复制到对应的 skills 目录；必须保留这四个目录的同级关系。不同 Agent 对 Skill 元数据和工具权限的支持程度不同，首次使用时应先运行仓库校验，并明确允许它读取论文、代码或本地数据。

## 可运行的确定性工具

AI 负责综合判断，脚本负责可重复检查：

```bash
# 检索方法与数据集
python skills/_shared/scripts/query_atlas.py methods --text fragment --input-format bam
python skills/_shared/scripts/query_atlas.py datasets --disease cancer

# 审查样本表中的重复、批次混杂、参与者泄漏与元数据缺口
python skills/cfdna-inspect/scripts/audit_manifest.py sample_manifest.csv

# 检查 BAM/CRAM；需要 samtools
python skills/cfdna-inspect/scripts/inspect_alignment.py sample.bam

# 为论文代码仓库生成文件、环境、许可和 SHA-256 清单
python skills/cfdna-reproduce/scripts/inventory_repository.py paper-code --format markdown
```

三种成果都采用结构化 JSON 合同，并可渲染为独立 HTML。可直接查看仓库内的示例：

- [Research Passport 示例](examples/outputs/research-passport.html)
- [Reproducibility Passport 示例](examples/outputs/reproducibility-passport.html)
- [Data Readiness Certificate 示例](examples/outputs/data-readiness-certificate.html)

## Evidence Atlas

Atlas 位于 [`skills/_shared/atlas`](skills/_shared/atlas)，条目保留原始论文、官方代码或数据仓库链接，并记录核对日期、许可、输入要求和主要风险。字段约定与新增流程见 [Atlas schema](docs/atlas-schema.md)。

```bash
python skills/_shared/scripts/validate_atlas.py
```

欢迎贡献新的方法、队列、公共数据集和兼容性规则。新增条目必须可追溯到一手来源；搜索摘要和二手博客不能作为唯一依据。

## 设计边界

- 不把“能运行”写成“科学上可用”。
- 不把病例-对照区分能力写成筛查或临床效用。
- 不静默猜测参考基因组、建库方式、片段边界、软件版本或参数。
- 不复制第三方代码或受限数据；只记录来源与原始许可。
- 不为患者提供个体诊断或治疗建议。

完整原则见 [docs/design-principles.md](docs/design-principles.md)，路线图见 [docs/roadmap.md](docs/roadmap.md)。

## 二创与共建

我们鼓励实验室、平台和开发者：

- Fork 后加入自己的 cfDNA 方法、队列和质控规则；
- 为特定疾病、测序方案或分析平台制作衍生 Skill；
- 提交失败案例、复现差异和跨工具一致性测试；
- 在保留来源和许可的前提下，把 Passport 接入网页、报告或工作流。

参见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 引用、作者与许可

项目发起人：**T-Zevin**。引用信息见 [CITATION.cff](CITATION.cff)。

本仓库原创内容采用 [Apache License 2.0](LICENSE)。Atlas 中索引的第三方软件、论文和数据仍遵循其各自许可与数据使用条款；使用任何方法时，也应引用其原始论文和实现。

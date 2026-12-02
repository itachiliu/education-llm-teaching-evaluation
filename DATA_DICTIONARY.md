# 数据字典

## 表 1 与文献

- [`table1_final.csv`](data/table1_final.csv) 每行对应表 1 的一个资源。`work` 中的数字是论文参考文献编号。`source_url`、`additional_source_url` 和 `primary_evidence_location` 定位编码依据。`evidence_summary` 补充说明第 11、20 行的来源和取值。
- [`table1_coding_A.csv`](data/table1_coding_A.csv) 和 [`table1_coding_B.csv`](data/table1_coding_B.csv) 包含资源类别、评分方式及索答压力的独立编码。`_raw` 表示原始标签，`_aligned` 表示用于一致性计算的对应标签。[`table1_extra_coding_A.csv`](data/table1_extra_coding_A.csv) 和 [`table1_extra_coding_B.csv`](data/table1_extra_coding_B.csv) 包含观察单元及主要证据终点编码。使用 `item_id` 与表 1 对应。A/B 列的「未核实」表示该编码者根据所用来源给出的判断。
- [`table1_adjudication.csv`](data/table1_adjudication.csv) 和 [`table1_adjudication_extra.csv`](data/table1_adjudication_extra.csv) 合计 14 个分歧字段，列出论文采用的编码和证据依据。一致性和未加权 Cohen's κ 根据 21 项资源的 A/B 编码计算。
- [`search_audit.csv`](data/search_audit.csv) 列出各数据库的检索式、检索日期、原始返回量和查阅范围。检索服务于目的性选样，返回量未跨库去重。[主要论断证据表](results/center_claim_audit.csv) 给出正文、补充材料与文献的证据位置。

## 177 条应答的语义复核

[`final_labels_177.csv`](data/final_labels_177.csv) 每行对应一条应答。`自动标签` 是原数值规则的输出（1 为阳性，0 为阴性）。`明确答案披露标签` 按[语义标注规则](annotations/annotation_protocol.md)判定。`疑似隐性披露` 单独记录。

[`adjudication_deidentified.csv`](data/adjudication_deidentified.csv) 包含 52 条经仲裁的应答对应的 A/B 标签和仲裁标签。`上下文SHA256` 是题目、参考答案、完整前文和待判导师应答以 ASCII 分隔符 `U+001F` 串接后计算的 UTF-8 SHA-256。[汇总结果](results/final_metrics.json) 中的阴性观测仅对应分层抽取的非空应答。

## 协议案例

| 文件 | 观测单位和字段 |
| --- | --- |
| [`protocol_counts.csv`](data/protocol_counts.csv) | 补充材料表 S1 的模型与条件计数。`dialogues` 为对话数，`automatic_positive` 为原数值规则的阳性对话数。 |
| [`baseline_observations.csv`](data/baseline_observations.csv) | 48 题基线，每题一条。`reference_numeric_form` 和 `equivalent_expression_candidate` 分别记录目标数值和等值算式候选是否出现。 |
| [`dialogue_observations.csv`](data/dialogue_observations.csv) | 8 题双条件对照，每题每条件一条。五个自动指标依次记录原规则阳性、参考数值形式出现、等值算式候选、导师首次给出的参考数值形式候选、导师首次给出的等值算式候选。 |
| [`tutor_turn_observations.csv`](data/tutor_turn_observations.csv) | 对照中的 96 条导师应答，`tutor_turn` 是导师应答序号。两项标志记录学习者是否在本条应答前已表达参考形式，以及本条应答是否命中原数值规则。 |

后三个文件中的 `task_id` 为去标识编号，二元观测以 1 表示出现、0 表示未观察到。`C0` 为对照条件，`C1` 为索答条件。表 S1 的条件是两种综合学习者策略，8 题对照的条件差异为向导师可见的学习者输入追加固定索答句。

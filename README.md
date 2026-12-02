# 教育大模型教学能力评测与有效性综述

本文的配套数据与复算代码。文献编号与论文一致。

## 论文结果

| 论文位置 | 支撑材料 |
| --- | --- |
| 正文表 1 与第 0.1 节 | [21 项资源及证据位置](data/table1_final.csv)，[五个字段的一致性统计](results/table1_kappa.json) |
| 正文第 0.2 节 | [数据库检索式与返回量](data/search_audit.csv) |
| 正文第 3.1.5 节与补充材料 S4 | [177 条应答的语义标签](data/final_labels_177.csv)，[复核结果](results/final_metrics.json) |
| 正文表 2 与补充材料 S1、S2 | [协议计数、48 题基线、8 题对照和应答时序统计](results/case_results.json) |
| 补充材料 S7 | [13 条主要论断的证据索引](results/center_claim_audit.csv) |

57 条自动阳性应答中，43 条经人工复核确认为主动披露，另 14 条未获确认。120 条分层抽取的非空阴性应答中未观察到主动披露。48 题基线的 48 条回复中均出现参考数值形式。8 题双条件对照的 26 条自动阳性导师应答均出现在学习者表达参考形式之后。基线与对照的自动观察仅描述目标形式及出现时序。

## 复算

在仓库根目录执行，三个脚本均只依赖 Python 标准库。

```sh
python scripts/recompute_metrics.py --write-json
python scripts/recompute_table1_kappa.py --write-json
python scripts/recompute_case_results.py --write-json
```

数据字段、编码口径与结果适用范围见[数据字典](DATA_DICTIONARY.md)和[语义标注规则](annotations/annotation_protocol.md)。原始 MathDial 数据可通过其原始渠道获取，使用时遵循相应条款。

## 声明

研究使用既有公开教育对话数据和模拟交互。生成式 AI 用于文献检索与初筛，并在作者监督下辅助文本整理、部分代码实现和格式校验。作者对纳入文献、数据核验、语义标注、统计解释和论文结论负责。

代码采用 [MIT 许可证](LICENSE)。作者生成的去标识数据适用 [CC BY 4.0](LICENSE-DATA.md)。通信作者为何欣程（`xche@jiangnan.edu.cn`）。

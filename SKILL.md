---
name: fto-research-evidence
description: 用于 FTO/RANS/CHT 研究的文献证据、伴随与灵敏度审计、研究设计、论断核验、优化结果后处理与可视化交付，以及状态交接。优化阶段总结、提前停止和最终交付默认包含图形。普通概念问答、摘要和润色不触发。
metadata:
  version: "1.2.0"
  author: "Codex"
---

# FTO Research Evidence

这是一个**证据优先、边界明确、可恢复**的科研工作流，服务于用户当前的研究主线：

> 在高 Reynolds 数 RANS/CHT 流体拓扑优化中，物理模型误差、伴随灵敏度误差、
> 过滤/投影链式导数、材料/多孔介质模型和优化器状态，如何改变受约束设计选择、
> 拓扑演化路径以及独立参考物理验证结果。

它帮助 Codex 把“论文说了什么”“本地材料支持什么”“还需要什么实验”分开。它不把优化图、
目标下降、求解器完成、编译通过或元数据当作科学结论。

## 何时使用

先把请求归入一个模式；一个请求可以组合多个模式，但必须说明组合关系。

| 模式 | 适用请求 | 主要产物 |
|---|---|---|
| `overview` | 文献库、XLSX/JSON 矩阵、主题地图 | 主题—方法—验证—限制—问题地图 |
| `evidence-card` | 单篇论文或一组核心论文 | `problem → method → validation → limitation → next_question` |
| `gap-audit` | “研究空白是什么”“我能切入哪里” | 已证实、邻近证据、候选缺口、未核验项 |
| `adjoint-audit` | 连续/离散伴随、梯度、灵敏度、FD/Taylor 检查 | 灵敏度链审计表和科学门槛 |
| `study-design` | 设计博士课题、基线、消融或验证路线 | 有约束的研究问题、最小实验、停止条件 |
| `claim-audit` | 审查论文、报告、答辩中的比较性表述 | `KEEP / REPHRASE / INFERENCE / NEEDS_EVIDENCE` |
| `optimization-postprocess` | 优化结果后处理、阶段总结、提前停止或最终交付 | 目标与约束曲线、10 张设计演化图、最终设计及物理场、可复现绘图与图形验收 |
| `checkpoint` | 跨轮执行、失败恢复、交接 | 三层状态、预算、证据路径、下一步 |

## 不可省略的判断规则

1. **先锁定材料和版本。** 记录文件名、来源、版本/日期、页码或表格行。Google Sheet、
   登录页、失效链接或未导出的远端内容标为 `NOT_VERIFIED`，不能当作实时矩阵。
2. **总览不是精读。** 仅有摘要、文件名、矩阵字段或综述线索时，只能给总览级判断；
   不得写成逐篇全文结论。
3. **分开三类表述。**
   - `AUTHOR_STATED`: 作者明确写出的限制、范围或 Future Work；
   - `LOCAL_EVIDENCE`: 当前文件/代码/运行证据直接支持；
   - `INFERRED_GAP`: 基于材料推断的候选缺口，必须标明推断，不能写成领域不存在。
4. **证据等级不升级。** 原文页码/图表可支持的结论，不能被摘要、搜索片段或文件名替代。
   详见 [references/evidence-schema.md](references/evidence-schema.md)。
5. **比较主张必须可复现。** “提高、降低、优于、鲁棒、准确”必须同时给出指标、固定条件、
   变化条件、比较对象、约束定义和独立验证等级；缺一项就 `NEEDS_EVIDENCE`。
6. **不把灵敏度排序当作材料选择。** 受约束优化器还受约束乘子、滤波/投影链式导数、
   移动限、正则化和优化器状态影响。
7. **不把软件或流程成功当科学成功。** `EXECUTION_STATUS`、`SCIENTIFIC_GATE_STATUS`、
   `RESEARCH_GOAL_STATUS` 必须独立记录；允许 `FAIL`、`NO_GAIN`、`INCONCLUSIVE`。
8. **保护原始材料。** 论文、矩阵、运行结果默认只读；不得未经授权启动 CFD、覆盖原件、
   重命名原始 PDF 或把手工指定的最终拓扑冒充优化结果。
9. **完整复现有硬门槛。** 只有在几何、目标、约束、预算、收敛定义和独立高保真/实验验证
   均明确时，才可使用“完整复现/完整验证”。否则使用 `PARTIAL` 或 `NOT_ASSESSED`。
10. **保留负结果。** 保留失败、无增益、冲突、缺证据和停止原因；不能用更宽松的物理约束
    或选择性报告制造 `PASS`。
11. **优化结果必须有可视化交付。** 优化阶段总结、提前停止和最终交付默认进入
    `optimization-postprocess`；仅提供数据、日志、检查点或文件链接不算完成结果展示。
    绘制目标与约束历史、按总迭代区间均匀选取的 10 张设计演化图，以及最终设计和适用物理场。
    按 `science-plot-4-ast-v1` 绘图并实际检查导出图像；详细抽样、缺失数据与交付规则见
    [优化结果后处理](references/optimization-postprocessing.md)。用户明确只要数据或缩小范围时遵从，
    纯状态查询和文献问答不因此触发绘图。

## 拓扑优化复盘与决策

涉及优化轨迹、梯度验收或方案比较时，按问题选读 [拓扑优化判据](references/topology-decisions.md)。
先区分原问题、实际更新规则和独立评价。用已完成的记录回答历史问题；评估用户对已完成工作的理解时，
不把尚未开展的研究列为认知缺口。仅在请求研究设计时展开未来试验。

## 默认工作流

### 1. 识别任务和证据范围

写出一行任务定义：`mode / 输入材料 / 期望决策 / 不允许的外部动作`。然后列出实际可读的
PDF、XLSX、CSV、JSON、代码、日志和远端链接。对每个输入记录 `identity_source`、
`publication_status` 和 `local_evidence_status`。

### 2. 建立证据账本

每篇论文至少填入：

```text
paper_id, title, authors, year, source_path, doi_or_identifier,
problem, method, objective, constraints, validation,
author_stated_limitation, future_work, inferred_gap,
evidence_pages, evidence_class, version_note, identity_source,
publication_status, local_evidence_status, next_question
```

缺失字段写 `UNKNOWN`，不要猜测。结构化矩阵可直接复用，但需检查字段语义是否等价；
不要把名为 `Compliance`、`S` 或 `residual` 的列自动当作另一篇论文的同名物理量。

### 3. 运行对应模式

- `overview`：先按主题、方法和验证层级聚类，再列作者限制、候选缺口和未核验项。
  阅读规则见 [references/literature-overview-workflow.md](references/literature-overview-workflow.md)。
- `evidence-card`：用 `problem → method → validation → limitation → next_question`，
  每个关键判断附页码/图号/表号或记录 ID。
- `gap-audit`：严格分成“直接证据”“邻近可迁移证据”“候选缺口”“尚未核验”，
  最后给最小验证实验，而不是直接宣布新颖性。
- `adjoint-audit`：按状态方程、离散化、目标/约束、边界、湍流/壁面、材料/过滤投影、
  线性求解、梯度验证逐项检查。详见 [references/adjoint-sensitivity-audit.md](references/adjoint-sensitivity-audit.md)。
- `study-design`：固定几何、物理模型、目标、约束、预算、比较组和停止条件；先给最小
  基线，再给单因素消融和独立参考验证。详见 [references/research-gap-workflow.md](references/research-gap-workflow.md)。
- `claim-audit`：逐条输出 claim、证据锚点、状态标签、建议改写和缺口；必要限制不能删除。
- `optimization-postprocess`：按 [优化结果后处理](references/optimization-postprocessing.md)
  从已完成的原始结果生成图形、执行 AST 风格导出与视觉检查，并在回复中展示关键图。
  与 `checkpoint` 组合时保留三层状态和停止原因；图形通过不升级梯度、收敛或独立验证结论。
- `checkpoint`：按 [references/research-status-and-gates.md](references/research-status-and-gates.md)
  写入三层状态、预算、失败证据、恢复点和下一条可执行步骤。

### 4. 输出结论

每次交付至少包含：

1. **已确认**：直接证据和来源锚点；
2. **推断**：明确写 `INFERRED_GAP` 或 `INFERENCE`；
3. **未核验**：缺页码、版本、远端权限、实现或独立验证的部分；
4. **科学门槛**：当前是 `PASS / PARTIAL / FAIL / NO_GAIN / INCONCLUSIVE / NOT_ASSESSED`；
5. **下一步**：仅在涉及后续决策时给最小、预算有界的动作；历史复盘说明当时为何继续或停止；
6. **禁止外推**：当前证据不能支持的更强表述。

## FTO 研究主线的默认检查重点

涉及高 Re RANS/CHT 和流体拓扑优化时，优先核对：

- RANS/SA/SST 方程、湍流闭合和壁面处理是否与目标问题一致；
- 连续伴随、离散伴随或连续化离散伴随的定义与离散实现是否一致；
- 目标函数、约束、约束乘子和残差符号/体积权重是否明确；
- Darcy/Forchheimer、多孔介质插值和材料惩罚是否进入真实状态方程；
- 过滤、投影、重参数化的链式导数是否完整；
- 设计边界、隐式壁面或 wall function 的导数是否处理；
- 预条件器/线性求解器是否只是求解工具，不能替代物理 Jacobian 证据；
- 梯度验证是否使用独立有限差分/Taylor/complex-step 证据，而非仅做转置恒等式；
- 优化结果是否经过独立贴体网格、高保真或实验验证；
- 受约束可行性、收敛定义、预算和失败案例是否完整保留。

## 触发后的资源读取

只读当前模式需要的 reference，不要一次加载全部资料：

- 字段、标签、证据等级：`references/evidence-schema.md`
- 文献总览与矩阵：`references/literature-overview-workflow.md`
- 伴随、灵敏度和梯度：`references/adjoint-sensitivity-audit.md`
- 缺口与研究设计：`references/research-gap-workflow.md`
- 状态、门槛和 checkpoint：`references/research-status-and-gates.md`
- 优化历史、设计演化与最终物理场交付：`references/optimization-postprocessing.md`

如需机械检查结构化记录，可运行：

```powershell
py -3 scripts/validate_records.py <records.json>
```

该脚本只检查字段和标签，不判断科学正确性。

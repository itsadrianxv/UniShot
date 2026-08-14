# Decision Method

## Separate the Four Views

始终分开维护：

1. **Study preference**：拿到多个 offer 时更想就读哪个项目。
2. **Admission outlook**：申请竞争性及判断置信度。
3. **Application Set**：考虑风险、费用和名额后真正提交哪些项目。
4. **Submission order**：根据截止日期、轮次和留位费如何安排动作。

其中任何一个都不能替代另一个。更难录取不等于更想去；更想去不等于应当只申请它。

## Evidence

| source_type | 含义 | 可支撑内容 |
| --- | --- | --- |
| `official` | 学校、政府、监管机构、项目方或其他事实所有者 | 规则、费用、课程、日期和政策 |
| `applicant` | Applicant 自己提供的事实 | 背景、资源、经历和偏好 |
| `experience` | 申请案例、社交平台、校友或从业者经验 | 录取、就读和招聘的经验信号 |
| `inference` | 基于其他 Evidence 的推断 | 匹配度、风险和可能结果 |

每项易变官方事实记录来源链接和 `verified_at`。需要复核时直接研究，不维护事实状态枚举。

## Decision Sequence

### 1. Hard Constraints

先检查违反后必然排除的条件。Hard Constraint 必须来自用户明确决定，不能把普通偏好擅自升级为硬约束。

### 2. Exclusion

排除时记录具体理由和重新考虑条件。缺少事实不等于违反约束；先设为 `conditional` 并研究。

### 3. Dominant Preferences

识别足以直接决定相对顺序的强偏好，例如地理、职业身份窗口、学位信号或不可接受成本。写明它适用的前提，避免让一个偏好支配所有情境。

### 4. Feasibility Thresholds

检查课程负担、实习兼容、预算、申请资格、毕业时间等最低可行水平。达到门槛后再比较优劣。

### 5. Pairwise Comparison

只比较同层 Candidate。每次写清：

- 共同满足的前提；
- 真正不同的维度；
- 哪个差异在当前目标下占主导；
- 当前结论；
- Flip Condition。

允许 `A ≈ B`、`A / B` 和条件顺序。信息不足时不制造总排序。

### 6. Flip Conditions

为脆弱结论写下会改变它的新信息，例如费用超过阈值、课程政策变化、实习安排获批或出现录取结果。

## Admission Outlook

只使用三档：

- `冲刺`
- `竞争性`
- `相对低风险`

另标 `低`、`中`、`高`置信度。必须同时列出支持证据、反向证据和 Flip Condition。除非存在可靠统计模型和适用数据，否则不输出数字概率。

## Candidate Status

- `active`：进入当前 Application Set。
- `conditional`：等待明确条件或研究结果。
- `undecided`：用户决策尚未完成；冻结前必须清空。
- `excluded`：已排除，并保留理由和重新考虑条件。


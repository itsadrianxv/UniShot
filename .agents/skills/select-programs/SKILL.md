---
name: select-programs
description: 在申请者已有或愿意给出目标方向和初步候选池时，通过分轮访谈、事实研究和可追溯比较，形成最终申请组合、项目优先级、条件分支与冻结决策包。用于选校、项目比较、申请组合设计、项目取舍或重新评估既有排序；不用于从零发现全球项目、代写文书或执行网申。
---

# Select Programs

把“已有目标方向和初步候选池”推进为可执行的 Decision Pack。持续写入已经 crystallize 的事实和决定，不把整场讨论留在聊天记录里。

## 1. Load the Workspace

1. 从仓库根目录读取 `AGENTS.md` 与 `CONTEXT.md`。
2. 读取 `workspace/APPLICANT.md`、`workspace/GOALS.md` 和 `workspace/selection/` 下六个文件。
3. 扫描 `workspace/programs/` 与 `workspace/research/` 中已有资料。
4. 缺少项目档案时，从 `templates/PROGRAM.md` 创建 `workspace/programs/<institution>/<program>/PROGRAM.md`。目录使用小写 ASCII kebab-case，展示名称写入 frontmatter。

完成标准：当前 Applicant、Goal、候选池、已有证据和未决项都已进入工作上下文。

## 2. Establish the Frontier

把决策画成设计树。**frontier** 是所有前置条件已解决、现在即可回答的用户决策。

- 每轮提出整个 frontier，不逐题挤牙膏。
- 每题编号、说明真实取舍并给出推荐答案。
- 依赖本轮其他答案的问题留到下一轮。
- 能从文件、工具或来源查明的事实不问用户。
- 用户的偏好和取舍由用户决定；agent 必须给判断，不做中性问卷。

使用以下格式：

```text
❓ Q1 - 问题标题：问题与选项

➡️ 推荐答案及理由
```

完成标准：当前所有可回答的用户决策已在同一轮提出；尚未提出的问题都有未解决的事实或决策前置条件。

## 3. Complete Intake

通过访谈补齐 `APPLICANT.md` 与 `GOALS.md`，无需用户先手工填写。至少获得：

- 可用于申请判断的背景、经历、技能和现实资源；
- 学位、职业、地区、学习、成本和时间目标；
- Hard Constraints 与强偏好；
- 一个初步候选池。

不做广泛项目发现。只有申请组合存在明显覆盖缺口时，提出少量新增 Candidate；得到用户确认后才加入候选池。

完成标准：目标方向足以比较项目，且每个初始 Candidate 已写入 `STATE.md`。

## 4. Model Criteria and Evidence Gaps

把确认的 Hard Constraints、Dominant Preferences、Feasibility Thresholds 和其他偏好写入 `CRITERIA.md`。把 Candidate 事实和证据链接写入 `MATRIX.md`。

事实来源只使用 `official`、`applicant`、`experience`、`inference`。用户转述的官方规则只是研究线索。学费、截止日期、课程、学制、签证、毕业安排或申请政策会影响决定时，立即调用 `research`；研究期间把受影响 Candidate 设为 `conditional`，主流程继续处理不依赖该事实的 frontier。

后台研究只写 `workspace/research/reports/`，由本 Skill 读取报告后更新 `PROGRAM.md`、`MATRIX.md` 与 `STATE.md`。

完成标准：每个可能改变排除、排序或 Application Set 的事实缺口，都已有研究报告、正在研究，或被写成明确 Flip Condition。

## 5. Decide

比较前完整读取 [decision-method.md](references/decision-method.md)，并按其顺序执行：

1. Hard Constraints；
2. 排除；
3. Dominant Preferences；
4. Feasibility Thresholds；
5. 同层两两比较；
6. Flip Conditions。

随决定 crystallize 立即写入：

- `STATE.md`：当前状态、偏序、条件、未知项；
- `COMPARISONS.md`：两两推理、支配关系、Flip Conditions；
- `DECISION_LOG.md`：按时间追加已确认决定。

不得强迫总排序，不得用无依据的加权总分或伪精确录取概率。

完成标准：所有 Candidate 均为 `active`、`conditional` 或 `excluded`；没有无法执行的 `undecided`。

## 6. Build the Application Set

把就读偏好、Admission Outlook、申请组合和提交顺序分开维护。结合申请数量、费用、截止日期、留位费、时间冲突和录取风险，在 `APPLICATION_PLAN.md` 中形成真正准备提交的组合及条件分支。

完成标准：申请组合覆盖用户接受的风险范围，每个 conditional 分支都有触发条件和动作。

## 7. Freeze or Reopen

冻结前完整读取 [completion-checklist.md](references/completion-checklist.md)。向用户展示当前结论与剩余条件，只有用户明确确认后才设置：

```yaml
# workspace/selection/STATE.md
frozen: true

# workspace/selection/APPLICATION_PLAN.md
confirmed: true
```

当 Goal、Hard Constraint、关键官方事实、Candidate 池或录取结果改变时：

1. 把受影响 Candidate 设为 `conditional`；
2. 把 `frozen` 设为 `false`；
3. 只研究和重算受影响的比较；
4. 保留其他 crystallized decisions。

V1 到冻结 `APPLICATION_PLAN.md` 为止，不代写文书、不填写网申、不管理 offer。

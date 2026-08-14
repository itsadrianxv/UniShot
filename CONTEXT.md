# Domain Context

本文档只定义 UniShot 的领域词汇，不记录实现细节或当前申请结论。

## Applicant

进行本轮申请的人。其可验证背景、经历、技能和现实资源记录在 `workspace/APPLICANT.md`。

## Goal

Applicant 对学位、职业、地区、学习内容、预算和时间安排的目标或约束，记录在 `workspace/GOALS.md`。

## Program

学校提供的一个具体学位项目。Program 自身的事实与 Applicant 是否适合它无关。

## Candidate

进入当前选校候选池的 Program。Candidate 只允许四种状态：

- `active`：属于当前申请组合。
- `conditional`：仅在明确条件满足时申请、接受或重新评估。
- `undecided`：关键决策尚未完成。
- `excluded`：已排除，并记录理由和重新考虑条件。

## Criterion

用于判断 Candidate 的一个标准。

## Hard Constraint

一旦违反就足以排除 Candidate 的 Criterion。

## Dominant Preference

在其他条件可接受时，足以明确决定两个 Candidate 相对顺序的强偏好。

## Feasibility Threshold

Candidate 必须达到的最低可行水平；低于门槛时不进入同层比较。

## Evidence

支撑一个事实或判断的可追溯材料。`source_type` 为 `official`、`applicant`、`experience` 或 `inference`。

## Experience Signal

来自申请者案例、社交平台或非官方观察的经验性证据。它可以影响判断，但不能替代官方规则。

## Inference

基于已知 Evidence 得出的推断，不是假装已被来源直接证实的事实。

## Admission Outlook

对录取竞争性的定性判断，只使用 `冲刺`、`竞争性`、`相对低风险`，并另标低、中、高置信度。

## Application Set

Applicant 最终准备提交的 Candidate 集合。

## Flip Condition

会改变排除、排序或 Application Set 的新事实或条件。

## Crystallized Decision

用户已明确确认，且前置事实足以支撑的决定。它应立即写入决策文件。

## Decision Pack

`workspace/selection/` 下由六个文件组成的完整选校产物。


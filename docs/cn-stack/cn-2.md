# 专章 2 · 扣子工作流：搭建、测试和 API 调用

> 国内平台专章 · 约 120 分钟 · [回到路线总览](../../README.md) · [本章全部课程](README.md)

**为什么学这一课：** 客户真正每天在跑的，往往不是一个聊天机器人，而是一条固定的业务流程。工作流要能搭、能测、能被客户的系统调用，才算交付。

## 核心讲解

### 1. 节点编排和变量传递

一条最小的工作流是「开始 → 大模型 → 结束」。开始节点定义输入变量，后面的节点用引用的方式拿到前面节点的输出。设计时先在纸上写清楚每个节点的**输入是什么、输出是什么、什么情况算失败**，再动手拖节点。这和 [Agent 第 4 课](../agent/agent-4.md) 的任务拆解是一回事。

### 2. 大模型的输出要校验，要兜底

大模型节点就算设了 JSON 输出，也偶尔会给出不在选项里的值。在它后面加一个**代码节点**做校验：类别不在列表里就归为「其他」，字段缺失就补默认值。原则是：**脏数据不能流到下游**。下游可能是客户的报表，也可能是一个自动执行的操作。

### 3. 发布和 API 调用

工作流必须先发布，才能被 API 调用。调用需要三样东西：个人访问令牌（PAT）、工作流 ID、和开始节点变量名完全一致的参数。令牌等于你的账号权限，只放在环境变量或密钥管理里。批量处理几百条数据时，要考虑平台限流：控制并发、失败重试并退避等待（见 [Agent 第 10 课](../agent/agent-10.md)）。

## 一个例子

[`templates/coze-workflow/workflow-spec.md`](../../templates/coze-workflow/workflow-spec.md) 是一个「退货原因分类」工作流的完整搭建说明：开始节点接收一条原文，大模型节点按 8 个类别分类并输出 JSON，代码节点校验类别、兜底，结束节点返回结果。附了 5 条测试用例，全部通过才发布。发布后，用 `run_workflow.py` 从代码里调用。

## 常见坑

- API 调用的参数名和开始节点的变量名对不上，大小写也算，结果全是空值。
- 改了工作流忘了重新发布，API 调到的还是旧版本。
- 几百条数据逐条串行调用，又慢又容易触发限流。
- 只测了「正常」的输入。空字符串、超长文本、英文、带表情的文本都要测。

## 动手做

照着 [`workflow-spec.md`](../../templates/coze-workflow/workflow-spec.md) 搭出工作流，5 条测试用例全部通过后发布。然后用 [`run_workflow.py`](../../templates/coze-workflow/run_workflow.py) 把 [`sample_returns_synthetic.csv`](../../templates/return-report/sample_returns_synthetic.csv) 里的前 10 条逐条调用一遍，记录每条的结果、耗时和失败情况。

## 验收标准

- [ ] 一个已发布的工作流，5 条测试用例全部通过
- [ ] 10 条 API 调用记录：结果、平均耗时、失败几条、失败原因
- [ ] 能说清楚代码节点在这条工作流里防住了什么问题
- [ ] 能用自己的话把这一课的核心概念讲给别人听
- [ ] 产出（代码、文档或数据）已留档，能作为案例素材

## 延伸资源

- [扣子官方 Python SDK](https://github.com/coze-dev/coze-py)：工作流调用、流式输出、异步执行的示例都在仓库里。
- [Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)（Amazon Builders' Library）：批量调用任何 API 都要懂的超时、重试、退避。
- 本仓库模板：[coze-workflow](../../templates/coze-workflow/)。

---

← 上一课：[扣子入门](cn-1.md) · 下一课：[火山方舟：调用模型、选型和成本测算](cn-3.md) →

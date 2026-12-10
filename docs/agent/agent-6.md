# 第 6 周 · 多 Agent 协作

> Agent 与工作流 · 约 120 分钟 · [回到路线总览](../../README.md) · [本线全部课程](../README.md)

**为什么学这一课：** 一个 agent 包打天下容易翻车，分工协作是进阶打法。

## 核心讲解

### 1. 角色分工与交接格式

多 Agent 是按角色分工：调研的只管查资料，写作的只管成文，审核的只管挑错。每个角色的 prompt 更聚焦，输出质量通常比一个全能 Agent 稳。交接格式要定死：调研给写作的是结构化要点，不是大段散文。

### 2. 冲突与重复劳动处理

分工的代价是协调成本：重复劳动、结论冲突、互相等。设计时明确谁是主导、冲突时听谁的、交接物长什么样。没有协调规则的多 Agent，只是多个 Agent 在各说各话。

### 3. 成本随 agent 数的增长

成本随 Agent 数近似线性涨：每个 Agent 都在烧 token 和时间。先证明单 Agent 做不好，再加第二个；加之前先问：是分工问题，还是 prompt 没写好？

## 一个例子

调研 Agent 输出要点清单（带来源），写作 Agent 按清单成文，交接记录留档。验收看两点：成文有没有用上要点、有没有编造清单外的内容。收益和代价都要写进记录。

## 常见坑

- 为了炫技上多 Agent，简单任务也被拆成流水线，慢、贵、还容易在交接处出错。
- 交接格式不定，写作 Agent 拿到一堆散文，自己再理解一遍，错误翻倍。

## 动手做

两个 agent 分工（一个调研、一个写稿），共同完成一篇帖子初稿。

## 验收标准

- [ ] 初稿 + 交接记录，能说清分工的收益和代价
- [ ] 能用自己的话把这一课的核心概念讲给别人听
- [ ] 产出（代码、文档或数据）已留档，能作为案例素材

## 延伸资源

- [How we built our multi-agent research system（Anthropic）](https://www.anthropic.com/engineering/multi-agent-research-system)：多 Agent 什么时候值得用：收益、代价（token 消耗大幅增加）和工程坑
- [Building effective agents（Anthropic）](https://www.anthropic.com/engineering/building-effective-agents)：多 Agent 之前，先确认单个 Agent 或固定工作流是否已经够用

---

← 上一课：[记忆与上下文管理](agent-5.md) · 下一课：[接入企业入口](agent-7.md) →

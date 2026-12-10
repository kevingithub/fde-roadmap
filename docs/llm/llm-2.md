# 第 2 周 · Prompt 工程与上下文设计

> LLM 落地 · 约 90 分钟 · [回到路线总览](../../README.md) · [本线全部课程](../README.md)

**为什么学这一课：** 客户不会写 prompt，这活儿是你的；写得好不好直接决定效果上限。

## 核心讲解

### 1. system / user 分工

system 写长期不变的：角色、语气、红线、输出格式；user 写这次具体的：材料和问题。混在一起写，每次改材料都可能碰坏规则；分开后 prompt 才能版本化、才能对比。

### 2. few-shot 示例怎么挑

few-shot 是给模型看几个「输入→合格输出」的例子，比写十句形容词管用。挑例子要挑边界情况：最容易答错的那种输入，而不是最典型的那种。例子给 2–5 个通常够了，多了挤占上下文还增加成本。

### 3. 上下文预算：什么该塞、什么该砍

上下文窗口是有限的预算：system、例子、材料、历史对话都在抢。原则是只塞和这次任务相关的，材料先检索或摘要再塞；塞得越多不等于越准，无关内容会稀释注意力，还更贵更慢。

## 一个例子

诊断 prompt v1 只写要求，输出忽长忽短；v2 加了两个例子（一个好诊断、一个坏诊断并注明坏在哪），同一输入跑 5 次，结构稳定下来。对比记录要写清：改了什么、输出差在哪、为什么保留。

## 常见坑

- prompt 改完不存版本，出问题时不知道是哪一版开始变差的，也回不去。
- 把整份文档全塞进上下文「反正窗口够大」，成本和延迟先不说，答案质量往往反而下降。

## 动手做

给你手头一个真实业务写诊断 prompt v1，存好版本，再改一版 v2 对比同一输入的输出。

## 验收标准

- [ ] 两个版本的 prompt + 对比记录，能说清改了什么、为什么
- [ ] 能用自己的话把这一课的核心概念讲给别人听
- [ ] 产出（代码、文档或数据）已留档，能作为案例素材

## 延伸资源

- [Prompt engineering overview（Claude 文档）](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)：提示词工程的总览，从什么时候该改提示词讲起
- [Effective context engineering for AI agents（Anthropic）](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)：从「写提示词」到「管理上下文」：什么该塞进去、什么该砍掉

---

← 上一课：[LLM API 与结构化输出](llm-1.md) · 下一课：[Embedding 与向量检索原理](llm-3.md) →

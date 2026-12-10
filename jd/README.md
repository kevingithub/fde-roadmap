# 大厂 FDE 岗位库

把真实的 FDE 招聘要求拆成能力清单，再对应到这条路线的具体课程：**看一份 JD，就知道该先补哪几课**。

> 本目录是**非官方**整理，和任何招聘方没有关系。岗位要求、薪资会变，一切以招聘方官方渠道为准。

## 已收录

| 岗位 | 来源 | 收录时间 |
| --- | --- | --- |
| [字节跳动创造力服务平台 · 全职 FDE](bytedance-creativity-fde.md) | 社区招聘帖 | 2026-12 |
| [公开报道里的大厂 FDE 岗位与薪资](market-overview.md) | 媒体报道汇总 | 2026-12 |

想补充一份 JD？[提一个 Issue](https://github.com/kevingithub/fde-roadmap/issues/new?template=jd.yml)，按模板填就行。

## 能力矩阵：JD 里反复出现的要求 → 该学哪几课

| JD 里的说法 | 实际在考什么 | 对应课程 | 可用模板 |
| --- | --- | --- | --- |
| 听懂客户业务，问出真正的问题 | 需求访谈、问题定义 | [业务 1](../docs/biz/biz-1.md)、[业务 2](../docs/biz/biz-2.md)、[行业 1](../docs/industry/industry-1.md) | [访谈记录](../templates/biz/interview-notes.md) |
| 自己动手搭出能用的 AI 方案 | RAG、工具调用、Agent、工作流 | LLM 1–12、Agent 1–12、[国内平台专章](../docs/cn-stack/README.md) | [rag-eval](../templates/rag-eval/)、[coze-workflow](../templates/coze-workflow/) |
| 用 AI 写代码 | 用 AI 编程工具快速出可运行的东西 | [后端 1–12](../docs/README.md#后端与部署) | 所有模板都是可运行的起点 |
| 搭智能体和工作流 | 低代码平台 + 代码两条路都会 | [Agent 3](../docs/agent/agent-3.md)、[专章 1–2](../docs/cn-stack/cn-1.md) | [coze-workflow](../templates/coze-workflow/) |
| 和客户一起验证 | 评测、试点设计 | [LLM 8](../docs/llm/llm-8.md)、[业务 9](../docs/biz/biz-9.md) | [rag-eval](../templates/rag-eval/)、[试点计划](../templates/biz/pilot-plan.md) |
| 推到上线、有人在用、对结果负责 | 部署、监控、使用率、复盘 | [后端 8](../docs/backend/backend-8.md)、[LLMOps 1](../docs/llmops/llmops-1.md)、[业务 10](../docs/biz/biz-10.md) | [上线复盘](../templates/biz/retro.md) |
| 跟老板讲价值 | ROI、一页纸方案、报价 | [业务 3](../docs/biz/biz-3.md)、[业务 4](../docs/biz/biz-4.md)、[业务 5](../docs/biz/biz-5.md) | [ROI 表](../templates/biz/roi.md) |
| 跟一线讲用法 | 培训材料、降低抵触 | [业务 6](../docs/biz/biz-6.md) | — |
| 需求会变、资料不全也能往前推 | 范围管理、最小可用版本、风险沟通 | [业务 2](../docs/biz/biz-2.md)、[业务 7](../docs/biz/biz-7.md)、[企业对接 4](../docs/enterprise/enterprise-4.md) | [问题定义](../templates/biz/problem-definition.md) |
| 接客户的企业系统 | 企微/飞书/钉钉、SSO、数据同步 | [企业对接 1–6](../docs/enterprise/enterprise-1.md) | [feishu-bot](../templates/feishu-bot/) |
| 过客户的安全评审 | 权限、脱敏、注入防护、合规 | [安全 1–6](../docs/security/security-1.md) | [pii-mask](../templates/pii-mask/)、[injection-tests](../templates/injection-tests/) |

## 收录规范

- 只收**公开发布**的招聘信息，写清来源和收录时间。
- **用自己的话转述**，不整段复制原文，不贴带水印的截图，不写招聘人的个人信息。
- 薪资只写公开报道或招聘页上明确给出的数字，并注明出处。

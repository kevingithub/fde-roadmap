# 延伸资源总表

每一课末尾的「延伸资源」汇总在这里。外部链接以官方文档和一手资料为主，2026 年 12 月逐条核实过可以访问；发现失效或有更好的资料，欢迎[提 Issue](https://github.com/kevingithub/fde-roadmap/issues/new?template=resource.yml)。

## LLM 落地

### [第 1 周 · LLM API 与结构化输出](llm/llm-1.md)

- [Structured model outputs（OpenAI 文档）](https://developers.openai.com/api/docs/guides/structured-outputs)：结构化输出和 JSON 模式的区别、怎么处理拒答和输出被截断
- [火山方舟 · 兼容 OpenAI SDK](https://www.volcengine.com/docs/82379/1330626)：用火山方舟调用豆包等模型，改 base_url 就能接上
- 本仓库：[模板 ark-quickstart](../templates/ark-quickstart/)：需求抽成 JSON + 解析失败自动重试，可以直接当本课作业的起点

### [第 2 周 · Prompt 工程与上下文设计](llm/llm-2.md)

- [Prompt engineering overview（Claude 文档）](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)：提示词工程的总览，从什么时候该改提示词讲起
- [Effective context engineering for AI agents（Anthropic）](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)：从「写提示词」到「管理上下文」：什么该塞进去、什么该砍掉

### [第 3 周 · Embedding 与向量检索原理](llm/llm-3.md)

- [pgvector](https://github.com/pgvector/pgvector)：已经在用 Postgres 时最省事的向量检索方案
- [Introducing Contextual Retrieval（Anthropic）](https://www.anthropic.com/engineering/contextual-retrieval)：前半部分讲了向量检索和 BM25 各自擅长什么
- 本仓库：[模板 rag-eval](../templates/rag-eval/)：离线就能跑的检索评测，能看到关键词检索在哪些问题上失手

### [第 4 周 · RAG 切分与索引](llm/llm-4.md)

- [Introducing Contextual Retrieval（Anthropic）](https://www.anthropic.com/engineering/contextual-retrieval)：切片丢了上下文会怎样，以及给每个切片补上下文的做法
- [Enhancing RAG with contextual retrieval（Claude Cookbook）](https://platform.claude.com/cookbook/capabilities-contextual-embeddings-guide)：上面这篇文章的完整代码实现
- 本仓库：[模板 rag-eval](../templates/rag-eval/)：对比「每段单独成块」和「每块加上标题」两种切法的命中率

### [第 5 周 · RAG 召回、重排与引用](llm/llm-5.md)

- [Introducing Contextual Retrieval（Anthropic）](https://www.anthropic.com/engineering/contextual-retrieval)：BM25 + 向量混合检索，再加重排，错误率能降多少
- [FlagEmbedding（BGE 向量与重排模型）](https://github.com/FlagOpen/FlagEmbedding)：BGE 系列向量和重排模型，中文效果好，可以本地部署
- 本仓库：[模板 rag-eval](../templates/rag-eval/)：BM25、向量、混合检索（RRF）放在同一张表里对比

### [第 6 周 · 工具调用 Function Calling](llm/llm-6.md)

- [Function calling（OpenAI 文档）](https://developers.openai.com/api/docs/guides/function-calling)：工具调用的完整流程和定义工具的最佳实践
- [Writing effective tools for agents（Anthropic）](https://www.anthropic.com/engineering/writing-tools-for-agents)：工具该怎么设计、怎么写描述，模型才用得对

### [第 7 周 · 模型选型与成本核算](llm/llm-7.md)

- [Building effective agents（Anthropic）](https://www.anthropic.com/engineering/building-effective-agents)：其中「Routing」一节讲了简单问题走小模型、难题走大模型
- 本仓库：[国内平台专章 3 · 火山方舟（含成本算法）](../docs/cn-stack/cn-3.md)：按 token 估算月成本的公式和算例
- 本仓库：[业务模板 · ROI 测算表](../templates/biz/roi.md)：把成本放进 ROI 表，跟老板讲清楚多久回本

### [第 8 周 · 评测入门 Eval](llm/llm-8.md)

- [Your AI Product Needs Evals（Hamel Husain）](https://hamel.dev/blog/posts/evals/)：怎么搭一套真正能改进产品的评测，从单元测试到人工评审
- 本仓库：[模板 rag-eval](../templates/rag-eval/)：黄金测试集 + 两版分数对比表的现成例子

### [第 9 周 · 幻觉、拒答与可靠性](llm/llm-9.md)

- [Langfuse 文档（开源的 LLM 追踪、评测、Prompt 管理）](https://langfuse.com/docs)：全链路追踪：每次回答召回了什么、模型看到了什么
- 本仓库：[模板 rag-eval](../templates/rag-eval/)：黄金集后 10 题故意和原文用词不同，可以拿来测拒答和兜底

### [第 10 周 · 多模态与文档理解](llm/llm-10.md)

- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR)：中文 OCR 和文档解析，图片、扫描件转成结构化数据
- [MinerU（PDF 转 Markdown/JSON）](https://github.com/opendatalab/MinerU)：复杂版面的 PDF 转 Markdown/JSON，做 RAG 前的预处理

### [第 11 周 · 私有化与数据安全](llm/llm-11.md)

- [vLLM · OpenAI-Compatible Server](https://docs.vllm.ai/en/stable/serving/openai_compatible_server/)：自己部署开源模型并提供 OpenAI 兼容接口，数据不出域
- [《中华人民共和国个人信息保护法》全文（网信办）](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm)：做数据流图前先看一遍个人信息处理的基本规则
- 本仓库：[模板 pii-mask](../templates/pii-mask/)：数据进模型之前的脱敏函数

### [第 12 周 · LLM 方案综合实战](llm/llm-12.md)

- [Building effective agents（Anthropic）](https://www.anthropic.com/engineering/building-effective-agents)：先用最简单的方案，确实需要时再加复杂度
- [Your AI Product Needs Evals（Hamel Husain）](https://hamel.dev/blog/posts/evals/)：评测报告该写什么
- 本仓库：[国内平台专章 5 · 综合实战](../docs/cn-stack/cn-5.md)：一个完整的端到端交付练习，可以直接拿来当本课题目

## Agent 与工作流

### [第 1 周 · Agent 基本循环](agent/agent-1.md)

- [Building effective agents（Anthropic）](https://www.anthropic.com/engineering/building-effective-agents)：增强型 LLM、工作流、Agent 三层概念，以及什么时候该用 Agent
- [Effective context engineering for AI agents（Anthropic）](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)：把 Agent 定义为「在循环里自主调用工具的 LLM」，并讲了长任务的上下文管理

### [第 2 周 · LangGraph 状态机](agent/agent-2.md)

- [LangGraph](https://github.com/langchain-ai/langgraph)：LangGraph 源码和示例
- [LangGraph · Interrupts（人工介入与断点恢复）](https://docs.langchain.com/oss/python/langgraph/interrupts)：状态持久化、断点和恢复是怎么实现的

### [第 3 周 · Dify / n8n 低代码工作流](agent/agent-3.md)

- [Dify 文档](https://docs.dify.ai)：Dify 工作流和 API 文档
- 本仓库：[国内平台专章 2 · 扣子工作流](../docs/cn-stack/cn-2.md)：扣子工作流的搭建、测试和 API 调用
- 本仓库：[模板 coze-workflow](../templates/coze-workflow/)：一个可以照着搭的工作流说明，和从代码里调用它的脚本

### [第 4 周 · 任务拆解与规划](agent/agent-4.md)

- [Building effective agents（Anthropic）](https://www.anthropic.com/engineering/building-effective-agents)：「Orchestrator-workers」一节：子任务事先不确定时怎么拆
- [How we built our multi-agent research system（Anthropic）](https://www.anthropic.com/engineering/multi-agent-research-system)：一个真实的生产系统怎么做任务拆解和分派

### [第 5 周 · 记忆与上下文管理](agent/agent-5.md)

- [Effective context engineering for AI agents（Anthropic）](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)：上下文越长、回忆越不准的问题，以及压缩、笔记、子 Agent 三种对策

### [第 6 周 · 多 Agent 协作](agent/agent-6.md)

- [How we built our multi-agent research system（Anthropic）](https://www.anthropic.com/engineering/multi-agent-research-system)：多 Agent 什么时候值得用：收益、代价（token 消耗大幅增加）和工程坑
- [Building effective agents（Anthropic）](https://www.anthropic.com/engineering/building-effective-agents)：多 Agent 之前，先确认单个 Agent 或固定工作流是否已经够用

### [第 7 周 · 接入企业入口](agent/agent-7.md)

- [飞书 · 自定义机器人使用指南](https://open.feishu.cn/document/client-docs/bot-v3/add-custom-bot)：飞书群机器人：webhook、消息格式、签名校验
- [企业微信 · 群机器人配置说明](https://developer.work.weixin.qq.com/document/path/91770)：企业微信群机器人的做法几乎一样
- 本仓库：[模板 feishu-bot](../templates/feishu-bot/)：带签名校验、自动截断的推送脚本

### [第 8 周 · 人机协同 HITL](agent/agent-8.md)

- [LangGraph · Interrupts（人工介入与断点恢复）](https://docs.langchain.com/oss/python/langgraph/interrupts)：在流程中途暂停、等人确认后再继续的实现方式
- [Building effective agents（Anthropic）](https://www.anthropic.com/engineering/building-effective-agents)：什么时候该在关键节点加人工检查

### [第 9 周 · Agent 评测与可观测](agent/agent-9.md)

- [Langfuse 文档（开源的 LLM 追踪、评测、Prompt 管理）](https://langfuse.com/docs)：开源的追踪和评测平台，可以自己部署
- [Writing effective tools for agents（Anthropic）](https://www.anthropic.com/engineering/writing-tools-for-agents)：用评测来改进工具和 Agent 的完整流程

### [第 10 周 · 失败恢复与自纠错](agent/agent-10.md)

- [超时、重试和抖动回退（Amazon Builders' Library 中文版）](https://aws.amazon.com/cn/builders-library/timeouts-retries-and-backoff-with-jitter/)：超时、重试、指数退避加随机抖动，为什么缺一不可
- [Designing robust and predictable APIs with idempotency（Stripe）](https://stripe.com/blog/idempotency)：幂等键：让重试不会造成重复操作

### [第 11 周 · 浏览器操作 Agent](agent/agent-11.md)

- [Playwright for Python](https://playwright.dev/python/docs/intro)：浏览器自动化的主流工具
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)：让 Agent 操作网页之前，先看看它可能被网页内容带偏的风险

### [第 12 周 · Agent 综合实战](agent/agent-12.md)

- [Building effective agents（Anthropic）](https://www.anthropic.com/engineering/building-effective-agents)：附录里有两个 Agent 在真实业务中落地的例子
- 本仓库：[国内平台专章 5 · 综合实战](../docs/cn-stack/cn-5.md)：一个可以直接当本课结业项目的完整练习
- 本仓库：[模板 return-report](../templates/return-report/)：每周跑一次的退货原因分类和报告

## 后端与部署

### [第 1 周 · Python 工程基础](backend/backend-1.md)

- [十二要素应用（The Twelve-Factor App 中文版）](https://12factor.net/zh_cn/)：代码库、依赖、配置怎么管，才方便部署到任何环境

### [第 2 周 · FastAPI 入门](backend/backend-2.md)

- [FastAPI 中文教程](https://fastapi.tiangolo.com/zh/tutorial/)：官方中文教程，每个例子都能直接运行

### [第 3 周 · 数据库与 ORM](backend/backend-3.md)

- [Alembic Tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html)：SQLAlchemy 项目的表结构迁移工具
- [FastAPI 中文教程](https://fastapi.tiangolo.com/zh/tutorial/)：教程里有接入 SQL 数据库的章节

### [第 4 周 · 登录与权限](backend/backend-4.md)

- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)：密码怎么哈希、加盐，哪些算法不能用
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)：登录、会话、找回密码的安全要点

### [第 5 周 · 文件上传与对象存储](backend/backend-5.md)

- [FastAPI 中文教程](https://fastapi.tiangolo.com/zh/tutorial/)：教程里有处理文件上传的章节
- [十二要素应用（The Twelve-Factor App 中文版）](https://12factor.net/zh_cn/)：第四条「把后端服务当作附加资源」：对象存储也应该能随时替换

### [第 6 周 · 异步任务与定时任务](backend/backend-6.md)

- [超时、重试和抖动回退（Amazon Builders' Library 中文版）](https://aws.amazon.com/cn/builders-library/timeouts-retries-and-backoff-with-jitter/)：后台任务失败重试怎么做才不会把下游压垮
- [Google SRE Book 目录](https://sre.google/sre-book/table-of-contents/)：第 24 章讲分布式环境下的定时任务

### [第 7 周 · Docker 打包](backend/backend-7.md)

- [Docker Compose Quickstart](https://docs.docker.com/compose/gettingstarted/)：用 Compose 一条命令起多个服务
- [十二要素应用（The Twelve-Factor App 中文版）](https://12factor.net/zh_cn/)：第三条「在环境中存储配置」：密钥不进镜像

### [第 8 周 · 云服务器部署](backend/backend-8.md)

- [十二要素应用（The Twelve-Factor App 中文版）](https://12factor.net/zh_cn/)：端口绑定、日志、开发和线上环境保持一致
- [Docker Compose Quickstart](https://docs.docker.com/compose/gettingstarted/)：部署到云服务器时，同一份 compose 文件可以直接复用

### [第 9 周 · API 对接客户系统](backend/backend-9.md)

- [Designing robust and predictable APIs with idempotency（Stripe）](https://stripe.com/blog/idempotency)：对外 API 的幂等设计
- [超时、重试和抖动回退（Amazon Builders' Library 中文版）](https://aws.amazon.com/cn/builders-library/timeouts-retries-and-backoff-with-jitter/)：调用方的超时和重试策略

### [第 10 周 · 监控、备份与排障](backend/backend-10.md)

- [Monitoring Distributed Systems（Google SRE Book 第 6 章）](https://sre.google/sre-book/monitoring-distributed-systems/)：该监控什么、什么情况才值得半夜叫醒人
- [Google SRE Book 目录](https://sre.google/sre-book/table-of-contents/)：第 15 章讲复盘文化：怎么写一份不甩锅的故障复盘

### [第 11 周 · 性能与成本优化](backend/backend-11.md)

- [Google SRE Book 目录](https://sre.google/sre-book/table-of-contents/)：第 21、22 章讲过载处理和级联故障

### [第 12 周 · 后端综合实战](backend/backend-12.md)

- [十二要素应用（The Twelve-Factor App 中文版）](https://12factor.net/zh_cn/)：上线前对照检查一遍
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)：鉴权部分的检查清单

## 业务与沟通

### [第 1 周 · 需求挖掘访谈](biz/biz-1.md)

- 书：Rob Fitzpatrick《The Mom Test》：怎么问问题，才能让客户说真话而不是客套话
- 本仓库：[业务模板 · 访谈记录](../templates/biz/interview-notes.md)：访谈当天就填好的记录模板

### [第 2 周 · 问题定义与范围](biz/biz-2.md)

- 书：Colin Bryar、Bill Carr《Working Backwards》：亚马逊先写新闻稿和 FAQ、再动手做的方法，适合练问题定义
- 本仓库：[业务模板 · 一页纸问题定义](../templates/biz/problem-definition.md)：一页纸问题定义模板，写清楚做什么、不做什么

### [第 3 周 · 价值与 ROI 测算](biz/biz-3.md)

- 本仓库：[业务模板 · ROI 测算表](../templates/biz/roi.md)：带公式和算例的 ROI 测算表
- 本仓库：[国内平台专章 3 · 火山方舟（含成本算法）](../docs/cn-stack/cn-3.md)：模型调用成本怎么估

### [第 4 周 · 方案一页纸](biz/biz-4.md)

- 书：芭芭拉·明托《金字塔原理》：结论先行、以上统下，一页纸方案的写作基本功
- 本仓库：[业务模板 · 一页纸方案](../templates/biz/one-pager.md)：一页纸方案模板

### [第 5 周 · 报价与商务模式](biz/biz-5.md)

- 书：Madhavan Ramanujam《Monetizing Innovation》：先定价再做产品，讲清楚分档报价的设计
- 本仓库：[业务模板 · 三档报价](../templates/biz/pricing.md)：三档报价和付款节奏模板

### [第 6 周 · 给一线讲用法](biz/biz-6.md)

- [《前线部署工程师》（范冰，免费在线阅读）](https://github.com/xdash/FDE-the-Guidance-Book-of-Forward-Deployed-Engineer)：中文的 FDE 入门书，梳理了这个岗位在客户现场的工作方式
- 本仓库：[面试准备 · 题库](../interview/question-bank.md)：题库第 29 题：一线不愿意用你的系统怎么办

### [第 7 周 · 异议处理](biz/biz-7.md)

- 书：Neil Rackham《SPIN Selling》：大单销售里怎么提问、怎么处理异议
- 本仓库：[面试准备 · 题库](../interview/question-bank.md)：题库第 28 题：客户说「太贵了」怎么回应

### [第 8 周 · 竞品与替代方案](biz/biz-8.md)

- 书：April Dunford《Obviously Awesome》：怎么和替代方案比较、讲清楚差异化定位
- 本仓库：[面试准备 · 现场 case 演练](../interview/case-drills.md)：现场 case 演练里，每个场景都要和「不做」「雇人做」比

### [第 9 周 · 试点 Pilot 设计](biz/biz-9.md)

- 本仓库：[业务模板 · 试点计划](../templates/biz/pilot-plan.md)：试点计划模板：范围、成功标准、转正和退出条件
- 本仓库：[真实案例 01：跨境卖家退货原因周报](../cases/01-cross-border-return-report.md)：一个正在验证中的真实案例，先验证再写需求文档

### [第 10 周 · 上线陪跑与复盘](biz/biz-10.md)

- 本仓库：[业务模板 · 上线复盘](../templates/biz/retro.md)：上线复盘模板，第一行就是使用率
- 本仓库：[真实案例 01：跨境卖家退货原因周报](../cases/01-cross-border-return-report.md)：看一个真实项目怎么记录进展和数字

### [第 11 周 · 案例包装](biz/biz-11.md)

- 本仓库：[案例模板](../cases/template.md)：案例一页纸模板，数字没测出来就写「待测」
- 本仓库：[真实案例 01：跨境卖家退货原因周报](../cases/01-cross-border-return-report.md)：一个按这个模板写的真实案例

### [第 12 周 · FDE 综合演练](biz/biz-12.md)

- 本仓库：[面试准备 · 现场 case 演练](../interview/case-drills.md)：6 个现场 case 场景、30 分钟答题结构和评分表
- [What are Forward Deployed Engineers（The Pragmatic Engineer）](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)：FDE 在客户现场的真实工作方式

## 企业系统对接

### [第 13 周 · 企业系统地图：ERP、CRM、OA 各管什么](enterprise/enterprise-1.md)

- [roadmap.sh · Forward Deployed Engineer](https://roadmap.sh/forward-deployed-engineer)：FDE 路线图里「接入客户系统」「处理真实世界的脏数据」等节点
- [What are Forward Deployed Engineers（The Pragmatic Engineer）](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers)：FDE 进入客户现场后，第一周通常在做什么

### [第 14 周 · 企业微信 / 飞书 / 钉钉开放平台](enterprise/enterprise-2.md)

- [飞书 · 自定义机器人使用指南](https://open.feishu.cn/document/client-docs/bot-v3/add-custom-bot)：飞书群机器人的接入方式
- [企业微信 · 群机器人配置说明](https://developer.work.weixin.qq.com/document/path/91770)：企业微信群机器人的接入方式
- 本仓库：[国内平台专章 4 · 飞书](../docs/cn-stack/cn-4.md)：群机器人和应用机器人的区别，以及什么时候用哪个

### [第 15 周 · SSO 单点登录与组织权限同步](enterprise/enterprise-3.md)

- [OAuth 2 Simplified（Aaron Parecki）](https://aaronparecki.com/oauth-2-simplified/)：OAuth 2.0 各种授权流程的通俗讲解
- [An Illustrated Guide to OAuth and OpenID Connect（Okta）](https://developer.okta.com/blog/2019/10/21/illustrated-guide-to-OAuth-and-oidc)：图解 OAuth 和 OIDC 的区别：一个管授权，一个管登录

### [第 16 周 · 没有 API 的老系统怎么对接](enterprise/enterprise-4.md)

- [Playwright for Python](https://playwright.dev/python/docs/intro)：实在没有接口时，浏览器自动化是最后的办法，先弄清它的边界
- [roadmap.sh · Forward Deployed Engineer](https://roadmap.sh/forward-deployed-engineer)：路线图里关于对接客户老系统的节点

### [第 17 周 · 数据同步、幂等与对账](enterprise/enterprise-5.md)

- [Designing robust and predictable APIs with idempotency（Stripe）](https://stripe.com/blog/idempotency)：幂等键的设计，同步任务重复跑也不会出错
- [超时、重试和抖动回退（Amazon Builders' Library 中文版）](https://aws.amazon.com/cn/builders-library/timeouts-retries-and-backoff-with-jitter/)：同步失败后怎么重试才安全

### [第 18 周 · 企业对接综合实战](enterprise/enterprise-6.md)

- [飞书 · 自定义机器人使用指南](https://open.feishu.cn/document/client-docs/bot-v3/add-custom-bot)：入口部分
- [OAuth 2 Simplified（Aaron Parecki）](https://aaronparecki.com/oauth-2-simplified/)：身份部分

## 数据安全与合规

### [第 13 周 · 数据分级与最小权限](security/security-1.md)

- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)：LLM 应用的十大安全风险，其中包括敏感信息泄露
- 本仓库：[面试准备 · 题库](../interview/question-bank.md)：题库第 23 题：为什么权限要在召回阶段过滤

### [第 14 周 · 敏感数据识别、脱敏与加密](security/security-2.md)

- [Microsoft Presidio（敏感信息识别与脱敏框架）](https://microsoft.github.io/presidio/)：开源的敏感信息识别和脱敏框架，可以自定义识别规则
- 本仓库：[模板 pii-mask](../templates/pii-mask/)：手机号、身份证、银行卡、邮箱的识别与脱敏，可还原
- [《中华人民共和国个人信息保护法》全文（网信办）](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm)：敏感个人信息的处理规则

### [第 15 周 · 提示注入与工具越权防护](security/security-3.md)

- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)：第一条风险就是提示注入
- 本仓库：[模板 injection-tests](../templates/injection-tests/)：10 条攻击话术 + 自动判定，防护前后各跑一次

### [第 16 周 · 合规基础：个保法与数据出境](security/security-4.md)

- [《中华人民共和国个人信息保护法》全文（网信办）](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm)：个人信息保护法全文，重点看第二章和第三章（跨境提供）
- [《生成式人工智能服务管理暂行办法》全文（网信办）](https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm)：面向公众提供生成式 AI 服务时的要求

### [第 17 周 · 审计日志与事故响应](security/security-5.md)

- [Langfuse 文档（开源的 LLM 追踪、评测、Prompt 管理）](https://langfuse.com/docs)：全链路追踪记录可以直接用来回答「谁在什么时候问了什么」
- [Google SRE Book 目录](https://sre.google/sre-book/table-of-contents/)：第 14 章讲事故管理，第 15 章讲复盘

### [第 18 周 · 安全评审演练](security/security-6.md)

- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)：安全问卷里 AI 相关的题，大多能对应到这十项风险
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)：传统的鉴权问题照样会被问到

## 模型运维 LLMOps

### [第 13 周 · 上线监控：质量、延迟、成本、错误率](llmops/llmops-1.md)

- [Monitoring Distributed Systems（Google SRE Book 第 6 章）](https://sre.google/sre-book/monitoring-distributed-systems/)：延迟、流量、错误、饱和度四个黄金信号，同样适用于 AI 服务
- [Langfuse 文档（开源的 LLM 追踪、评测、Prompt 管理）](https://langfuse.com/docs)：质量、成本、延迟的看板和告警

### [第 14 周 · 成本治理与模型路由](llmops/llmops-2.md)

- [LiteLLM · Router（负载均衡、路由、预算）](https://docs.litellm.ai/docs/routing)：开源网关：按模型路由、设预算、限流
- [Building effective agents（Anthropic）](https://www.anthropic.com/engineering/building-effective-agents)：「Routing」一节：按难度分配大小模型

### [第 15 周 · 版本管理、灰度与回滚](llmops/llmops-3.md)

- [Langfuse 文档（开源的 LLM 追踪、评测、Prompt 管理）](https://langfuse.com/docs)：Prompt 版本管理，支持一键发布和回滚
- [Your AI Product Needs Evals（Hamel Husain）](https://hamel.dev/blog/posts/evals/)：每次改动都要跑回归评测

### [第 16 周 · 故障降级与兜底](llmops/llmops-4.md)

- [LiteLLM · Fallbacks（模型故障切换）](https://docs.litellm.ai/docs/proxy/reliability)：主模型出错时自动切换到备用模型
- [超时、重试和抖动回退（Amazon Builders' Library 中文版）](https://aws.amazon.com/cn/builders-library/timeouts-retries-and-backoff-with-jitter/)：重试和退避的基本功

### [第 17 周 · Badcase 回流与迭代闭环](llmops/llmops-5.md)

- [Your AI Product Needs Evals（Hamel Husain）](https://hamel.dev/blog/posts/evals/)：从错误分析出发建评测集
- 本仓库：[模板 rag-eval](../templates/rag-eval/)：把 badcase 加进 golden.jsonl，重跑看分数变化

### [第 18 周 · LLMOps 综合演习](llmops/llmops-6.md)

- [Google SRE Book 目录](https://sre.google/sre-book/table-of-contents/)：第 13–15 章：应急响应、事故管理和复盘
- [Monitoring Distributed Systems（Google SRE Book 第 6 章）](https://sre.google/sre-book/monitoring-distributed-systems/)：演习前先确认告警真的能送达

## 行业业务

### [第 13 周 · 行业流程拆解法](industry/industry-1.md)

- 本仓库：[业务模板 · 访谈记录](../templates/biz/interview-notes.md)：访谈提纲可以直接复用
- [《前线部署工程师》（范冰，免费在线阅读）](https://github.com/xdash/FDE-the-Guidance-Book-of-Forward-Deployed-Engineer)：梳理了 FDE 的来龙去脉和国内外实践者的经验，换行业时也用得上

### [第 14 周 · 零售与电商场景](industry/industry-2.md)

- 本仓库：[模板 return-report](../templates/return-report/)：零售电商里一个能量化的 AI 切入点：退货原因分析
- 本仓库：[真实案例 01：跨境卖家退货原因周报](../cases/01-cross-border-return-report.md)：这个切入点在真实客户身上的验证过程

### [第 15 周 · 制造与供应链场景](industry/industry-3.md)

- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR)：质检单、纸质报告数字化的常用工具
- 本仓库：[面试准备 · 现场 case 演练](../interview/case-drills.md)：现场 case 演练第 3 个场景就是工厂质检报告

### [第 16 周 · 金融、医疗等强监管场景](industry/industry-4.md)

- [《生成式人工智能服务管理暂行办法》全文（网信办）](https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm)：生成式 AI 服务的基本合规要求
- [《中华人民共和国个人信息保护法》全文（网信办）](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm)：金融、医疗数据大多属于敏感个人信息

### [第 17 周 · 政企与服务业场景](industry/industry-5.md)

- 本仓库：[模板 rag-eval](../templates/rag-eval/)：知识库问答的评测方法，验收指标可以直接沿用
- [vLLM · OpenAI-Compatible Server](https://docs.vllm.ai/en/stable/serving/openai_compatible_server/)：政企客户常见的私有化部署诉求
- 本仓库：[面试准备 · 现场 case 演练](../interview/case-drills.md)：现场 case 演练第 6 个场景是政务服务窗口

### [第 18 周 · 行业方案综合实战](industry/industry-6.md)

- 本仓库：[面试准备 · 现场 case 演练](../interview/case-drills.md)：30 分钟陈述结构和评分表
- 本仓库：[业务模板 · 一页纸方案](../templates/biz/one-pager.md)：方案文档可以从一页纸方案扩展

"""给 docs/ 下每一课追加「延伸资源」小节，并生成 docs/resources.md 总表。

所有外部链接都在 2026-12 人工核实过可以访问。重复运行是安全的：已有「延伸资源」小节的课会被整体替换。

用法：python scripts/add_resources.py
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

# ---------- 外部资源（已核实） ----------
X = {
    "anth_agents": ("Building effective agents（Anthropic）", "https://www.anthropic.com/engineering/building-effective-agents"),
    "anth_ctx_retrieval": ("Introducing Contextual Retrieval（Anthropic）", "https://www.anthropic.com/engineering/contextual-retrieval"),
    "anth_ctx_eng": ("Effective context engineering for AI agents（Anthropic）", "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"),
    "anth_multi": ("How we built our multi-agent research system（Anthropic）", "https://www.anthropic.com/engineering/multi-agent-research-system"),
    "anth_tools": ("Writing effective tools for agents（Anthropic）", "https://www.anthropic.com/engineering/writing-tools-for-agents"),
    "claude_prompt": ("Prompt engineering overview（Claude 文档）", "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview"),
    "claude_ctx_cookbook": ("Enhancing RAG with contextual retrieval（Claude Cookbook）", "https://platform.claude.com/cookbook/capabilities-contextual-embeddings-guide"),
    "oai_struct": ("Structured model outputs（OpenAI 文档）", "https://developers.openai.com/api/docs/guides/structured-outputs"),
    "oai_fc": ("Function calling（OpenAI 文档）", "https://developers.openai.com/api/docs/guides/function-calling"),
    "ark_openai": ("火山方舟 · 兼容 OpenAI SDK", "https://www.volcengine.com/docs/82379/1330626"),
    "pgvector": ("pgvector", "https://github.com/pgvector/pgvector"),
    "flagemb": ("FlagEmbedding（BGE 向量与重排模型）", "https://github.com/FlagOpen/FlagEmbedding"),
    "hamel": ("Your AI Product Needs Evals（Hamel Husain）", "https://hamel.dev/blog/posts/evals/"),
    "langgraph": ("LangGraph", "https://github.com/langchain-ai/langgraph"),
    "langgraph_interrupts": ("LangGraph · Interrupts（人工介入与断点恢复）", "https://docs.langchain.com/oss/python/langgraph/interrupts"),
    "dify": ("Dify 文档", "https://docs.dify.ai"),
    "cozepy": ("扣子官方 Python SDK（coze-py）", "https://github.com/coze-dev/coze-py"),
    "aws_backoff": ("超时、重试和抖动回退（Amazon Builders' Library 中文版）", "https://aws.amazon.com/cn/builders-library/timeouts-retries-and-backoff-with-jitter/"),
    "stripe_idem": ("Designing robust and predictable APIs with idempotency（Stripe）", "https://stripe.com/blog/idempotency"),
    "owasp_llm": ("OWASP Top 10 for LLM Applications", "https://genai.owasp.org/llm-top-10/"),
    "owasp_pw": ("OWASP Password Storage Cheat Sheet", "https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html"),
    "owasp_auth": ("OWASP Authentication Cheat Sheet", "https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html"),
    "presidio": ("Microsoft Presidio（敏感信息识别与脱敏框架）", "https://microsoft.github.io/presidio/"),
    "pipl": ("《中华人民共和国个人信息保护法》全文（网信办）", "https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm"),
    "genai_rules": ("《生成式人工智能服务管理暂行办法》全文（网信办）", "https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm"),
    "fastapi": ("FastAPI 中文教程", "https://fastapi.tiangolo.com/zh/tutorial/"),
    "alembic": ("Alembic Tutorial", "https://alembic.sqlalchemy.org/en/latest/tutorial.html"),
    "compose": ("Docker Compose Quickstart", "https://docs.docker.com/compose/gettingstarted/"),
    "sre_monitor": ("Monitoring Distributed Systems（Google SRE Book 第 6 章）", "https://sre.google/sre-book/monitoring-distributed-systems/"),
    "sre_toc": ("Google SRE Book 目录", "https://sre.google/sre-book/table-of-contents/"),
    "twelve": ("十二要素应用（The Twelve-Factor App 中文版）", "https://12factor.net/zh_cn/"),
    "oauth": ("OAuth 2 Simplified（Aaron Parecki）", "https://aaronparecki.com/oauth-2-simplified/"),
    "okta_oidc": ("An Illustrated Guide to OAuth and OpenID Connect（Okta）", "https://developer.okta.com/blog/2019/10/21/illustrated-guide-to-OAuth-and-oidc"),
    "feishu_bot": ("飞书 · 自定义机器人使用指南", "https://open.feishu.cn/document/client-docs/bot-v3/add-custom-bot"),
    "wecom_bot": ("企业微信 · 群机器人配置说明", "https://developer.work.weixin.qq.com/document/path/91770"),
    "langfuse": ("Langfuse 文档（开源的 LLM 追踪、评测、Prompt 管理）", "https://langfuse.com/docs"),
    "litellm_routing": ("LiteLLM · Router（负载均衡、路由、预算）", "https://docs.litellm.ai/docs/routing"),
    "litellm_fallback": ("LiteLLM · Fallbacks（模型故障切换）", "https://docs.litellm.ai/docs/proxy/reliability"),
    "paddleocr": ("PaddleOCR", "https://github.com/PaddlePaddle/PaddleOCR"),
    "mineru": ("MinerU（PDF 转 Markdown/JSON）", "https://github.com/opendatalab/MinerU"),
    "vllm": ("vLLM · OpenAI-Compatible Server", "https://docs.vllm.ai/en/stable/serving/openai_compatible_server/"),
    "playwright": ("Playwright for Python", "https://playwright.dev/python/docs/intro"),
    "pragmatic_fde": ("What are Forward Deployed Engineers（The Pragmatic Engineer）", "https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers"),
    "roadmap_sh": ("roadmap.sh · Forward Deployed Engineer", "https://roadmap.sh/forward-deployed-engineer"),
    "fde_book": ("《前线部署工程师》（范冰，免费在线阅读）", "https://github.com/xdash/FDE-the-Guidance-Book-of-Forward-Deployed-Engineer"),
}

# ---------- 书（不放链接） ----------
B = {
    "mom_test": "Rob Fitzpatrick《The Mom Test》：怎么问问题，才能让客户说真话而不是客套话",
    "working_backwards": "Colin Bryar、Bill Carr《Working Backwards》：亚马逊先写新闻稿和 FAQ、再动手做的方法，适合练问题定义",
    "pyramid": "芭芭拉·明托《金字塔原理》：结论先行、以上统下，一页纸方案的写作基本功",
    "monetizing": "Madhavan Ramanujam《Monetizing Innovation》：先定价再做产品，讲清楚分档报价的设计",
    "spin": "Neil Rackham《SPIN Selling》：大单销售里怎么提问、怎么处理异议",
    "obviously_awesome": "April Dunford《Obviously Awesome》：怎么和替代方案比较、讲清楚差异化定位",
}

# ---------- 仓库内资源（相对仓库根目录） ----------
R = {
    "t_ark": ("模板 ark-quickstart", "templates/ark-quickstart/"),
    "t_rag": ("模板 rag-eval", "templates/rag-eval/"),
    "t_return": ("模板 return-report", "templates/return-report/"),
    "t_coze": ("模板 coze-workflow", "templates/coze-workflow/"),
    "t_feishu": ("模板 feishu-bot", "templates/feishu-bot/"),
    "t_pii": ("模板 pii-mask", "templates/pii-mask/"),
    "t_inject": ("模板 injection-tests", "templates/injection-tests/"),
    "b_interview": ("业务模板 · 访谈记录", "templates/biz/interview-notes.md"),
    "b_problem": ("业务模板 · 一页纸问题定义", "templates/biz/problem-definition.md"),
    "b_roi": ("业务模板 · ROI 测算表", "templates/biz/roi.md"),
    "b_onepager": ("业务模板 · 一页纸方案", "templates/biz/one-pager.md"),
    "b_pricing": ("业务模板 · 三档报价", "templates/biz/pricing.md"),
    "b_pilot": ("业务模板 · 试点计划", "templates/biz/pilot-plan.md"),
    "b_retro": ("业务模板 · 上线复盘", "templates/biz/retro.md"),
    "case01": ("真实案例 01：跨境卖家退货原因周报", "cases/01-cross-border-return-report.md"),
    "case_tpl": ("案例模板", "cases/template.md"),
    "drills": ("面试准备 · 现场 case 演练", "interview/case-drills.md"),
    "qbank": ("面试准备 · 题库", "interview/question-bank.md"),
    "cn2": ("国内平台专章 2 · 扣子工作流", "docs/cn-stack/cn-2.md"),
    "cn3": ("国内平台专章 3 · 火山方舟（含成本算法）", "docs/cn-stack/cn-3.md"),
    "cn4": ("国内平台专章 4 · 飞书", "docs/cn-stack/cn-4.md"),
    "cn5": ("国内平台专章 5 · 综合实战", "docs/cn-stack/cn-5.md"),
}

# 每课：(资源键, 一句话说明)
M: dict[str, list[tuple[str, str]]] = {
    "llm-1": [("oai_struct", "结构化输出和 JSON 模式的区别、怎么处理拒答和输出被截断"),
              ("ark_openai", "用火山方舟调用豆包等模型，改 base_url 就能接上"),
              ("t_ark", "需求抽成 JSON + 解析失败自动重试，可以直接当本课作业的起点")],
    "llm-2": [("claude_prompt", "提示词工程的总览，从什么时候该改提示词讲起"),
              ("anth_ctx_eng", "从「写提示词」到「管理上下文」：什么该塞进去、什么该砍掉")],
    "llm-3": [("pgvector", "已经在用 Postgres 时最省事的向量检索方案"),
              ("anth_ctx_retrieval", "前半部分讲了向量检索和 BM25 各自擅长什么"),
              ("t_rag", "离线就能跑的检索评测，能看到关键词检索在哪些问题上失手")],
    "llm-4": [("anth_ctx_retrieval", "切片丢了上下文会怎样，以及给每个切片补上下文的做法"),
              ("claude_ctx_cookbook", "上面这篇文章的完整代码实现"),
              ("t_rag", "对比「每段单独成块」和「每块加上标题」两种切法的命中率")],
    "llm-5": [("anth_ctx_retrieval", "BM25 + 向量混合检索，再加重排，错误率能降多少"),
              ("flagemb", "BGE 系列向量和重排模型，中文效果好，可以本地部署"),
              ("t_rag", "BM25、向量、混合检索（RRF）放在同一张表里对比")],
    "llm-6": [("oai_fc", "工具调用的完整流程和定义工具的最佳实践"),
              ("anth_tools", "工具该怎么设计、怎么写描述，模型才用得对")],
    "llm-7": [("anth_agents", "其中「Routing」一节讲了简单问题走小模型、难题走大模型"),
              ("cn3", "按 token 估算月成本的公式和算例"),
              ("b_roi", "把成本放进 ROI 表，跟老板讲清楚多久回本")],
    "llm-8": [("hamel", "怎么搭一套真正能改进产品的评测，从单元测试到人工评审"),
              ("t_rag", "黄金测试集 + 两版分数对比表的现成例子")],
    "llm-9": [("langfuse", "全链路追踪：每次回答召回了什么、模型看到了什么"),
              ("t_rag", "黄金集后 10 题故意和原文用词不同，可以拿来测拒答和兜底")],
    "llm-10": [("paddleocr", "中文 OCR 和文档解析，图片、扫描件转成结构化数据"),
               ("mineru", "复杂版面的 PDF 转 Markdown/JSON，做 RAG 前的预处理")],
    "llm-11": [("vllm", "自己部署开源模型并提供 OpenAI 兼容接口，数据不出域"),
               ("pipl", "做数据流图前先看一遍个人信息处理的基本规则"),
               ("t_pii", "数据进模型之前的脱敏函数")],
    "llm-12": [("anth_agents", "先用最简单的方案，确实需要时再加复杂度"),
               ("hamel", "评测报告该写什么"),
               ("cn5", "一个完整的端到端交付练习，可以直接拿来当本课题目")],
    "agent-1": [("anth_agents", "增强型 LLM、工作流、Agent 三层概念，以及什么时候该用 Agent"),
                ("anth_ctx_eng", "把 Agent 定义为「在循环里自主调用工具的 LLM」，并讲了长任务的上下文管理")],
    "agent-2": [("langgraph", "LangGraph 源码和示例"),
                ("langgraph_interrupts", "状态持久化、断点和恢复是怎么实现的")],
    "agent-3": [("dify", "Dify 工作流和 API 文档"),
                ("cn2", "扣子工作流的搭建、测试和 API 调用"),
                ("t_coze", "一个可以照着搭的工作流说明，和从代码里调用它的脚本")],
    "agent-4": [("anth_agents", "「Orchestrator-workers」一节：子任务事先不确定时怎么拆"),
                ("anth_multi", "一个真实的生产系统怎么做任务拆解和分派")],
    "agent-5": [("anth_ctx_eng", "上下文越长、回忆越不准的问题，以及压缩、笔记、子 Agent 三种对策")],
    "agent-6": [("anth_multi", "多 Agent 什么时候值得用：收益、代价（token 消耗大幅增加）和工程坑"),
                ("anth_agents", "多 Agent 之前，先确认单个 Agent 或固定工作流是否已经够用")],
    "agent-7": [("feishu_bot", "飞书群机器人：webhook、消息格式、签名校验"),
                ("wecom_bot", "企业微信群机器人的做法几乎一样"),
                ("t_feishu", "带签名校验、自动截断的推送脚本")],
    "agent-8": [("langgraph_interrupts", "在流程中途暂停、等人确认后再继续的实现方式"),
                ("anth_agents", "什么时候该在关键节点加人工检查")],
    "agent-9": [("langfuse", "开源的追踪和评测平台，可以自己部署"),
                ("anth_tools", "用评测来改进工具和 Agent 的完整流程")],
    "agent-10": [("aws_backoff", "超时、重试、指数退避加随机抖动，为什么缺一不可"),
                 ("stripe_idem", "幂等键：让重试不会造成重复操作")],
    "agent-11": [("playwright", "浏览器自动化的主流工具"),
                 ("owasp_llm", "让 Agent 操作网页之前，先看看它可能被网页内容带偏的风险")],
    "agent-12": [("anth_agents", "附录里有两个 Agent 在真实业务中落地的例子"),
                 ("cn5", "一个可以直接当本课结业项目的完整练习"),
                 ("t_return", "每周跑一次的退货原因分类和报告")],
    "backend-1": [("twelve", "代码库、依赖、配置怎么管，才方便部署到任何环境")],
    "backend-2": [("fastapi", "官方中文教程，每个例子都能直接运行")],
    "backend-3": [("alembic", "SQLAlchemy 项目的表结构迁移工具"),
                  ("fastapi", "教程里有接入 SQL 数据库的章节")],
    "backend-4": [("owasp_pw", "密码怎么哈希、加盐，哪些算法不能用"),
                  ("owasp_auth", "登录、会话、找回密码的安全要点")],
    "backend-5": [("fastapi", "教程里有处理文件上传的章节"),
                  ("twelve", "第四条「把后端服务当作附加资源」：对象存储也应该能随时替换")],
    "backend-6": [("aws_backoff", "后台任务失败重试怎么做才不会把下游压垮"),
                  ("sre_toc", "第 24 章讲分布式环境下的定时任务")],
    "backend-7": [("compose", "用 Compose 一条命令起多个服务"),
                  ("twelve", "第三条「在环境中存储配置」：密钥不进镜像")],
    "backend-8": [("twelve", "端口绑定、日志、开发和线上环境保持一致"),
                  ("compose", "部署到云服务器时，同一份 compose 文件可以直接复用")],
    "backend-9": [("stripe_idem", "对外 API 的幂等设计"),
                  ("aws_backoff", "调用方的超时和重试策略")],
    "backend-10": [("sre_monitor", "该监控什么、什么情况才值得半夜叫醒人"),
                   ("sre_toc", "第 15 章讲复盘文化：怎么写一份不甩锅的故障复盘")],
    "backend-11": [("sre_toc", "第 21、22 章讲过载处理和级联故障")],
    "backend-12": [("twelve", "上线前对照检查一遍"),
                   ("owasp_auth", "鉴权部分的检查清单")],
    "biz-1": [("mom_test", None), ("b_interview", "访谈当天就填好的记录模板")],
    "biz-2": [("working_backwards", None), ("b_problem", "一页纸问题定义模板，写清楚做什么、不做什么")],
    "biz-3": [("b_roi", "带公式和算例的 ROI 测算表"),
              ("cn3", "模型调用成本怎么估")],
    "biz-4": [("pyramid", None), ("b_onepager", "一页纸方案模板")],
    "biz-5": [("monetizing", None), ("b_pricing", "三档报价和付款节奏模板")],
    "biz-6": [("fde_book", "中文的 FDE 入门书，梳理了这个岗位在客户现场的工作方式"),
              ("qbank", "题库第 29 题：一线不愿意用你的系统怎么办")],
    "biz-7": [("spin", None), ("qbank", "题库第 28 题：客户说「太贵了」怎么回应")],
    "biz-8": [("obviously_awesome", None), ("drills", "现场 case 演练里，每个场景都要和「不做」「雇人做」比")],
    "biz-9": [("b_pilot", "试点计划模板：范围、成功标准、转正和退出条件"),
              ("case01", "一个正在验证中的真实案例，先验证再写需求文档")],
    "biz-10": [("b_retro", "上线复盘模板，第一行就是使用率"),
               ("case01", "看一个真实项目怎么记录进展和数字")],
    "biz-11": [("case_tpl", "案例一页纸模板，数字没测出来就写「待测」"),
               ("case01", "一个按这个模板写的真实案例")],
    "biz-12": [("drills", "6 个现场 case 场景、30 分钟答题结构和评分表"),
               ("pragmatic_fde", "FDE 在客户现场的真实工作方式")],
    "enterprise-1": [("roadmap_sh", "FDE 路线图里「接入客户系统」「处理真实世界的脏数据」等节点"),
                     ("pragmatic_fde", "FDE 进入客户现场后，第一周通常在做什么")],
    "enterprise-2": [("feishu_bot", "飞书群机器人的接入方式"),
                     ("wecom_bot", "企业微信群机器人的接入方式"),
                     ("cn4", "群机器人和应用机器人的区别，以及什么时候用哪个")],
    "enterprise-3": [("oauth", "OAuth 2.0 各种授权流程的通俗讲解"),
                     ("okta_oidc", "图解 OAuth 和 OIDC 的区别：一个管授权，一个管登录")],
    "enterprise-4": [("playwright", "实在没有接口时，浏览器自动化是最后的办法，先弄清它的边界"),
                     ("roadmap_sh", "路线图里关于对接客户老系统的节点")],
    "enterprise-5": [("stripe_idem", "幂等键的设计，同步任务重复跑也不会出错"),
                     ("aws_backoff", "同步失败后怎么重试才安全")],
    "enterprise-6": [("feishu_bot", "入口部分"),
                     ("oauth", "身份部分")],
    "security-1": [("owasp_llm", "LLM 应用的十大安全风险，其中包括敏感信息泄露"),
                   ("qbank", "题库第 23 题：为什么权限要在召回阶段过滤")],
    "security-2": [("presidio", "开源的敏感信息识别和脱敏框架，可以自定义识别规则"),
                   ("t_pii", "手机号、身份证、银行卡、邮箱的识别与脱敏，可还原"),
                   ("pipl", "敏感个人信息的处理规则")],
    "security-3": [("owasp_llm", "第一条风险就是提示注入"),
                   ("t_inject", "10 条攻击话术 + 自动判定，防护前后各跑一次")],
    "security-4": [("pipl", "个人信息保护法全文，重点看第二章和第三章（跨境提供）"),
                   ("genai_rules", "面向公众提供生成式 AI 服务时的要求")],
    "security-5": [("langfuse", "全链路追踪记录可以直接用来回答「谁在什么时候问了什么」"),
                   ("sre_toc", "第 14 章讲事故管理，第 15 章讲复盘")],
    "security-6": [("owasp_llm", "安全问卷里 AI 相关的题，大多能对应到这十项风险"),
                   ("owasp_auth", "传统的鉴权问题照样会被问到")],
    "llmops-1": [("sre_monitor", "延迟、流量、错误、饱和度四个黄金信号，同样适用于 AI 服务"),
                 ("langfuse", "质量、成本、延迟的看板和告警")],
    "llmops-2": [("litellm_routing", "开源网关：按模型路由、设预算、限流"),
                 ("anth_agents", "「Routing」一节：按难度分配大小模型")],
    "llmops-3": [("langfuse", "Prompt 版本管理，支持一键发布和回滚"),
                 ("hamel", "每次改动都要跑回归评测")],
    "llmops-4": [("litellm_fallback", "主模型出错时自动切换到备用模型"),
                 ("aws_backoff", "重试和退避的基本功")],
    "llmops-5": [("hamel", "从错误分析出发建评测集"),
                 ("t_rag", "把 badcase 加进 golden.jsonl，重跑看分数变化")],
    "llmops-6": [("sre_toc", "第 13–15 章：应急响应、事故管理和复盘"),
                 ("sre_monitor", "演习前先确认告警真的能送达")],
    "industry-1": [("b_interview", "访谈提纲可以直接复用"),
                   ("fde_book", "梳理了 FDE 的来龙去脉和国内外实践者的经验，换行业时也用得上")],
    "industry-2": [("t_return", "零售电商里一个能量化的 AI 切入点：退货原因分析"),
                   ("case01", "这个切入点在真实客户身上的验证过程")],
    "industry-3": [("paddleocr", "质检单、纸质报告数字化的常用工具"),
                   ("drills", "现场 case 演练第 3 个场景就是工厂质检报告")],
    "industry-4": [("genai_rules", "生成式 AI 服务的基本合规要求"),
                   ("pipl", "金融、医疗数据大多属于敏感个人信息")],
    "industry-5": [("t_rag", "知识库问答的评测方法，验收指标可以直接沿用"),
                   ("vllm", "政企客户常见的私有化部署诉求"),
                   ("drills", "现场 case 演练第 6 个场景是政务服务窗口")],
    "industry-6": [("drills", "30 分钟陈述结构和评分表"),
                   ("b_onepager", "方案文档可以从一页纸方案扩展")],
}


def render_item(key: str, note: str | None, rel_root: str) -> str:
    if key in X:
        title, url = X[key]
        return f"- [{title}]({url})：{note}"
    if key in B:
        return f"- 书：{B[key]}"
    if key in R:
        title, path = R[key]
        return f"- 本仓库：[{title}]({rel_root}{path})：{note}"
    raise KeyError(key)


def section(lesson: str, rel_root: str) -> str:
    lines = ["## 延伸资源", ""] + [render_item(k, n, rel_root) for k, n in M[lesson]]
    return "\n".join(lines) + "\n"


def patch_lesson(path: Path) -> None:
    lesson = path.stem
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"\n## 延伸资源\n.*?(?=\n---\n)", "", text, flags=re.S)  # 幂等：先去掉旧的
    idx = text.rfind("\n---\n")
    if idx == -1:
        raise ValueError(f"{path} 找不到页脚分隔线")
    text = text[:idx].rstrip("\n") + "\n\n" + section(lesson, "../../") + text[idx:]
    path.write_text(text, encoding="utf-8")


TRACKS = [("llm", "LLM 落地"), ("agent", "Agent 与工作流"), ("backend", "后端与部署"), ("biz", "业务与沟通"),
          ("enterprise", "企业系统对接"), ("security", "数据安全与合规"), ("llmops", "模型运维 LLMOps"),
          ("industry", "行业业务")]


def lesson_title(path: Path) -> str:
    first = path.read_text(encoding="utf-8").split("\n", 1)[0]
    return first.lstrip("#").strip()


def write_index() -> None:
    out = ["# 延伸资源总表", "",
           "每一课末尾的「延伸资源」汇总在这里。外部链接以官方文档和一手资料为主，2026 年 12 月逐条核实过可以访问；"
           "发现失效或有更好的资料，欢迎[提 Issue](https://github.com/kevingithub/fde-roadmap/issues/new?template=resource.yml)。", ""]
    for track, name in TRACKS:
        out += [f"## {name}", ""]
        files = sorted((DOCS / track).glob(f"{track}-*.md"), key=lambda p: int(p.stem.split("-")[1]))
        for f in files:
            out.append(f"### [{lesson_title(f)}]({track}/{f.name})")
            out.append("")
            out += [render_item(k, n, "../") for k, n in M[f.stem]]
            out.append("")
    (DOCS / "resources.md").write_text("\n".join(out), encoding="utf-8")


def main() -> None:
    lessons = [p for track, _ in TRACKS for p in (DOCS / track).glob(f"{track}-*.md")]
    missing = sorted({p.stem for p in lessons} - set(M))
    extra = sorted(set(M) - {p.stem for p in lessons})
    if missing or extra:
        raise SystemExit(f"映射不完整：缺 {missing}，多 {extra}")
    for p in lessons:
        patch_lesson(p)
    write_index()
    print(f"已更新 {len(lessons)} 课，并生成 docs/resources.md")


if __name__ == "__main__":
    main()

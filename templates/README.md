# 可运行模板

路线里的动手任务，很多都可以从这里的模板起步。每个模板都**离线就能跑**（有 `--mock` 或 `--dry-run`），配了测试，复制一个文件夹就能拿去改。

| 模板 | 做什么 | 对应课程 | 依赖 |
| --- | --- | --- | --- |
| [return-report](return-report/) | 退货 / 差评 / 工单原文分类，生成每周产品问题报告 | LLM 1、Agent 12、行业 2、[真实案例 01](../cases/01-cross-border-return-report.md) | 无（真实分类需 `openai`） |
| [rag-eval](rag-eval/) | 30 题黄金集，对比 BM25、加标题上下文、向量、混合检索的命中率 | LLM 3、4、5、8 | 无（向量检索需 `openai`） |
| [ark-quickstart](ark-quickstart/) | 火山方舟调用 + 结构化抽取 + 解析失败重试 | LLM 1、国内平台 3 | `openai` |
| [coze-workflow](coze-workflow/) | 扣子工作流搭建说明 + 从代码调用已发布的工作流 | Agent 3、国内平台 1–2 | `cozepy` |
| [feishu-bot](feishu-bot/) | 推送消息和报告到飞书群（含签名校验） | Agent 7、国内平台 4 | 无 |
| [pii-mask](pii-mask/) | 手机号、身份证、银行卡、邮箱识别与脱敏，可还原 | 安全 2、LLM 11 | 无 |
| [injection-tests](injection-tests/) | 10 条提示注入攻击自测，统计被攻破几条 | 安全 3 | 无（测真实模型需 `openai`） |
| [biz](biz/) | 访谈记录、问题定义、ROI、方案、报价、试点、复盘 | 业务线 12 课 | — |

## 一键跑全部测试

```bash
pip install pytest
python -m pytest templates -q
```

## 约定

- **密钥只走环境变量**，代码里和仓库里都不出现。
- **模型接口统一用 OpenAI 兼容格式**：火山方舟、DeepSeek、OpenAI、自己部署的 vLLM，改 `*_BASE_URL` 就能换。
- **样例数据全部是虚构的**，文件名或 README 里会注明。换成客户数据之前，先看 [pii-mask](pii-mask/)。

代码部分采用 MIT 许可，见 [LICENSE-CODE](../LICENSE-CODE)。

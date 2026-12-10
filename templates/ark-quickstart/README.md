# 火山方舟快速上手（可运行模板）

用火山方舟调用豆包等模型：一个单轮对话，一个「把客户需求抽成 JSON」的结构化抽取（带解析失败重试）。

对应课程：[LLM 第 1 课 · API 与结构化输出](../../docs/llm/llm-1.md)、[国内平台专章第 3 课](../../docs/cn-stack/cn-3.md)。

## 准备

1. 在火山引擎控制台开通「火山方舟」，创建 API Key。
2. 在方舟控制台找到要用的模型，点「API 接入」，复制**模型 ID**。模型 ID 会随版本更新，以控制台为准，别照抄网上教程里的。

```bash
pip install -r requirements.txt
export ARK_API_KEY=你的key
export ARK_MODEL=控制台复制的模型ID
```

## 用法

```bash
python ark_chat.py chat "用一句话解释什么是 RAG"

python ark_chat.py extract --text "我们是做宠物用品的，客服每天要回 300 条消息，想下个月上线自动回复，预算 5 万以内"
# 输出：{"industry": "宠物用品", "pain_points": [...], "budget": "5 万以内", "deadline": "下个月"}

# 不调用接口，只看发出去的消息
python ark_chat.py extract --text "..." --dry-run
```

## 为什么要「解析失败重试」

不管提示词写得多严，模型偶尔还是会多输出一句「好的，以下是结果」，或者漏一个字段。`extract` 的做法是：

1. 先尝试从回复里取出 JSON（兼容代码块和前后多余文字）；
2. 检查字段齐不齐、类型对不对；
3. 不对就把错误原因告诉模型，让它重来，最多重试 2 次；
4. 还不行就明确报错，**不把半残的数据往下游传**。

这一套在交付里比「提示词写得多漂亮」更重要。

## 换成别的模型

方舟用的是 OpenAI 兼容接口，所以同一份代码改 `ARK_BASE_URL`、`ARK_API_KEY`、`ARK_MODEL` 就能换成 DeepSeek、OpenAI，或者你自己用 vLLM 部署的模型。

官方说明：[火山方舟 · 兼容 OpenAI SDK](https://www.volcengine.com/docs/82379/1330626)

## 测试

```bash
python -m pytest -q   # 离线，不调用接口
```

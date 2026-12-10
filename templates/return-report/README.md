# 退货原因周报（可运行模板）

把退货原因、差评、客服工单的原文自动分类，生成一份「每周产品问题报告」：哪个商品出了什么问题、占比多少、该做什么。

这是 [真实案例 01](../../cases/01-cross-border-return-report.md) 用的核心脚本，也可以直接拿来做这几课的动手任务：

- [LLM 第 1 课 · 结构化输出](../../docs/llm/llm-1.md)：`build_prompt` + `extract_json` + 失败重试
- [Agent 第 12 课 · 综合实战](../../docs/agent/agent-12.md)：每周跑一次、留数据
- [行业第 2 课 · 零售与电商](../../docs/industry/industry-2.md)：一个可量化的 AI 切入点
- [国内平台专章第 5 课](../../docs/cn-stack/cn-5.md)：扣子 + 方舟 + 飞书 串起来交付

## 30 秒跑起来（离线，不需要 API Key）

```bash
cd templates/return-report
python report.py --input sample_returns_synthetic.csv --mock --week 2026-W49
# 打开 report.md 看结果
```

`--mock` 用关键词规则分类，只是为了零门槛看效果。样例数据是虚构的（文件名带 `synthetic`），没有任何真实店铺或顾客信息。

## 换成大模型分类

```bash
pip install "openai>=1.0"
export LLM_API_KEY=你的key
export LLM_MODEL=控制台里复制的模型ID
# 可选：不填默认用火山方舟的 OpenAI 兼容地址
export LLM_BASE_URL=https://ark.cn-beijing.volces.com/api/v3
python report.py --input your_data.csv --week 2026-W49 --out report.md --json report.json
```

任何 OpenAI 兼容接口都能用（火山方舟、DeepSeek、OpenAI、自己用 vLLM 部署的模型），改 `LLM_BASE_URL` 就行。

## 输入格式

CSV，UTF-8，列名固定：

| 列 | 说明 |
| --- | --- |
| order_id | 订单号 |
| date | 日期，YYYY-MM-DD |
| sku | 商品编码 |
| product_name | 商品名 |
| channel | 来源：return（退货）/ review（差评）/ ticket（工单） |
| text | 原文 |

## 改成你的业务

- **类别**：改 `categories.json`。每个类别有名称、说明、关键词（只给 `--mock` 用）和建议动作。
- **「需要关注」的阈值**：改 `report.py` 顶部的 `FLAG_SHARE` 和 `FLAG_MIN_COUNT`。
- **评测**：交付前人工标 30–50 条，跑一遍对比准确率，错分的样本加进 prompt 的示例里（见 [LLM 第 8 课 · 评测入门](../../docs/llm/llm-8.md)）。

## 测试

```bash
python -m pytest -q
```

## 注意

- 顾客原文可能带手机号、地址等个人信息。发给外部模型之前先脱敏，可以用 [`pii-mask`](../pii-mask/) 模板。
- 关键词规则只是演示，真实交付请用大模型分类，并且做人工抽检。

# 飞书群机器人推送（可运行模板）

把任务结果（比如每周报告）推送到客户的飞书群里。只用 Python 标准库，复制就能用。

对应课程：[Agent 第 7 课 · 接入企业入口](../../docs/agent/agent-7.md)、[国内平台专章第 4 课](../../docs/cn-stack/cn-4.md)。

## 准备

1. 在飞书群里：设置 → 群机器人 → 添加机器人 → **自定义机器人**，复制 webhook 地址。
2. 建议在机器人的安全设置里开启「签名校验」，复制密钥。
3. webhook 地址等于钥匙，**不要提交到 Git、不要贴到公开的地方**。用环境变量传进来。

```bash
export FEISHU_WEBHOOK_URL=https://open.feishu.cn/open-apis/bot/v2/hook/xxxx
export FEISHU_SECRET=你的签名密钥   # 没开签名校验就不用设
```

## 用法

```bash
# 先只看请求体，不真的发
python send.py --text "本周报告已生成" --dry-run

# 发纯文本
python send.py --text "本周报告已生成"

# 把 Markdown 报告转成富文本发出去（超过 20KB 会自动截断）
python send.py --file ../return-report/report.md --title "每周产品问题报告"
```

## 它做了什么

- `gen_sign`：按飞书文档的签名算法生成 `sign`（`timestamp + "\n" + 密钥` 作为 HMAC-SHA256 的 key，再 base64）。
- `markdown_to_post`：把 Markdown 粗略转成飞书富文本（`msg_type: post`），去掉标题符号和表格分隔线。
- `fit_size`：飞书限制请求体不超过 20KB，超了就从末尾删行。
- `send`：返回的 `code` 不为 0 时直接报错，不会悄悄失败。

## 下一步

- 想让用户在群里 @ 机器人提问、机器人回答，需要建「企业自建应用」并订阅消息事件，这已经超出群机器人 webhook 能做的事。见 [企业系统对接第 2 课](../../docs/enterprise/enterprise-2.md)。
- 官方文档：[飞书自定义机器人使用指南](https://open.feishu.cn/document/client-docs/bot-v3/add-custom-bot)

## 测试

```bash
python -m pytest -q
```

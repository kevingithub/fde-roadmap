# 敏感信息脱敏（可运行模板）

客户数据发给外部模型、写进日志之前，先把手机号、身份证号、银行卡号、邮箱识别出来并替换掉。只用 Python 标准库。

对应课程：[数据安全与合规 第 2 课 · 敏感数据识别、脱敏与加密](../../docs/security/security-2.md)、[LLM 第 11 课 · 私有化与数据安全](../../docs/llm/llm-11.md)。

## 用法

```bash
echo "客户电话 13912345678，邮箱 zhangsan@example.com" | python mask.py
# 客户电话 [PHONE_1]，邮箱 [EMAIL_1]

python mask.py --input tickets.txt --mode partial
# 客户电话 139****5678，邮箱 z***@example.com

python mask.py --input tickets.txt --mode token --mapping mapping.json
```

## 两种模式怎么选

| 模式 | 输出 | 适合 |
| --- | --- | --- |
| `token` | `[PHONE_1]`，并给出映射表 | 发给模型处理，结果回来后用 `restore()` 还原 |
| `partial` | `139****5678` | 给人看的报表、日志、工单截图 |

`token` 模式下，同一个号码出现多次会用同一个占位符，模型能看出「这是同一个人」，但看不到真实号码。

## 在代码里用

```python
from mask import mask, restore

masked, mapping = mask(customer_text)          # 发给模型之前
reply = call_llm(masked)                       # 模型只看到占位符
final = restore(reply, mapping)                # 需要时再还原
```

## 局限（交付前一定要跟客户讲清楚）

- **规则会漏**：姓名、地址、车牌号这类没有固定格式的信息，这里识别不了。需要的话加 NER 模型，或者用 [Microsoft Presidio](https://microsoft.github.io/presidio/) 这类框架，再补中文规则。
- **规则会误报**：13–19 位的订单号、物流单号碰巧通过 Luhn 校验时，会被当成银行卡。在客户的真实数据上跑一遍，抽查误报率。
- **映射表本身就是敏感数据**：别和脱敏后的数据放在同一个地方，用完及时删除。
- 自动识别**不保证 100% 找全**，高风险场景要配合权限控制和人工抽查。

## 动手任务

安全第 2 课要求「处理 20 条含敏感信息的文本，再检查日志里有没有明文泄漏」。可以这样做：

1. 自己编 20 条假的客服对话，混入各种格式的号码；
2. 跑 `mask.py`，人工核对漏了几条、误报几条；
3. 搜一下你的服务日志（`grep -E '1[3-9][0-9]{9}' app.log`），确认没有明文手机号。

## 测试

```bash
python -m pytest -q
```

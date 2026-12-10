# 扣子工作流搭建说明：退货原因分类

这是一份**照着搭**的说明，不是可以直接导入的文件。扣子的界面更新很快，节点名称、按钮位置以你看到的为准，但思路不变：**输入 → 大模型分类 → 代码校验兜底 → 输出**。

搭好、发布之后，用同目录的 `run_workflow.py` 从代码里调用它。

## 工作流结构

```
开始（text） → 大模型（分类，输出 JSON） → 代码（校验类别、兜底） → 结束（category, summary）
```

## 1. 开始节点

| 变量名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| text | String | 是 | 一条退货原因 / 差评 / 工单原文 |

## 2. 大模型节点

- **模型**：选一个豆包系列的模型就行，分类任务不需要最大的模型。先用小模型，评测不达标再换大的（见 [LLM 第 7 课 · 模型选型与成本核算](../../docs/llm/llm-7.md)）。
- **温度**：调低（0 或接近 0），分类任务要稳定，不要发挥。
- **系统提示词**：

```text
你是跨境电商的售后分析助手。把一条退货原因、差评或客服工单归到且只归到一个类别。
可选类别：
- quality_defect：质量缺陷（坏件、故障、做工差）
- not_as_described：与描述不符（颜色、材质、功能与页面不一致）
- size_fit：尺寸/适配问题
- usability：难用/说明不清
- shipping_damage：运输破损
- missing_parts：缺件/少配件
- changed_mind：不想要了/买错了
- other：其他
只输出 JSON：{"category": "类别英文键", "summary": "不超过15字的原因概括"}
```

- **用户提示词**：`{{text}}`（引用开始节点的变量）
- **输出**：把输出格式设为 JSON，定义两个输出变量 `category`（String）和 `summary`（String）。如果你的版本没有 JSON 输出格式，就输出文本，交给下一步的代码节点解析。

## 3. 代码节点：校验和兜底

模型偶尔会输出不在列表里的类别，**不要让脏数据流到下游**。代码节点的输入引用大模型节点的 `category` 和 `summary`。

扣子 Python 代码节点的默认模板大致是下面这样（以你界面里生成的默认模板为准，只改函数体）：

```python
async def main(args: Args) -> Output:
    params = args.params
    allowed = {"quality_defect", "not_as_described", "size_fit", "usability",
               "shipping_damage", "missing_parts", "changed_mind", "other"}
    category = (params.get("category") or "").strip()
    summary = (params.get("summary") or "").strip()[:30]
    if category not in allowed:
        category = "other"
    return {"category": category, "summary": summary}
```

代码节点的输出定义 `category`、`summary` 两个 String 变量。

## 4. 结束节点

返回代码节点的 `category` 和 `summary`。

## 5. 测试用例（发布前逐条跑一遍）

| 输入 | 期望类别 |
| --- | --- |
| 用了三次就不转了，充电灯亮但电机没反应 | quality_defect |
| APP 一直连不上秤，蓝牙配对失败 | usability |
| 到货一角压坏了，运输太粗暴 | shipping_damage |
| 太小了，放不下冬天的被子 | size_fit |
| 买错了，本来想买大容量的 | changed_mind |

5 条全对再发布。错了先改系统提示词，比如给易混的类别补一两个例子，再重跑。**把每次改动和结果记下来**，这就是 [LLM 第 2 课](../../docs/llm/llm-2.md) 要的 prompt 版本对比记录。

## 6. 发布和调用

1. 点「发布」。没发布的工作流不能被 API 调用。
2. 在扣子开放平台创建个人访问令牌（PAT），只勾选需要的权限。
3. 从代码里调用：

```bash
export COZE_API_TOKEN=你的令牌
export COZE_WORKFLOW_ID=你的工作流ID
python run_workflow.py --param text="杯盖漏水，包里全湿了"
```

## 常见坑

- **参数名对不上**：`--param` 的名字必须和开始节点的变量名完全一致，大小写也算。
- **一条一条调太慢**：几百条数据时，在代码侧并发调用（注意平台限流），或者把一批数据一次传进工作流，在里面循环处理。
- **令牌泄露**：PAT 等于你的账号权限，只放在环境变量或密钥管理里，别提交到 Git。

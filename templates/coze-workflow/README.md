# 扣子工作流：搭建 + 代码调用（可运行模板）

两样东西：

- [`workflow-spec.md`](workflow-spec.md)：在扣子里**照着搭**一个「退货原因分类」工作流的说明，包括提示词、代码节点、测试用例；
- `run_workflow.py`：工作流发布后，从你自己的代码里调用它（用官方 SDK `cozepy`）。

对应课程：[Agent 第 3 课 · 低代码工作流](../../docs/agent/agent-3.md)、[国内平台专章第 1–2 课](../../docs/cn-stack/README.md)。

## 准备

```bash
pip install -r requirements.txt
export COZE_API_TOKEN=扣子开放平台创建的个人访问令牌
export COZE_WORKFLOW_ID=工作流ID
```

默认连国内版扣子（api.coze.cn）。用海外版 Coze 时，设置 `COZE_API_BASE=https://api.coze.com`。

## 用法

```bash
# 先看参数对不对，不调用
python run_workflow.py --param text="杯盖漏水" --dry-run

# 调用
python run_workflow.py --param text="杯盖漏水，包里全湿了"

# := 表示按 JSON 解析，用来传数字、布尔、列表
python run_workflow.py --param text="..." --param top_k:=3
```

## 什么时候用扣子，什么时候自己写代码

| 情况 | 更适合 |
| --- | --- |
| 客户要自己看懂、自己改流程 | 扣子 |
| 要快速给客户演示，一两天出效果 | 扣子 |
| 要接客户内网系统、数据不能出域 | 自己写代码，或私有化部署的方案 |
| 逻辑复杂、要严格测试和版本管理 | 自己写代码 |
| 两者都要 | 扣子负责编排和界面，复杂步骤写成插件或 API 让扣子调用 |

FDE 要会的不是「只用某一个工具」，而是能说清楚为什么这么选。

## 参考

- 官方 Python SDK：[coze-dev/coze-py](https://github.com/coze-dev/coze-py)

## 测试

```bash
python -m pytest -q   # 离线，不调用接口
```

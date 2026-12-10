"""从代码里调用一个已发布的扣子（Coze）工作流。

用官方 Python SDK cozepy，默认连国内版扣子（api.coze.cn）。

用法：
  python run_workflow.py --param text="杯盖漏水，包里全湿了"
  python run_workflow.py --param text="..." --param top_k:=3        # := 表示按 JSON 解析（数字、布尔、列表）
  python run_workflow.py --param text="..." --dry-run               # 只打印参数，不调用

环境变量：
  COZE_API_TOKEN     扣子个人访问令牌（PAT），在扣子开放平台创建
  COZE_WORKFLOW_ID   工作流 ID，在工作流编辑页的地址栏里能看到
  COZE_API_BASE      可选，默认国内版；用海外版 coze.com 时改成 https://api.coze.com

注意：工作流要先「发布」才能被 API 调用；参数名必须和工作流「开始」节点里定义的变量名一致。
"""

from __future__ import annotations

import argparse
import json
import os
import sys


def parse_params(items: list[str]) -> dict:
    """key=value 当字符串；key:=value 按 JSON 解析。"""
    params: dict = {}
    for item in items:
        if ":=" in item:
            key, raw = item.split(":=", 1)
            try:
                params[key.strip()] = json.loads(raw)
            except json.JSONDecodeError as e:
                raise ValueError(f"{key} 的值不是合法 JSON：{raw}") from e
        elif "=" in item:
            key, value = item.split("=", 1)
            params[key.strip()] = value
        else:
            raise ValueError(f"参数格式应为 key=value 或 key:=json，收到：{item}")
        if not key.strip():
            raise ValueError(f"参数名不能为空：{item}")
    return params


def run(workflow_id: str, params: dict):
    try:
        from cozepy import COZE_CN_BASE_URL, Coze, TokenAuth
    except ImportError:
        sys.exit("需要先安装：pip install cozepy")
    token = os.getenv("COZE_API_TOKEN")
    if not token:
        sys.exit("请先设置环境变量 COZE_API_TOKEN")
    coze = Coze(auth=TokenAuth(token), base_url=os.getenv("COZE_API_BASE", COZE_CN_BASE_URL))
    return coze.workflows.runs.create(workflow_id=workflow_id, parameters=params)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="调用已发布的扣子工作流")
    p.add_argument("--workflow-id", default=os.getenv("COZE_WORKFLOW_ID"), help="不填则读 COZE_WORKFLOW_ID")
    p.add_argument("--param", action="append", default=[], help="工作流输入参数，可重复")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args(argv)

    params = parse_params(args.param)
    if args.dry_run:
        print(json.dumps({"workflow_id": args.workflow_id, "parameters": params}, ensure_ascii=False, indent=2))
        return 0
    if not args.workflow_id:
        sys.exit("请用 --workflow-id 或环境变量 COZE_WORKFLOW_ID 指定工作流")

    result = run(args.workflow_id, params)
    data = getattr(result, "data", result)
    try:
        print(json.dumps(json.loads(data), ensure_ascii=False, indent=2))
    except (TypeError, json.JSONDecodeError):
        print(data)
    debug_url = getattr(result, "debug_url", None)
    if debug_url:
        print(f"\n调试链接（可在扣子里查看每个节点的输入输出）：{debug_url}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

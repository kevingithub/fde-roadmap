"""火山方舟（豆包等模型）快速上手：对话 + 结构化抽取（带失败重试）。

方舟的模型 API 大部分兼容 OpenAI SDK，改 base_url 和 api_key 就能用。

用法：
  python ark_chat.py chat "用一句话解释什么是 RAG"
  python ark_chat.py extract --text "我们是做宠物用品的，客服每天要回 300 条消息，想下个月上线一个自动回复，预算 5 万以内"
  python ark_chat.py extract --text "..." --dry-run     # 只打印要发的消息，不调用

环境变量：
  ARK_API_KEY   方舟控制台创建的 API Key
  ARK_MODEL     模型 ID，在方舟控制台「API 接入」里复制（不同时期的模型 ID 不同，别照抄教程里的）
  ARK_BASE_URL  可选，默认 https://ark.cn-beijing.volces.com/api/v3

对应课程：LLM 第 1 课（结构化输出与失败重试）、国内平台专章第 3 课。
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys

DEFAULT_BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"

EXTRACT_FIELDS = {
    "industry": "客户所在行业，字符串",
    "pain_points": "痛点列表，每条不超过 20 字",
    "budget": "预算，原文怎么说就怎么写；没提到写 null",
    "deadline": "期望上线时间，原文怎么说就怎么写；没提到写 null",
}


def extract_messages(text: str) -> list[dict]:
    fields = "\n".join(f'- "{k}": {v}' for k, v in EXTRACT_FIELDS.items())
    system = ("你是 B 端售前助理，负责把客户的需求描述整理成结构化信息。\n"
              f"只输出一个 JSON 对象，字段如下，不要输出任何其他文字：\n{fields}")
    return [{"role": "system", "content": system}, {"role": "user", "content": text}]


def parse_json_reply(raw: str) -> dict:
    """兼容 ```json 代码块、前后多余文字；字段缺失时报错，触发重试。"""
    raw = raw.strip()
    m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", raw, re.S)
    if m:
        raw = m.group(1)
    else:
        start, end = raw.find("{"), raw.rfind("}")
        if start == -1 or end <= start:
            raise ValueError("回复里找不到 JSON")
        raw = raw[start:end + 1]
    data = json.loads(raw)
    missing = [k for k in EXTRACT_FIELDS if k not in data]
    if missing:
        raise ValueError(f"缺少字段：{missing}")
    if not isinstance(data["pain_points"], list):
        raise ValueError("pain_points 应该是列表")
    return data


def get_client():
    try:
        from openai import OpenAI
    except ImportError:
        sys.exit("需要先安装：pip install 'openai>=1.0'")
    key, model = os.getenv("ARK_API_KEY"), os.getenv("ARK_MODEL")
    if not key or not model:
        sys.exit("请先设置环境变量 ARK_API_KEY 和 ARK_MODEL")
    return OpenAI(base_url=os.getenv("ARK_BASE_URL", DEFAULT_BASE_URL), api_key=key), model


def chat(prompt: str) -> str:
    client, model = get_client()
    resp = client.chat.completions.create(model=model, messages=[{"role": "user", "content": prompt}])
    return resp.choices[0].message.content or ""


def extract(text: str, max_retries: int = 2) -> dict:
    client, model = get_client()
    messages = extract_messages(text)
    last_error = None
    for attempt in range(max_retries + 1):
        resp = client.chat.completions.create(model=model, messages=messages, temperature=0)
        content = resp.choices[0].message.content or ""
        try:
            return parse_json_reply(content)
        except (ValueError, json.JSONDecodeError) as e:
            last_error = e
            print(f"第 {attempt + 1} 次解析失败：{e}，重试中", file=sys.stderr)
            messages = messages + [
                {"role": "assistant", "content": content},
                {"role": "user", "content": f"上面的输出不符合要求（{e}）。请只输出 JSON。"},
            ]
    raise RuntimeError(f"重试 {max_retries} 次后仍然失败：{last_error}")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="火山方舟快速上手")
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("chat", help="单轮对话")
    c.add_argument("prompt")
    e = sub.add_parser("extract", help="把需求描述抽成 JSON")
    e.add_argument("--text", required=True)
    e.add_argument("--dry-run", action="store_true")
    args = p.parse_args(argv)

    if args.cmd == "chat":
        print(chat(args.prompt))
    elif args.dry_run:
        print(json.dumps(extract_messages(args.text), ensure_ascii=False, indent=2))
    else:
        print(json.dumps(extract(args.text), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""给飞书群里的「自定义机器人」发消息：纯文本，或把一份 Markdown 报告转成富文本（post）发出去。

只用 Python 标准库，不需要装任何包。

用法：
  python send.py --text "本周报告已生成"
  python send.py --file ../return-report/report.md --title "每周产品问题报告"
  python send.py --text "测试" --dry-run        # 只打印请求体，不真的发

环境变量：
  FEISHU_WEBHOOK_URL   群机器人的 webhook 地址，形如 https://open.feishu.cn/open-apis/bot/v2/hook/xxxx
  FEISHU_SECRET        可选。机器人安全设置里开了「签名校验」才需要

签名算法（飞书文档「自定义机器人使用指南」）：
  把 "timestamp\\n密钥" 作为 HMAC-SHA256 的 key，对空消息做签名，再 base64。
  timestamp 是秒级时间戳，和服务器时间相差不能超过 1 小时。
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

MAX_BODY_BYTES = 20 * 1024  # 飞书限制请求体不超过 20KB


def gen_sign(timestamp: int, secret: str) -> str:
    string_to_sign = f"{timestamp}\n{secret}"
    digest = hmac.new(string_to_sign.encode("utf-8"), digestmod=hashlib.sha256).digest()
    return base64.b64encode(digest).decode("utf-8")


def with_sign(payload: dict, secret: str | None, now: int | None = None) -> dict:
    if not secret:
        return payload
    ts = int(now if now is not None else time.time())
    return {"timestamp": str(ts), "sign": gen_sign(ts, secret), **payload}


def text_payload(text: str) -> dict:
    return {"msg_type": "text", "content": {"text": text}}


def markdown_to_post(md: str, title: str) -> dict:
    """把 Markdown 粗略转成飞书富文本：每行一段，去掉 # 和表格分隔线。够用于周报通知。"""
    rows = []
    for line in md.splitlines():
        s = line.strip()
        if not s or set(s) <= {"|", "-", " "}:
            continue
        s = s.lstrip("#").strip().replace("**", "")
        if s.startswith("|"):
            s = "  ".join(c.strip() for c in s.strip("|").split("|"))
        rows.append([{"tag": "text", "text": s}])
    return {"msg_type": "post", "content": {"post": {"zh_cn": {"title": title, "content": rows}}}}


TRUNCATED = "……内容过长已截断，完整报告见附件或链接"


def fit_size(payload: dict) -> dict:
    """富文本超过 20KB 时，从末尾往前删行，最后一行换成「内容过长已截断」的提示。"""
    if payload.get("msg_type") != "post":
        return payload
    body = payload["content"]["post"]["zh_cn"]["content"]

    def size() -> int:
        return len(json.dumps(payload, ensure_ascii=False).encode("utf-8"))

    if size() <= MAX_BODY_BYTES:
        return payload
    body.append([{"tag": "text", "text": TRUNCATED}])
    while size() > MAX_BODY_BYTES and len(body) > 1:
        body.pop(-2)
    return payload


def send(webhook: str, payload: dict, timeout: float = 10.0) -> dict:
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(webhook, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        result = json.loads(resp.read().decode("utf-8"))
    if result.get("code", 0) != 0:
        raise RuntimeError(f"飞书返回错误：{result}")
    return result


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="发消息到飞书自定义机器人")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--text", help="发送纯文本")
    g.add_argument("--file", help="把这个 Markdown 文件转成富文本发送")
    p.add_argument("--title", default="通知", help="富文本标题（配合 --file）")
    p.add_argument("--dry-run", action="store_true", help="只打印请求体")
    args = p.parse_args(argv)

    if args.text:
        payload = text_payload(args.text)
    else:
        payload = fit_size(markdown_to_post(Path(args.file).read_text(encoding="utf-8"), args.title))
    payload = with_sign(payload, os.getenv("FEISHU_SECRET"))

    if args.dry_run:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0
    webhook = os.getenv("FEISHU_WEBHOOK_URL")
    if not webhook:
        sys.exit("请先设置环境变量 FEISHU_WEBHOOK_URL（或加 --dry-run 只看请求体）")
    send(webhook, payload)
    print("已发送")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

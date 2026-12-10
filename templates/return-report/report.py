"""退货原因周报：把退货、差评、客服工单的原文分类归因，生成一份每周产品问题报告（Markdown）。

两种分类方式：
  --mock   用关键词规则分类，零依赖、离线可跑，适合先看效果和做演示
  默认     调用任意 OpenAI 兼容接口（火山方舟 / DeepSeek / OpenAI 等），效果更好

用法：
  python report.py --input sample_returns_synthetic.csv --mock --week 2026-W49
  python report.py --input your_data.csv --week 2026-W49 --out report.md

非 --mock 时需要的环境变量：
  LLM_API_KEY   你的 API Key
  LLM_MODEL     模型 ID（在模型平台控制台复制）
  LLM_BASE_URL  可选，默认是火山方舟的 OpenAI 兼容地址 https://ark.cn-beijing.volces.com/api/v3

输入 CSV 需要这几列：order_id, date (YYYY-MM-DD), sku, product_name, channel, text
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"

# 一个 SKU 里，某个非主观类别占比 >= 这个值且条数 >= MIN_COUNT，就进「需要关注」
FLAG_SHARE = 0.3
FLAG_MIN_COUNT = 3


@dataclass
class Record:
    order_id: str
    date: dt.date
    sku: str
    product_name: str
    channel: str
    text: str
    category: str = "other"
    summary: str = ""


@dataclass
class Report:
    week: str | None
    method: str
    records: list[Record] = field(default_factory=list)


def load_categories(path: Path = HERE / "categories.json") -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_records(path: Path) -> list[Record]:
    required = {"order_id", "date", "sku", "product_name", "channel", "text"}
    rows: list[Record] = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"CSV 缺少列：{', '.join(sorted(missing))}")
        for i, row in enumerate(reader, start=2):
            try:
                date = dt.date.fromisoformat(row["date"].strip())
            except ValueError:
                print(f"第 {i} 行日期格式不对（需要 YYYY-MM-DD），已跳过：{row['date']!r}", file=sys.stderr)
                continue
            text = (row["text"] or "").strip()
            if not text:
                continue
            rows.append(Record(row["order_id"].strip(), date, row["sku"].strip(),
                               row["product_name"].strip(), row["channel"].strip(), text))
    return rows


def iso_week(d: dt.date) -> str:
    year, week, _ = d.isocalendar()
    return f"{year}-W{week:02d}"


def filter_week(records: list[Record], week: str | None) -> list[Record]:
    if not week:
        return records
    if not re.fullmatch(r"\d{4}-W\d{2}", week):
        raise ValueError("--week 格式应为 2026-W49")
    return [r for r in records if iso_week(r.date) == week]


# ---------- 分类：关键词规则（离线） ----------

def classify_mock(text: str, categories: dict) -> str:
    """按命中关键词的总长度打分，长关键词更具体，权重更高；平分时按 categories.json 的顺序取第一个。"""
    lowered = text.lower()
    best, best_score = "other", 0
    for cat, info in categories.items():
        score = sum(len(kw) for kw in info.get("keywords", []) if kw.lower() in lowered)
        if score > best_score:
            best, best_score = cat, score
    return best


# ---------- 分类：大模型（OpenAI 兼容接口） ----------

def build_prompt(text: str, categories: dict) -> list[dict]:
    options = "\n".join(f"- {k}：{v['label']}（{v['desc']}）" for k, v in categories.items())
    system = (
        "你是跨境电商的售后分析助手。把一条退货原因、差评或客服工单归到且只归到一个类别。\n"
        f"可选类别：\n{options}\n"
        '只输出一个 JSON 对象，不要输出其他文字，格式：{"category": "类别英文键", "summary": "不超过15字的原因概括"}'
    )
    return [{"role": "system", "content": system}, {"role": "user", "content": text}]


def extract_json(raw: str) -> dict:
    """从模型回复里取出 JSON：兼容 ```json 代码块和前后多余文字。"""
    raw = raw.strip()
    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", raw, re.S)
    if fenced:
        raw = fenced.group(1)
    else:
        start, end = raw.find("{"), raw.rfind("}")
        if start == -1 or end <= start:
            raise ValueError("回复里没有 JSON")
        raw = raw[start:end + 1]
    return json.loads(raw)


def make_llm_classifier(categories: dict, max_retries: int = 2):
    try:
        from openai import OpenAI
    except ImportError:
        sys.exit("需要先安装 openai：pip install 'openai>=1.0'（或改用 --mock）")
    api_key, model = os.getenv("LLM_API_KEY"), os.getenv("LLM_MODEL")
    if not api_key or not model:
        sys.exit("请先设置环境变量 LLM_API_KEY 和 LLM_MODEL（或改用 --mock）")
    client = OpenAI(base_url=os.getenv("LLM_BASE_URL", DEFAULT_BASE_URL), api_key=api_key)

    def classify(text: str) -> tuple[str, str]:
        messages = build_prompt(text, categories)
        for _ in range(max_retries + 1):
            resp = client.chat.completions.create(model=model, messages=messages, temperature=0)
            content = resp.choices[0].message.content or ""
            try:
                data = extract_json(content)
                cat = data.get("category", "")
                if cat in categories:
                    return cat, str(data.get("summary", ""))[:30]
            except (ValueError, json.JSONDecodeError):
                pass
            messages = messages + [
                {"role": "assistant", "content": content},
                {"role": "user", "content": "格式不对。只输出 JSON，category 必须是给定的英文键之一。"},
            ]
        return "other", ""

    return classify


# ---------- 汇总与报告 ----------

def summarize(report: Report, categories: dict) -> dict:
    recs = report.records
    by_cat = Counter(r.category for r in recs)
    by_channel = Counter(r.channel for r in recs)
    by_sku: dict[str, Counter] = defaultdict(Counter)
    names: dict[str, str] = {}
    for r in recs:
        by_sku[r.sku][r.category] += 1
        names[r.sku] = r.product_name

    flags = []
    for sku, counter in by_sku.items():
        total = sum(counter.values())
        for cat, n in counter.most_common():
            if cat in ("changed_mind", "other"):
                continue
            if n >= FLAG_MIN_COUNT and n / total >= FLAG_SHARE:
                flags.append({"sku": sku, "product_name": names[sku], "category": cat,
                              "count": n, "total": total, "share": n / total})
    flags.sort(key=lambda x: (-x["count"], -x["share"]))

    examples: dict[str, list[str]] = defaultdict(list)
    for r in recs:
        if len(examples[r.category]) < 2:
            examples[r.category].append(r.text if len(r.text) <= 60 else r.text[:60] + "…")

    return {
        "week": report.week, "method": report.method, "total": len(recs),
        "by_category": dict(by_cat), "by_channel": dict(by_channel),
        "by_sku": {k: dict(v) for k, v in by_sku.items()}, "product_names": names,
        "flags": flags, "examples": dict(examples),
    }


def render_markdown(s: dict, categories: dict) -> str:
    label = lambda c: categories.get(c, {}).get("label", c)  # noqa: E731
    channel_names = {"return": "退货", "review": "差评", "ticket": "工单"}
    lines = [f"# 每周产品问题报告{('（' + s['week'] + '）') if s['week'] else ''}", ""]
    if s["total"] == 0:
        lines += ["这一周没有记录。检查一下 --week 是否写对，或者数据里的日期范围。", ""]
        return "\n".join(lines)

    ch = "，".join(f"{channel_names.get(k, k)} {v} 条" for k, v in sorted(s["by_channel"].items()))
    lines += ["## 概览", "", f"- 本周共 {s['total']} 条记录：{ch}",
              f"- 分类方式：{'关键词规则（演示用）' if s['method'] == 'mock' else '大模型分类'}", ""]

    lines += ["## 需要关注", ""]
    if s["flags"]:
        for f in s["flags"]:
            lines.append(f"- **{f['sku']} {f['product_name']}**：{label(f['category'])} {f['count']} 条，"
                         f"占该商品 {f['share']:.0%}。建议：{categories[f['category']]['action']}")
    else:
        lines.append(f"- 本周没有哪个商品的单一问题超过 {FLAG_SHARE:.0%} 且不少于 {FLAG_MIN_COUNT} 条。")
    lines.append("")

    lines += ["## 各商品问题分布", "", "| SKU | 商品 | 条数 | 最多的问题 | 占比 |", "| --- | --- | --- | --- | --- |"]
    for sku, counter in sorted(s["by_sku"].items(), key=lambda kv: -sum(kv[1].values())):
        total = sum(counter.values())
        top_cat, top_n = max(counter.items(), key=lambda kv: kv[1])
        lines.append(f"| {sku} | {s['product_names'][sku]} | {total} | {label(top_cat)} | {top_n / total:.0%} |")
    lines.append("")

    lines += ["## 问题类别排行", "", "| 类别 | 条数 | 占比 | 原文举例 |", "| --- | --- | --- | --- |"]
    for cat, n in sorted(s["by_category"].items(), key=lambda kv: -kv[1]):
        ex = "；".join(s["examples"].get(cat, [])).replace("|", "/")
        lines.append(f"| {label(cat)} | {n} | {n / s['total']:.0%} | {ex} |")
    lines.append("")

    lines += ["## 说明", "",
              "- 「需要关注」的规则：同一商品里，某个非主观原因（排除「不想要了」和「其他」）"
              f"不少于 {FLAG_MIN_COUNT} 条且占比不低于 {FLAG_SHARE:.0%}。",
              "- 交付给客户前，人工抽查至少 20 条分类结果，把错分的样本加进评测集。", ""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="退货原因周报")
    p.add_argument("--input", required=True, help="输入 CSV 路径")
    p.add_argument("--week", help="只统计某一周，格式 2026-W49；不填则统计全部")
    p.add_argument("--mock", action="store_true", help="用关键词规则分类（离线）")
    p.add_argument("--out", default="report.md", help="Markdown 报告输出路径")
    p.add_argument("--json", dest="json_out", help="同时输出结构化结果到这个 JSON 文件")
    args = p.parse_args(argv)

    categories = load_categories()
    records = filter_week(load_records(Path(args.input)), args.week)

    if args.mock:
        for r in records:
            r.category = classify_mock(r.text, categories)
    else:
        classify = make_llm_classifier(categories)
        for r in records:
            r.category, r.summary = classify(r.text)

    report = Report(week=args.week, method="mock" if args.mock else "llm", records=records)
    s = summarize(report, categories)
    Path(args.out).write_text(render_markdown(s, categories), encoding="utf-8")
    if args.json_out:
        s["records"] = [{"order_id": r.order_id, "sku": r.sku, "category": r.category,
                         "summary": r.summary, "text": r.text} for r in records]
        Path(args.json_out).write_text(json.dumps(s, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"已生成 {args.out}：{s['total']} 条记录，{len(s['flags'])} 个需要关注的问题")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

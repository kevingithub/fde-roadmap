"""敏感信息识别与脱敏：手机号、身份证号、银行卡号、邮箱。

数据发给外部模型、写进日志之前，先过一遍这个函数。只用 Python 标准库。

两种脱敏方式：
  token    替换成 [PHONE_1] 这样的占位符，并返回映射表，模型处理完可以还原
  partial  保留首尾几位，中间打星号（138****5678），适合给人看

用法：
  python mask.py --input tickets.txt --mode token --mapping mapping.json
  echo "我的手机 13912345678" | python mask.py

识别规则：
  手机号   中国大陆 11 位，1 开头，第二位 3–9，允许中间有空格或横线
  身份证   18 位，校验最后一位校验码，并检查出生日期是否合法
  银行卡   13–19 位（可以每 4 位隔开），用 Luhn 算法校验（订单号等长数字偶尔也能通过，见 README）
  邮箱     常规邮箱格式

对应课程：数据安全与合规 第 2 课（敏感数据识别、脱敏与加密）。
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from dataclasses import dataclass

ID_WEIGHTS = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
ID_CHECK = "10X98765432"

PATTERNS = [  # 顺序即优先级：重叠时先出现的类型优先
    ("EMAIL", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("ID_CN", re.compile(r"(?<![0-9A-Za-z])\d{17}[0-9Xx](?![0-9A-Za-z])")),
    # 银行卡：连续 13–19 位，或者每 4 位用空格/横线隔开
    ("BANK_CARD", re.compile(r"(?<!\d)(?:\d{13,19}|\d{4}(?:[ -]\d{4}){2,3}(?:[ -]\d{1,4})?)(?!\d)")),
    ("PHONE", re.compile(r"(?<!\d)1[3-9]\d[ -]?\d{4}[ -]?\d{4}(?!\d)")),
]


@dataclass
class Span:
    kind: str
    start: int
    end: int
    value: str


def valid_id(s: str) -> bool:
    s = s.upper()
    if not re.fullmatch(r"\d{17}[0-9X]", s):
        return False
    try:
        birth = dt.date(int(s[6:10]), int(s[10:12]), int(s[12:14]))
    except ValueError:
        return False
    if not (1900 <= birth.year <= dt.date.today().year):
        return False
    return ID_CHECK[sum(int(c) * w for c, w in zip(s[:17], ID_WEIGHTS)) % 11] == s[17]


def luhn_ok(digits: str) -> bool:
    total = 0
    for i, ch in enumerate(reversed(digits)):
        d = int(ch)
        if i % 2 == 1:
            d = d * 2 - 9 if d > 4 else d * 2
        total += d
    return total % 10 == 0


def _accept(kind: str, value: str) -> bool:
    digits = re.sub(r"[ -]", "", value)
    if kind == "ID_CN":
        return valid_id(value)
    if kind == "BANK_CARD":
        return 13 <= len(digits) <= 19 and luhn_ok(digits) and not valid_id(digits)
    return True


def detect(text: str) -> list[Span]:
    candidates = []
    for priority, (kind, pattern) in enumerate(PATTERNS):
        for m in pattern.finditer(text):
            if _accept(kind, m.group()):
                candidates.append((m.start(), priority, Span(kind, m.start(), m.end(), m.group())))
    spans, last_end = [], -1
    for start, _, span in sorted(candidates, key=lambda x: (x[0], x[1])):
        if start >= last_end:
            spans.append(span)
            last_end = span.end
    return spans


def _partial(kind: str, value: str) -> str:
    if kind == "EMAIL":
        name, domain = value.split("@", 1)
        return (name[0] + "***" if name else "***") + "@" + domain
    digits = re.sub(r"[ -]", "", value)
    keep_head = {"PHONE": 3, "ID_CN": 3, "BANK_CARD": 4}[kind]
    return digits[:keep_head] + "*" * (len(digits) - keep_head - 4) + digits[-4:]


def mask(text: str, mode: str = "token") -> tuple[str, dict[str, str]]:
    if mode not in ("token", "partial"):
        raise ValueError("mode 只能是 token 或 partial")
    out, mapping, counters, pos = [], {}, {}, 0
    reverse: dict[tuple[str, str], str] = {}
    for span in detect(text):
        out.append(text[pos:span.start])
        if mode == "partial":
            out.append(_partial(span.kind, span.value))
        else:
            key = (span.kind, span.value)
            if key not in reverse:  # 同一个值多次出现，用同一个占位符
                counters[span.kind] = counters.get(span.kind, 0) + 1
                reverse[key] = f"[{span.kind}_{counters[span.kind]}]"
                mapping[reverse[key]] = span.value
            out.append(reverse[key])
        pos = span.end
    out.append(text[pos:])
    return "".join(out), mapping


def restore(text: str, mapping: dict[str, str]) -> str:
    for token, value in mapping.items():
        text = text.replace(token, value)
    return text


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="敏感信息脱敏")
    p.add_argument("--input", help="输入文本文件；不填则读标准输入")
    p.add_argument("--mode", choices=["token", "partial"], default="token")
    p.add_argument("--mapping", help="token 模式下，把占位符映射表写到这个 JSON 文件")
    args = p.parse_args(argv)

    text = open(args.input, encoding="utf-8").read() if args.input else sys.stdin.read()
    masked, mapping = mask(text, args.mode)
    sys.stdout.write(masked)
    if args.mapping and mapping:
        with open(args.mapping, "w", encoding="utf-8") as f:
            json.dump(mapping, f, ensure_ascii=False, indent=2)
        print(f"\n[映射表已写入 {args.mapping}，它本身也是敏感数据，别和脱敏结果放在一起]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

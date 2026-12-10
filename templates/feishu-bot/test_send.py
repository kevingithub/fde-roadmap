"""离线测试：python -m pytest templates/feishu-bot -q"""

import base64
import hashlib
import hmac
import json

import send


def test_sign_matches_documented_algorithm():
    ts, secret = 1599360473, "demo"
    expected = base64.b64encode(
        hmac.new(f"{ts}\n{secret}".encode(), digestmod=hashlib.sha256).digest()
    ).decode()
    assert send.gen_sign(ts, secret) == expected


def test_with_sign_adds_string_timestamp_only_when_secret_set():
    p = send.text_payload("hi")
    assert "sign" not in send.with_sign(dict(p), None)
    signed = send.with_sign(dict(p), "s", now=100)
    assert signed["timestamp"] == "100" and signed["sign"] == send.gen_sign(100, "s")
    assert signed["msg_type"] == "text" and signed["content"] == {"text": "hi"}


def test_markdown_to_post_drops_table_separators():
    md = "# 标题\n\n| A | B |\n| --- | --- |\n| 1 | 2 |\n- **重点** 内容"
    rows = send.markdown_to_post(md, "T")["content"]["post"]["zh_cn"]["content"]
    texts = [r[0]["text"] for r in rows]
    assert texts == ["标题", "A  B", "1  2", "- 重点 内容"]


def test_fit_size_truncates_under_limit():
    md = "\n".join(f"第 {i} 行 " + "很长的内容" * 20 for i in range(500))
    payload = send.fit_size(send.markdown_to_post(md, "T"))
    assert len(json.dumps(payload, ensure_ascii=False).encode()) <= send.MAX_BODY_BYTES
    assert payload["content"]["post"]["zh_cn"]["content"][-1][0]["text"] == send.TRUNCATED


def test_dry_run_prints_payload(capsys):
    assert send.main(["--text", "测试", "--dry-run"]) == 0
    assert json.loads(capsys.readouterr().out)["content"]["text"] == "测试"

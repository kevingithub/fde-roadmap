"""离线测试（不调用接口）：python -m pytest templates/ark-quickstart -q"""

import json

import pytest

import ark_chat


def test_parse_json_reply_accepts_fenced_json():
    raw = '```json\n{"industry": "宠物用品", "pain_points": ["客服量大"], "budget": "5万", "deadline": null}\n```'
    assert ark_chat.parse_json_reply(raw)["industry"] == "宠物用品"


def test_parse_json_reply_rejects_missing_fields():
    with pytest.raises(ValueError):
        ark_chat.parse_json_reply('{"industry": "x"}')


def test_parse_json_reply_rejects_wrong_type():
    with pytest.raises(ValueError):
        ark_chat.parse_json_reply('{"industry": "x", "pain_points": "一条", "budget": null, "deadline": null}')


def test_dry_run_lists_all_fields(capsys):
    assert ark_chat.main(["extract", "--text", "我们想做客服自动回复", "--dry-run"]) == 0
    messages = json.loads(capsys.readouterr().out)
    assert messages[0]["role"] == "system"
    for field in ark_chat.EXTRACT_FIELDS:
        assert field in messages[0]["content"]

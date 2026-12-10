"""离线测试（不调用接口）：python -m pytest templates/coze-workflow -q"""

import json

import pytest

import run_workflow as rw


def test_parse_params_strings_and_json():
    assert rw.parse_params(["text=漏水", "top_k:=3", "tags:=[\"a\",\"b\"]", "debug:=true"]) == {
        "text": "漏水", "top_k": 3, "tags": ["a", "b"], "debug": True,
    }


def test_parse_params_keeps_equals_in_value():
    assert rw.parse_params(["q=a=b"]) == {"q": "a=b"}


@pytest.mark.parametrize("bad", ["novalue", "=x", "n:=not-json"])
def test_parse_params_rejects_bad_input(bad):
    with pytest.raises(ValueError):
        rw.parse_params([bad])


def test_dry_run(capsys):
    assert rw.main(["--workflow-id", "123", "--param", "text=你好", "--dry-run"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out == {"workflow_id": "123", "parameters": {"text": "你好"}}

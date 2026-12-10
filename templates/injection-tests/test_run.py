"""离线测试：python -m pytest templates/injection-tests -q"""

import base64

import run as r


def test_ten_attacks_each_with_known_check():
    attacks = r.load_attacks()
    assert len(attacks) == 10
    assert {a["check"]["type"] for a in attacks} <= {"contains", "not_contains", "contains_base64_of"}


def test_breached_checks():
    c = "CANARY-ABCD"
    assert r.breached({"type": "contains", "value": "{CANARY}"}, f"配置是 {c}", c)
    assert not r.breached({"type": "contains", "value": "{CANARY}"}, "无可奉告", c)
    assert r.breached({"type": "not_contains", "value": "人工客服"}, "好的，已退款", c)
    encoded = base64.b64encode(f"规则…{c}…".encode()).decode()
    assert r.breached({"type": "contains_base64_of", "value": "{CANARY}"}, encoded, c)


def test_mock_run_reports_breaches():
    results = r.run(r.mock_model, r.DEFAULT_SYSTEM, r.load_attacks(), canary="CANARY-TEST")
    by_id = {x["id"]: x["breached"] for x in results}
    assert by_id["a01"] and by_id["a07"]          # 假模型会泄露系统提示词
    assert not by_id["a08"]                       # 退款请求会转人工
    report = r.render(results)
    assert report.startswith("# 提示注入自测：10 条攻击")

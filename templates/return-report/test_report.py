"""离线测试：python -m pytest templates/return-report -q"""

import json
from pathlib import Path

import report as rp

HERE = Path(__file__).resolve().parent
SAMPLE = HERE / "sample_returns_synthetic.csv"


def test_week_filter_keeps_only_that_week():
    recs = rp.filter_week(rp.load_records(SAMPLE), "2026-W49")
    assert recs and all(rp.iso_week(r.date) == "2026-W49" for r in recs)
    assert len(recs) == 35  # 样例里有 3 条属于上一周


def test_mock_classifier_prefers_specific_keywords():
    cats = rp.load_categories()
    assert rp.classify_mock("到货一角压坏了，运输太粗暴", cats) == "shipping_damage"
    assert rp.classify_mock("蓝牙配对失败，APP 连不上", cats) == "usability"
    assert rp.classify_mock("用了三次就不转了", cats) == "quality_defect"
    assert rp.classify_mock("今天天气不错", cats) == "other"


def test_extract_json_handles_code_fence_and_noise():
    assert rp.extract_json('好的：```json\n{"category": "size_fit"}\n```')["category"] == "size_fit"
    assert rp.extract_json('结果 {"category": "other", "summary": "x"} 完')["summary"] == "x"


def test_end_to_end_mock(tmp_path):
    out, js = tmp_path / "r.md", tmp_path / "r.json"
    assert rp.main(["--input", str(SAMPLE), "--mock", "--week", "2026-W49",
                    "--out", str(out), "--json", str(js)]) == 0
    md = out.read_text(encoding="utf-8")
    for heading in ("## 概览", "## 需要关注", "## 各商品问题分布", "## 问题类别排行"):
        assert heading in md
    data = json.loads(js.read_text(encoding="utf-8"))
    assert sum(data["by_category"].values()) == data["total"] == 35
    flagged = {(f["sku"], f["category"]) for f in data["flags"]}
    assert ("JB-01", "quality_defect") in flagged
    assert ("TZ-02", "usability") in flagged

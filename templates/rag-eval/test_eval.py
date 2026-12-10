"""离线测试：python -m pytest templates/rag-eval -q"""

import eval as ev


def test_tokenize_mixes_ascii_words_and_cjk_bigrams():
    assert ev.tokenize("YS-03 滤芯") == ["ys-03", "滤芯"]
    assert ev.tokenize("显示E2") == ["e2", "显示"]


def test_bm25_finds_exact_identifier():
    chunks = ev.load_corpus(ev.HERE / "corpus", with_title=False)
    bm = ev.BM25([c.text for c in chunks])
    top = ev.rank(bm.scores("错误码 E2 是什么"), drop_zero=True)[0]
    assert chunks[top].doc_id == "jb01-troubleshooting"


def test_rank_drop_zero_and_rrf():
    assert ev.rank([0.0, 2.0, 1.0], drop_zero=True) == [1, 2]
    assert ev.rrf([1, 2, 0], [2, 1, 0])[:2] in ([1, 2], [2, 1])


def test_metrics_in_range_and_title_context_not_worse():
    results = ev.run(use_embed=False)
    for r in results.values():
        assert 0 <= r["hit@1"] <= r["hit@3"] <= 1
        assert 0 <= r["mrr"] <= 1
    assert results["bm25+标题"]["mrr"] >= results["bm25"]["mrr"]

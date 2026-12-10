"""RAG 检索评测：用一份黄金测试集，比较不同检索方式的命中率。

默认离线就能跑（纯 Python 实现的 BM25，不需要任何包），对比两种切分方式：
  - bm25          每段单独成块
  - bm25+标题     每块前面加上文档标题（「上下文检索」的最简版本）

加 --embed 再对比向量检索和混合检索（需要一个 OpenAI 兼容的 embedding 接口）：
  - embedding     向量检索
  - hybrid        BM25 + 向量，用 RRF 融合排序

用法：
  python eval.py
  python eval.py --show-misses
  python eval.py --embed            # 需要 EMB_API_KEY、EMB_MODEL，可选 EMB_BASE_URL

指标（文档级）：hit@1 / hit@3 = 前 1 / 前 3 个结果里有没有相关文档；MRR = 第一个相关结果排名的倒数的平均值。

对应课程：LLM 第 3–5 课（向量检索、切分、混合检索）、第 8 课（评测入门）。
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent


@dataclass
class Chunk:
    doc_id: str
    title: str
    text: str


def load_corpus(folder: Path, with_title: bool) -> list[Chunk]:
    chunks = []
    for path in sorted(folder.glob("*.md")):
        lines = path.read_text(encoding="utf-8").split("\n")
        title = lines[0].lstrip("#").strip() if lines and lines[0].startswith("#") else path.stem
        body = "\n".join(lines[1:]) if lines and lines[0].startswith("#") else "\n".join(lines)
        for para in re.split(r"\n\s*\n", body):
            para = para.strip()
            if para:
                text = f"{title}：{para}" if with_title else para
                chunks.append(Chunk(path.stem, title, text))
    return chunks


def load_golden(path: Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


_ascii = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
_cjk = re.compile(r"[一-鿿]+")


def tokenize(text: str) -> list[str]:
    """英文和数字按词；中文按相邻两个字（bigram）切。不依赖分词库，够做评测基线。"""
    text = text.lower()
    tokens = _ascii.findall(text)
    for run in _cjk.findall(text):
        tokens += [run] if len(run) == 1 else [run[i:i + 2] for i in range(len(run) - 1)]
    return tokens


class BM25:
    def __init__(self, docs: list[str], k1: float = 1.5, b: float = 0.75):
        self.k1, self.b = k1, b
        self.toks = [tokenize(d) for d in docs]
        self.tfs = [Counter(t) for t in self.toks]
        self.avgdl = sum(len(t) for t in self.toks) / max(len(self.toks), 1)
        df = Counter(term for t in self.toks for term in set(t))
        n = len(self.toks)
        self.idf = {term: math.log(1 + (n - c + 0.5) / (c + 0.5)) for term, c in df.items()}

    def scores(self, query: str) -> list[float]:
        q = tokenize(query)
        out = []
        for tf, toks in zip(self.tfs, self.toks):
            s, dl = 0.0, len(toks)
            for term in q:
                if term in tf:
                    f = tf[term]
                    s += self.idf[term] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * dl / self.avgdl))
            out.append(s)
        return out


def rank(scores: list[float], drop_zero: bool = False) -> list[int]:
    """按分数从高到低排序。BM25 用 drop_zero=True：一个词都没对上的块不算召回。"""
    order = sorted(range(len(scores)), key=lambda i: -scores[i])
    return [i for i in order if scores[i] > 0] if drop_zero else order


def rrf(*rankings: list[int], k: int = 60) -> list[int]:
    fused: Counter = Counter()
    for r in rankings:
        for pos, idx in enumerate(r):
            fused[idx] += 1.0 / (k + pos + 1)
    return [idx for idx, _ in fused.most_common()]


def embed_texts(texts: list[str]) -> list[list[float]]:
    try:
        from openai import OpenAI
    except ImportError:
        sys.exit("--embed 需要先安装：pip install 'openai>=1.0'")
    key, model = os.getenv("EMB_API_KEY"), os.getenv("EMB_MODEL")
    if not key or not model:
        sys.exit("--embed 需要设置 EMB_API_KEY 和 EMB_MODEL（可选 EMB_BASE_URL）")
    client = OpenAI(api_key=key, base_url=os.getenv("EMB_BASE_URL") or None)
    vectors = []
    for i in range(0, len(texts), 16):
        resp = client.embeddings.create(model=model, input=texts[i:i + 16])
        vectors += [d.embedding for d in resp.data]
    return vectors


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na, nb = math.sqrt(sum(x * x for x in a)), math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0


def evaluate(golden: list[dict], chunks: list[Chunk], rankings: list[list[int]], top: int = 10) -> dict:
    hits1 = hits3 = 0
    rr_sum = 0.0
    misses = []
    for item, order in zip(golden, rankings):
        rel = set(item["relevant"])
        docs = [chunks[i].doc_id for i in order[:top]]
        first = next((pos for pos, d in enumerate(docs) if d in rel), None)
        hits1 += first == 0
        hits3 += first is not None and first < 3
        rr_sum += 1.0 / (first + 1) if first is not None else 0.0
        if first != 0:
            misses.append({"id": item["id"], "question": item["question"],
                           "expected": item["relevant"], "got": docs[:3]})
    n = len(golden)
    return {"hit@1": hits1 / n, "hit@3": hits3 / n, "mrr": rr_sum / n, "misses": misses}


def run(use_embed: bool = False) -> dict[str, dict]:
    golden = load_golden(HERE / "golden.jsonl")
    results: dict[str, dict] = {}
    for name, with_title in (("bm25", False), ("bm25+标题", True)):
        chunks = load_corpus(HERE / "corpus", with_title)
        bm = BM25([c.text for c in chunks])
        results[name] = evaluate(golden, chunks, [rank(bm.scores(g["question"]), drop_zero=True) for g in golden])

    if use_embed:
        chunks = load_corpus(HERE / "corpus", with_title=True)
        bm = BM25([c.text for c in chunks])
        doc_vecs = embed_texts([c.text for c in chunks])
        q_vecs = embed_texts([g["question"] for g in golden])
        emb_rank = [rank([cosine(q, d) for d in doc_vecs]) for q in q_vecs]
        bm_rank = [rank(bm.scores(g["question"]), drop_zero=True) for g in golden]
        results["embedding"] = evaluate(golden, chunks, emb_rank)
        results["hybrid"] = evaluate(golden, chunks, [rrf(a, b) for a, b in zip(bm_rank, emb_rank)])
    return results


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="RAG 检索评测")
    p.add_argument("--embed", action="store_true", help="同时评测向量检索和混合检索")
    p.add_argument("--show-misses", action="store_true", help="列出最后一种方法没排第一的问题")
    args = p.parse_args(argv)

    results = run(args.embed)
    print("| 方法 | hit@1 | hit@3 | MRR |\n| --- | --- | --- | --- |")
    for name, r in results.items():
        print(f"| {name} | {r['hit@1']:.0%} | {r['hit@3']:.0%} | {r['mrr']:.2f} |")
    if args.show_misses:
        name = list(results)[-1]
        print(f"\n{name} 没排第一的问题：")
        for m in results[name]["misses"]:
            got = m["got"] or "（一条都没召回：问题和文档没有共同的词）"
            print(f"- {m['id']} {m['question']}  期望 {m['expected']}，前三是 {got}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# -*- coding: utf-8 -*-
"""Keyword/id baseline retrieval eval over knowledge/dist (no vector DB)."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

from codex_knowledge import DIST, ROOT


def _tokens(s: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", (s or "").lower()) if len(t) > 1}


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        rows.append(json.loads(line))
    return rows


def _doc_blob(row: dict[str, Any]) -> str:
    parts = [
        str(row.get("id") or ""),
        str(row.get("name") or ""),
        str(row.get("title") or ""),
        str(row.get("blurb") or ""),
        str(row.get("body") or ""),
        str(row.get("latex") or ""),
        str(row.get("domain") or ""),
        " ".join(row.get("related_topics") or []),
        " ".join(row.get("methodologies") or []),
        " ".join(row.get("harness_tools") or []),
        " ".join(row.get("tags") or []),
        str(row.get("wikidata_qid") or ""),
    ]
    for sym in row.get("symbols") or []:
        if isinstance(sym, dict):
            parts.append(str(sym.get("meaning") or ""))
            parts.append(str(sym.get("symbol") or ""))
    return " ".join(parts)


def _score(query: str, row: dict[str, Any]) -> float:
    q = _tokens(query)
    if not q:
        return 0.0
    oid = str(row.get("id") or "")
    qnorm = query.lower().replace(" ", "")
    # Exact id mention
    if oid and oid.lower().replace(".", "") in qnorm.replace(".", ""):
        return 1000.0
    blob_tokens = _tokens(_doc_blob(row))
    overlap = float(len(q & blob_tokens))
    # Light boost for id token fragments (controls, pid, margin, …)
    id_tokens = _tokens(oid.replace(".", " ").replace("_", " "))
    overlap += 1.5 * len(q & id_tokens)
    # Prefer denser overlap relative to query size
    overlap += overlap / max(len(q), 1)
    name_tokens = _tokens(str(row.get("name") or row.get("title") or ""))
    overlap += 2.0 * len(q & name_tokens)
    return float(overlap)


def rank(corpus: list[dict[str, Any]], query: str, k: int = 5) -> list[tuple[float, dict[str, Any]]]:
    scored = [(_score(query, row), row) for row in corpus]
    scored.sort(key=lambda x: (-x[0], str(x[1].get("id") or "")))
    return [(s, r) for s, r in scored[:k] if s > 0]


def main() -> int:
    ap = argparse.ArgumentParser(description="Evaluate retrieval against golden questions")
    ap.add_argument(
        "--questions",
        type=Path,
        default=ROOT / "knowledge" / "evals" / "retrieval_questions.yaml",
    )
    ap.add_argument("--k", type=int, default=1, help="hit@k (default 1)")
    ap.add_argument(
        "--require-targets",
        action="store_true",
        help="Fail if any non-negative target id is missing from the pack",
    )
    args = ap.parse_args()

    equations = _load_jsonl(DIST / "equations.jsonl")
    citations = _load_jsonl(DIST / "citations.jsonl")
    topics = _load_jsonl(DIST / "topics.jsonl")
    by_type = {
        "equation": equations,
        "citation": citations,
        "topic": topics,
    }
    all_ids = {
        "equation": {r["id"] for r in equations if "id" in r},
        "citation": {r["id"] for r in citations if "id" in r},
        "topic": {r["id"] for r in topics if "id" in r},
    }

    data = yaml.safe_load(args.questions.read_text(encoding="utf-8")) or {}
    questions = list(data.get("questions") or [])
    if not questions:
        print("ERROR: no questions in", args.questions)
        return 1

    hits = 0
    misses: list[str] = []
    neg_ok = 0
    neg_fail: list[str] = []
    missing_targets: list[str] = []

    for q in questions:
        qid = q.get("id")
        text = q.get("question") or ""
        ttype = q.get("target_type")
        tid = q.get("target_id")
        expect_miss = bool(q.get("expect_miss"))
        corpus = by_type.get(ttype) or []
        if not expect_miss and tid and tid not in all_ids.get(ttype, set()):
            missing_targets.append(f"{qid}: missing {ttype} {tid}")
        ranked = rank(corpus, text, k=max(args.k, 5))
        top_ids = [r.get("id") for _, r in ranked[: args.k]]
        top1 = ranked[0][1].get("id") if ranked else None
        if expect_miss:
            if tid in top_ids:
                neg_fail.append(f"{qid}: expected miss but hit {tid} in top{args.k}={top_ids}")
            else:
                neg_ok += 1
            continue
        if tid in top_ids:
            hits += 1
        else:
            misses.append(f"{qid}: want {tid}, top{args.k}={top_ids} (top1={top1})")

    positive = [q for q in questions if not q.get("expect_miss")]
    print(
        f"hit@{args.k}={hits}/{len(positive)} "
        f"neg_ok={neg_ok}/{sum(1 for q in questions if q.get('expect_miss'))}"
    )
    for m in misses:
        print("MISS:", m)
    for m in neg_fail:
        print("NEG_FAIL:", m)
    for m in missing_targets:
        print("MISSING_TARGET:", m)

    if args.require_targets and missing_targets:
        return 1
    if misses or neg_fail:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

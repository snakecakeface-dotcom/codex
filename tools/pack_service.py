# -*- coding: utf-8 -*-
"""Read-only Codex knowledge pack service (shared by HTTP server + evals)."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from codex_knowledge import (
    DIST,
    load_citations,
    load_concepts,
    load_domains,
    load_equations,
    load_harness_import,
    load_methodologies,
    load_topics,
)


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


def _clean(row: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in row.items() if not str(k).startswith("_")}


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


def score_row(query: str, row: dict[str, Any]) -> float:
    q = _tokens(query)
    if not q:
        return 0.0
    oid = str(row.get("id") or "")
    qnorm = query.lower().replace(" ", "")
    if oid and oid.lower().replace(".", "") in qnorm.replace(".", ""):
        return 1000.0
    blob_tokens = _tokens(_doc_blob(row))
    overlap = float(len(q & blob_tokens))
    id_tokens = _tokens(oid.replace(".", " ").replace("_", " "))
    overlap += 1.5 * len(q & id_tokens)
    overlap += overlap / max(len(q), 1)
    name_tokens = _tokens(str(row.get("name") or row.get("title") or ""))
    overlap += 2.0 * len(q & name_tokens)
    return float(overlap)


def rank_corpus(
    corpus: list[dict[str, Any]], query: str, k: int = 5
) -> list[tuple[float, dict[str, Any]]]:
    scored = [(score_row(query, row), row) for row in corpus]
    scored.sort(key=lambda x: (-x[0], str(x[1].get("id") or "")))
    return [(s, r) for s, r in scored[:k] if s > 0]


@dataclass
class PackService:
    """In-memory read-only pack. Prefer YAML SSOT; fall back to dist JSONL."""

    equations: dict[str, dict[str, Any]] = field(default_factory=dict)
    topics: dict[str, dict[str, Any]] = field(default_factory=dict)
    citations: dict[str, dict[str, Any]] = field(default_factory=dict)
    concepts: dict[str, dict[str, Any]] = field(default_factory=dict)
    domains: list[dict[str, Any]] = field(default_factory=list)
    methodologies: list[dict[str, Any]] = field(default_factory=list)
    harness_tools: dict[str, dict[str, Any]] = field(default_factory=dict)
    matrix: dict[str, Any] = field(default_factory=dict)
    manifest: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def load(cls) -> "PackService":
        equations = load_equations()
        topics = load_topics()
        citations = load_citations()
        concepts = load_concepts()
        domains = load_domains()
        methodologies = load_methodologies()

        # Prefer live SSOT; if empty, use dist snapshots
        if not equations:
            equations = {r["id"]: r for r in _load_jsonl(DIST / "equations.jsonl") if "id" in r}
        if not topics:
            topics = {r["id"]: r for r in _load_jsonl(DIST / "topics.jsonl") if "id" in r}
        if not citations:
            citations = {r["id"]: r for r in _load_jsonl(DIST / "citations.jsonl") if "id" in r}
        if not concepts:
            concepts = {r["id"]: r for r in _load_jsonl(DIST / "concepts.jsonl") if "id" in r}

        harness_tools: dict[str, dict[str, Any]] = {}
        harness = load_harness_import()
        if harness:
            for t in harness.get("tools") or []:
                name = t.get("name")
                if name:
                    harness_tools[name] = t

        matrix: dict[str, Any] = {}
        matrix_path = DIST / "matrix.json"
        if matrix_path.exists():
            matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
        else:
            topic_cell: dict[str, dict[str, int]] = {}
            eq_cell: dict[str, dict[str, int]] = {}
            for t in topics.values():
                for m in t.get("methodologies") or []:
                    topic_cell.setdefault(t["domain"], {})
                    topic_cell[t["domain"]][m] = topic_cell[t["domain"]].get(m, 0) + 1
            for e in equations.values():
                dom = e.get("domain") or "General"
                for m in e.get("methodologies") or []:
                    eq_cell.setdefault(dom, {})
                    eq_cell[dom][m] = eq_cell[dom].get(m, 0) + 1
            matrix = {
                "domains": [d["id"] for d in domains],
                "methodologies": [m["id"] for m in methodologies],
                "topics": topic_cell,
                "equations": eq_cell,
            }

        manifest: dict[str, Any] = {}
        man_path = DIST / "pack_manifest.json"
        if man_path.exists():
            manifest = json.loads(man_path.read_text(encoding="utf-8"))
        else:
            manifest = {
                "name": "codex-knowledge-pack",
                "counts": {
                    "topics": len(topics),
                    "equations": len(equations),
                    "citations": len(citations),
                    "concepts": len(concepts),
                },
            }

        return cls(
            equations=equations,
            topics=topics,
            citations=citations,
            concepts=concepts,
            domains=domains,
            methodologies=methodologies,
            harness_tools=harness_tools,
            matrix=matrix,
            manifest=manifest,
        )

    def health(self) -> dict[str, Any]:
        return {
            "status": "ok",
            "read_only": True,
            "counts": {
                "equations": len(self.equations),
                "topics": len(self.topics),
                "citations": len(self.citations),
                "concepts": len(self.concepts),
                "harness_tools": len(self.harness_tools),
            },
        }

    def lookup_equation(self, eq_id: str) -> dict[str, Any] | None:
        row = self.equations.get(eq_id)
        return _clean(row) if row else None

    def lookup_topic(self, topic_id: str) -> dict[str, Any] | None:
        row = self.topics.get(topic_id)
        if not row:
            return None
        out = _clean(row)
        # Keep body for agents but cap very large payloads in API? keep full for now.
        return out

    def lookup_concept(self, concept_id: str) -> dict[str, Any] | None:
        row = self.concepts.get(concept_id)
        return _clean(row) if row else None

    def lookup_citation(self, cite_id: str) -> dict[str, Any] | None:
        row = self.citations.get(cite_id)
        return _clean(row) if row else None

    def search_pack(
        self,
        query: str,
        *,
        kinds: list[str] | None = None,
        k: int = 5,
    ) -> list[dict[str, Any]]:
        kinds = kinds or ["equation", "topic", "concept", "citation"]
        corpora: list[tuple[str, list[dict[str, Any]]]] = []
        if "equation" in kinds:
            corpora.append(("equation", list(self.equations.values())))
        if "topic" in kinds:
            corpora.append(("topic", list(self.topics.values())))
        if "concept" in kinds:
            corpora.append(("concept", list(self.concepts.values())))
        if "citation" in kinds:
            corpora.append(("citation", list(self.citations.values())))

        hits: list[tuple[float, str, dict[str, Any]]] = []
        for kind, rows in corpora:
            for score, row in rank_corpus(rows, query, k=k):
                hits.append((score, kind, row))
        hits.sort(key=lambda x: (-x[0], x[1], str(x[2].get("id") or "")))
        out: list[dict[str, Any]] = []
        for score, kind, row in hits[:k]:
            item = _clean(row)
            # Drop long bodies from search hits
            if "body" in item and len(str(item["body"])) > 500:
                item["body"] = str(item["body"])[:500] + "…"
            out.append({"kind": kind, "score": score, "id": item.get("id"), "record": item})
        return out

    def list_matrix(
        self,
        domain: str | None = None,
        methodology: str | None = None,
    ) -> dict[str, Any]:
        topics_m = self.matrix.get("topics") or {}
        eqs_m = self.matrix.get("equations") or {}
        if domain:
            topics_m = {domain: (self.matrix.get("topics") or {}).get(domain, {})}
            eqs_m = {domain: (self.matrix.get("equations") or {}).get(domain, {})}
        if methodology:
            def _filter_cell(cell: dict[str, Any]) -> dict[str, Any]:
                return {
                    d: {methodology: ms.get(methodology, 0)}
                    for d, ms in cell.items()
                    if isinstance(ms, dict)
                }

            topics_m = _filter_cell(topics_m)
            eqs_m = _filter_cell(eqs_m)

        topic_hits = [
            _clean(t)
            for t in self.topics.values()
            if (not domain or t.get("domain") == domain)
            and (not methodology or methodology in (t.get("methodologies") or []))
        ]
        eq_hits = [
            _clean(e)
            for e in self.equations.values()
            if (not domain or e.get("domain") == domain)
            and (not methodology or methodology in (e.get("methodologies") or []))
        ]
        return {
            "domain": domain,
            "methodology": methodology,
            "topic_counts": topics_m,
            "equation_counts": eqs_m,
            "topics": [{"id": t["id"], "title": t.get("title"), "domain": t.get("domain")} for t in topic_hits],
            "equations": [
                {"id": e["id"], "name": e.get("name"), "domain": e.get("domain")} for e in eq_hits
            ],
        }

    def resolve_harness_tools(self, eq_id: str) -> dict[str, Any]:
        eq = self.equations.get(eq_id)
        if not eq:
            return {"equation_id": eq_id, "found": False, "tools": []}
        names = list(eq.get("harness_tools") or [])
        tools = []
        missing = []
        for name in names:
            if name in self.harness_tools:
                t = self.harness_tools[name]
                tools.append(
                    {
                        "name": name,
                        "domain": t.get("domain"),
                        "description": t.get("description"),
                        "in_import": True,
                    }
                )
            else:
                missing.append(name)
                tools.append({"name": name, "in_import": False})
        return {
            "equation_id": eq_id,
            "found": True,
            "equation_name": eq.get("name"),
            "tools": tools,
            "missing_from_import": missing,
            "note": (
                "Codex is read-only here. Call engineering-harness dispatch separately "
                "for arithmetic; never invent numeric results."
            ),
        }

    def agent_answer_skeleton(self, query: str) -> dict[str, Any]:
        """Golden path helper: search → top equation → cite + optional harness tools."""
        hits = self.search_pack(query, kinds=["equation", "topic"], k=5)
        top_eq = next((h for h in hits if h["kind"] == "equation"), None)
        top_topic = next((h for h in hits if h["kind"] == "topic"), None)
        eq_id = top_eq["id"] if top_eq else None
        harness = self.resolve_harness_tools(eq_id) if eq_id else None
        return {
            "query": query,
            "must_cite_equation_id": eq_id,
            "must_cite_topic_id": top_topic["id"] if top_topic else None,
            "retrieval": hits,
            "equation": self.lookup_equation(eq_id) if eq_id else None,
            "harness": harness,
            "contract": [
                "Cite must_cite_equation_id in the answer when present.",
                "If harness.tools with in_import=true exist, call harness dispatch for numerics.",
                "Do not invent latex that conflicts with equation.latex.",
            ],
        }

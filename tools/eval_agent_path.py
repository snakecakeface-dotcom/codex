# -*- coding: utf-8 -*-
"""Golden path eval: question → retrieve eq.* → cite id → resolve harness tools."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

from codex_knowledge import ROOT
from pack_service import PackService


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--questions",
        type=Path,
        default=ROOT / "knowledge" / "evals" / "agent_path_questions.yaml",
    )
    ap.add_argument(
        "--via-http",
        action="store_true",
        help="Exercise pack_server over HTTP (server must already be running)",
    )
    ap.add_argument("--base", default="http://127.0.0.1:8787", help="HTTP base URL")
    args = ap.parse_args()

    data = yaml.safe_load(args.questions.read_text(encoding="utf-8")) or {}
    questions = list(data.get("questions") or [])
    if not questions:
        print("ERROR: no questions")
        return 1

    svc = None if args.via_http else PackService.load()
    ok = 0
    fails: list[str] = []

    for q in questions:
        qid = q.get("id")
        text = q.get("question") or ""
        expect_eq = q.get("expect_equation_id")
        require_tool = bool(q.get("require_harness_tool"))
        expect_tool = q.get("expect_harness_tool")

        if args.via_http:
            import json
            import urllib.parse
            import urllib.request

            url = (
                args.base.rstrip("/")
                + "/v1/agent/skeleton?"
                + urllib.parse.urlencode({"q": text})
            )
            with urllib.request.urlopen(url, timeout=10) as resp:
                skeleton = json.loads(resp.read().decode("utf-8"))
        else:
            assert svc is not None
            skeleton = svc.agent_answer_skeleton(text)

        cited = skeleton.get("must_cite_equation_id")
        harness = skeleton.get("harness") or {}
        tool_names = [
            t.get("name")
            for t in harness.get("tools") or []
            if t.get("in_import")
        ]

        if cited != expect_eq:
            fails.append(f"{qid}: cite want {expect_eq}, got {cited}")
            continue
        if not cited:
            fails.append(f"{qid}: missing citation id")
            continue
        if require_tool:
            if expect_tool and expect_tool not in tool_names:
                fails.append(
                    f"{qid}: harness tool want {expect_tool}, got {tool_names}"
                )
                continue
            if not tool_names:
                fails.append(f"{qid}: expected harness tools, got none")
                continue
        ok += 1

    print(f"agent_path_ok={ok}/{len(questions)}")
    for f in fails:
        print("FAIL:", f)
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())

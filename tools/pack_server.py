# -*- coding: utf-8 -*-
"""Read-only HTTP API for the Codex knowledge pack (agent grounding surface)."""
from __future__ import annotations

import argparse
import json
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

from pack_service import PackService

SERVICE: PackService | None = None


def _json_bytes(payload: Any, status: int = 200) -> tuple[int, bytes, str]:
    body = json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")
    return status, body, "application/json; charset=utf-8"


class PackHandler(BaseHTTPRequestHandler):
    server_version = "CodexPack/0.1"

    def log_message(self, fmt: str, *args: Any) -> None:
        # Quieter default logging
        print(f"[pack] {self.address_string()} {fmt % args}")

    def _cors(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def do_OPTIONS(self) -> None:  # noqa: N802
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_GET(self) -> None:  # noqa: N802
        assert SERVICE is not None
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path.rstrip("/") or "/"
        qs = urllib.parse.parse_qs(parsed.query)

        def q1(name: str, default: str | None = None) -> str | None:
            vals = qs.get(name) or []
            return vals[0] if vals else default

        try:
            if path in ("/", "/v1", "/v1/health"):
                status, body, ctype = _json_bytes(SERVICE.health())
            elif path == "/v1/manifest":
                status, body, ctype = _json_bytes(SERVICE.manifest)
            elif path.startswith("/v1/equations/"):
                eq_id = urllib.parse.unquote(path[len("/v1/equations/") :])
                row = SERVICE.lookup_equation(eq_id)
                if not row:
                    status, body, ctype = _json_bytes(
                        {"error": "not_found", "id": eq_id}, 404
                    )
                else:
                    status, body, ctype = _json_bytes(row)
            elif path.startswith("/v1/topics/"):
                tid = urllib.parse.unquote(path[len("/v1/topics/") :])
                row = SERVICE.lookup_topic(tid)
                if not row:
                    status, body, ctype = _json_bytes(
                        {"error": "not_found", "id": tid}, 404
                    )
                else:
                    status, body, ctype = _json_bytes(row)
            elif path.startswith("/v1/concepts/"):
                cid = urllib.parse.unquote(path[len("/v1/concepts/") :])
                row = SERVICE.lookup_concept(cid)
                if not row:
                    status, body, ctype = _json_bytes(
                        {"error": "not_found", "id": cid}, 404
                    )
                else:
                    status, body, ctype = _json_bytes(row)
            elif path == "/v1/search":
                query = q1("q") or q1("query") or ""
                if not query.strip():
                    status, body, ctype = _json_bytes(
                        {"error": "missing_query", "hint": "GET /v1/search?q=..."}, 400
                    )
                else:
                    kinds_raw = q1("kinds") or "equation,topic,concept,citation"
                    kinds = [k.strip() for k in kinds_raw.split(",") if k.strip()]
                    k = int(q1("k") or "5")
                    hits = SERVICE.search_pack(query, kinds=kinds, k=k)
                    status, body, ctype = _json_bytes(
                        {"query": query, "k": k, "kinds": kinds, "hits": hits}
                    )
            elif path == "/v1/matrix":
                payload = SERVICE.list_matrix(
                    domain=q1("domain"), methodology=q1("methodology")
                )
                status, body, ctype = _json_bytes(payload)
            elif path.startswith("/v1/harness_tools/"):
                eq_id = urllib.parse.unquote(path[len("/v1/harness_tools/") :])
                status, body, ctype = _json_bytes(SERVICE.resolve_harness_tools(eq_id))
            elif path == "/v1/agent/skeleton":
                query = q1("q") or q1("query") or ""
                if not query.strip():
                    status, body, ctype = _json_bytes(
                        {"error": "missing_query", "hint": "GET /v1/agent/skeleton?q=..."},
                        400,
                    )
                else:
                    status, body, ctype = _json_bytes(
                        SERVICE.agent_answer_skeleton(query)
                    )
            else:
                status, body, ctype = _json_bytes(
                    {
                        "error": "not_found",
                        "endpoints": [
                            "GET /v1/health",
                            "GET /v1/manifest",
                            "GET /v1/equations/{id}",
                            "GET /v1/topics/{id}",
                            "GET /v1/concepts/{id}",
                            "GET /v1/search?q=&kinds=&k=",
                            "GET /v1/matrix?domain=&methodology=",
                            "GET /v1/harness_tools/{eq_id}",
                            "GET /v1/agent/skeleton?q=",
                        ],
                    },
                    404,
                )
        except Exception as exc:  # noqa: BLE001
            status, body, ctype = _json_bytes(
                {"error": "server_error", "detail": str(exc)}, 500
            )

        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self._cors()
        self.end_headers()
        self.wfile.write(body)


def main() -> int:
    global SERVICE
    ap = argparse.ArgumentParser(description="Codex read-only knowledge pack HTTP API")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8787)
    args = ap.parse_args()

    SERVICE = PackService.load()
    httpd = ThreadingHTTPServer((args.host, args.port), PackHandler)
    print(
        f"Codex pack API (read-only) on http://{args.host}:{args.port}/v1/health "
        f"equations={len(SERVICE.equations)} topics={len(SERVICE.topics)}"
    )
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nshutting down")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

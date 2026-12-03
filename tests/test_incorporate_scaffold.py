from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import incorporate_scaffold as scaffold


class ExistingEquationHitsTests(unittest.TestCase):
    def test_candidate_id_precedes_fuzzy_name_match(self) -> None:
        meta = {"candidate_equation_ids": ["eq.exact"]}
        equations = {
            "eq.fuzzy": {"name": "Ohm's law"},
            "eq.exact": {"name": "Unrelated relation"},
        }

        hits = scaffold._existing_equation_hits(meta, equations, "ohm law")

        self.assertEqual(hits, ["eq.exact", "eq.fuzzy"])

    def test_wikidata_qid_precedes_fuzzy_name_match(self) -> None:
        meta = {"wikidata_qid": "Q123"}
        equations = {
            "eq.fuzzy": {"name": "Pump friction loss"},
            "eq.qid": {"name": "Unrelated relation", "wikidata_qid": "Q123"},
        }

        hits = scaffold._existing_equation_hits(meta, equations, "pump friction loss")

        self.assertEqual(hits, ["eq.qid", "eq.fuzzy"])


class ScaffoldParserTests(unittest.TestCase):
    def test_extracts_latex_and_ignores_missing_formula_placeholder(self) -> None:
        raw = "```LaTeX\n\\Delta p = f L/D\n```"
        missing = "```latex\n(P2534 missing — skip promote)\n```"

        self.assertEqual(scaffold._extract_latex_from_raw(raw), "\\Delta p = f L/D")
        self.assertIsNone(scaffold._extract_latex_from_raw(missing))
        self.assertIsNone(scaffold._extract_latex_from_raw("no formula block"))

    def test_parses_wikidata_parts_with_unknown_symbol_fallback(self) -> None:
        raw = (
            "- part `Q42` symbol=`\\rho` (fill meaning/si_unit on promote)\n"
            "- part `Q43` symbol=` ` (fill meaning/si_unit on promote)\n"
        )

        self.assertEqual(
            scaffold._parse_parts_from_raw(raw),
            [
                {"symbol": "\\rho", "meaning": "Wikidata part Q42 (review)", "si_unit": ""},
                {"symbol": "?", "meaning": "Wikidata part Q43 (review)", "si_unit": ""},
            ],
        )

    def test_harness_suggestions_only_use_tools_in_import_snapshot(self) -> None:
        suggestions = scaffold._suggest_harness_tools(
            "Darcy-Weisbach pressure loss and Reynolds number",
            {"calculate_pressure_loss", "not-a-real-tool"},
        )

        self.assertEqual(suggestions, ["calculate_pressure_loss"])

    def test_source_url_slug_uses_host(self) -> None:
        self.assertEqual(
            scaffold._slug_from_url("https://www.example.org/path/page"),
            "example-org",
        )


class ScaffoldMainTests(unittest.TestCase):
    def _run_scaffold(
        self,
        root: Path,
        batch: Path,
        equations: dict,
        citations: dict,
        harness_tools: set[str] | None = None,
    ) -> None:
        with (
            patch.object(scaffold, "ROOT", root),
            patch.object(scaffold, "load_equations", return_value=equations),
            patch.object(scaffold, "load_citations", return_value=citations),
            patch.object(
                scaffold, "_harness_tool_names", return_value=harness_tools or set()
            ),
            patch.object(sys, "argv", ["incorporate_scaffold.py", str(batch)]),
        ):
            scaffold.main()

    def test_wikidata_batch_drafts_equation_citation_and_updates_status(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            batch = root / "batch"
            batch.mkdir()
            meta = {
                "title": "Darcy pressure loss",
                "slug": "wikidata-darcy",
                "status": "raw",
                "primary_url": "https://www.wikidata.org/wiki/Q123",
                "wikidata_qid": "Q123",
                "domains": ["Mechanical"],
                "methodologies": ["transport-phenomena"],
                "candidate_equation_ids": ["eq.fluids.darcy_weisbach_pressure"],
                "summary": "Darcy pressure loss",
            }
            (batch / "META.yaml").write_text(
                yaml.safe_dump(meta, sort_keys=False), encoding="utf-8"
            )
            (batch / "RAW.md").write_text(
                "```latex\n\\Delta p = f (L/D) \\rho v^2/2\n```\n"
                "- part `Q456` symbol=`\\Delta p`\n",
                encoding="utf-8",
            )

            self._run_scaffold(
                root,
                batch,
                equations={},
                citations={},
                harness_tools={"calculate_pressure_loss"},
            )

            saved_meta = yaml.safe_load((batch / "META.yaml").read_text(encoding="utf-8"))
            equation_path = batch / "drafts" / "eq.fluids.darcy_weisbach_pressure.yaml"
            citation_path = batch / "drafts" / "cite.wikidata-darcy.yaml"
            equation = yaml.safe_load(equation_path.read_text(encoding="utf-8"))
            citation = yaml.safe_load(citation_path.read_text(encoding="utf-8"))
            promote = (batch / "PROMOTE.md").read_text(encoding="utf-8")

            self.assertEqual(saved_meta["status"], "ready")
            self.assertEqual(equation["lifecycle"]["status"], "draft")
            self.assertEqual(equation["wikidata_qid"], "Q123")
            self.assertEqual(equation["symbols"][0]["symbol"], "\\Delta p")
            self.assertEqual(equation["harness_tools"], ["calculate_pressure_loss"])
            self.assertEqual(citation["wikidata_qid"], "Q123")
            self.assertIn("lifecycle.status: draft", promote)

    def test_existing_equation_and_citation_are_reused_without_new_drafts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            batch = root / "batch"
            batch.mkdir()
            meta = {
                "title": "Known formula",
                "slug": "wikidata-known",
                "status": "triaged",
                "primary_url": "https://www.wikidata.org/wiki/Q123",
                "wikidata_qid": "Q123",
                "candidate_equation_ids": ["eq.known"],
            }
            (batch / "META.yaml").write_text(
                yaml.safe_dump(meta, sort_keys=False), encoding="utf-8"
            )
            equations = {"eq.known": {"name": "Different name", "wikidata_qid": "Q123"}}
            citations = {
                "cite.known": {
                    "url": "https://www.wikidata.org/wiki/Q123",
                    "wikidata_qid": "Q123",
                }
            }

            self._run_scaffold(root, batch, equations, citations)

            saved_meta = yaml.safe_load((batch / "META.yaml").read_text(encoding="utf-8"))
            promote = (batch / "PROMOTE.md").read_text(encoding="utf-8")
            drafts = list((batch / "drafts").glob("*.yaml"))

            self.assertEqual(saved_meta["existing_equation_hits"][0], "eq.known")
            self.assertIn("`cite.known`", promote)
            self.assertIn("reuse `eq.known`", promote)
            self.assertEqual(drafts, [])

    def test_url_only_batch_creates_citation_without_equation_draft(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            batch = root / "batch"
            batch.mkdir()
            meta = {
                "title": "Reference topic",
                "slug": "reference-topic",
                "status": "triaged",
                "primary_url": "https://www.example.org/reference",
            }
            (batch / "META.yaml").write_text(
                yaml.safe_dump(meta, sort_keys=False), encoding="utf-8"
            )

            self._run_scaffold(root, batch, equations={}, citations={})

            citation_path = batch / "drafts" / "cite.example-org-reference-topic.yaml"
            citation = yaml.safe_load(citation_path.read_text(encoding="utf-8"))
            promote = (batch / "PROMOTE.md").read_text(encoding="utf-8")

            self.assertEqual(citation["url"], meta["primary_url"])
            self.assertEqual(citation["kind"], "other")
            self.assertIn("(no latex / candidate)", promote)
            self.assertEqual(list((batch / "drafts").glob("eq.*.yaml")), [])



if __name__ == "__main__":
    unittest.main()

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from incorporate_scaffold import _existing_equation_hits


class ExistingEquationHitsTests(unittest.TestCase):
    def test_candidate_id_precedes_fuzzy_name_match(self) -> None:
        meta = {"candidate_equation_ids": ["eq.exact"]}
        equations = {
            "eq.fuzzy": {"name": "Ohm's law"},
            "eq.exact": {"name": "Unrelated relation"},
        }

        hits = _existing_equation_hits(meta, equations, "ohm law")

        self.assertEqual(hits, ["eq.exact", "eq.fuzzy"])

    def test_wikidata_qid_precedes_fuzzy_name_match(self) -> None:
        meta = {"wikidata_qid": "Q123"}
        equations = {
            "eq.fuzzy": {"name": "Pump friction loss"},
            "eq.qid": {"name": "Unrelated relation", "wikidata_qid": "Q123"},
        }

        hits = _existing_equation_hits(meta, equations, "pump friction loss")

        self.assertEqual(hits, ["eq.qid", "eq.fuzzy"])


if __name__ == "__main__":
    unittest.main()

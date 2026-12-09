import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from search_skills import load_records, match_skills
from scale_catalog import inputs


class CinemaCatalogTests(unittest.TestCase):
    def test_workflows_are_searchable_but_not_seeds(self):
        expected = {"era-cinema-vfx-shot", "era-cinema-interchange", "era-cinema-audio-finish"}
        base, _ = inputs()
        self.assertEqual(len(base), 500)
        self.assertFalse(expected & {record["name"] for record in base})
        found = match_skills(load_records(), "era-cinema", category="cinema-production")
        self.assertTrue(expected <= {record["name"] for record in found})
        for record in found:
            if record["name"] in expected:
                self.assertIs(record["catalog_seed"], False)
                self.assertTrue((ROOT / record["path"]).is_file())

    def test_pins_index_complete_audio_skill_set_and_rights_holds(self):
        found = load_records()
        audio = {r["name"]: r for r in match_skills(found, "opendubstage", category="upstream")}
        self.assertEqual(len(audio), 9)
        for record in audio.values():
            self.assertRegex(record["url"], r"/blob/[0-9a-f]{40}/")
        unsafe_records = {r["name"]: r for r in found if r["name"] in {
            "fun-sfx/rights-hold", "ez-corridorkey/restricted",
        }}
        self.assertEqual(len(unsafe_records), 2)
        self.assertTrue(all(r["status"] == "external-reference" for r in unsafe_records.values()))

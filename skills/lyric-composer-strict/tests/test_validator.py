import importlib.util
import copy
import json
import pathlib
import unittest
ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("validate", ROOT / "scripts" / "validate.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
GOOD = json.loads((ROOT / "examples" / "逐行质检卡样例.json").read_text(encoding="utf-8"))

class VerifyAudit(unittest.TestCase):
    def test_complete_example(self):
        self.assertEqual(mod.audit(GOOD), [])
    def test_missing_slot_fails(self):
        d=copy.deepcopy(GOOD)
        d["sections"][0]["lines"][0]["slots"].pop()
        self.assertTrue(any(x[0] == "SYLLABLE_MAP" for x in mod.audit(d)))
    def test_broken_rhyme_fails(self):
        d=copy.deepcopy(GOOD)
        d["sections"][0]["lines"][1]["slots"][-1]["pinyin"] = "shan1"
        self.assertTrue(any(x[0] == "RHYME" for x in mod.audit(d)))
    def test_unreviewed_line_fails(self):
        d=copy.deepcopy(GOOD)
        d["sections"][0]["lines"][0]["checks"]["meaning"]="untested"
        self.assertTrue(any(x[0] == "MANUAL_CHECK" for x in mod.audit(d)))
    def test_identical_pinyin_base_fails(self):
        d=copy.deepcopy(GOOD)
        d["sections"][0]["lines"][1]["slots"][-1]["pinyin"]="tian4"
        self.assertTrue(any(x[0] == "SAME_SOUND" for x in mod.audit(d)))
    def test_tone_and_pitch_requirements(self):
        d=copy.deepcopy(GOOD)
        s=d["sections"][0]["lines"][0]["slots"][0]
        s["pingze"]="仄"
        s["notes"]=[{"pitch":"invented","eighths":0}]
        codes={x[0] for x in mod.audit(d)}
        self.assertTrue({"PINGZE", "PITCH", "DURATION"}.issubset(codes))

if __name__ == "__main__":
    unittest.main()

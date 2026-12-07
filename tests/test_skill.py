from pathlib import Path
import unittest
import zipfile

from build_zip import build_package
from scripts.review_diff import review_diff


class TestAgensiPRReviewerSkill(unittest.TestCase):
    def test_flags_secret_and_eval(self):
        diff = "+api_key = 'sk-1234567890'\n+eval(user_input)\n"
        findings = review_diff(diff)
        rules = {f["rule"] for f in findings}
        self.assertEqual(rules, {"hardcoded_secret", "unsafe_eval"})

    def test_build_zip_has_skill_md(self):
        zp = build_package(Path(__file__).resolve().parent.parent)
        with zipfile.ZipFile(zp, "r") as zf:
            self.assertIn("SKILL.md", zf.namelist())


if __name__ == "__main__":
    unittest.main()

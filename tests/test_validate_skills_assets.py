import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


def _load_validator_module():
    script_path = Path(__file__).resolve().parents[1] / "scripts" / "validate_skills_assets.py"
    spec = importlib.util.spec_from_file_location("validate_skills_assets", script_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


validator = _load_validator_module()


class TestAuditMyanmarUnicodeText(unittest.TestCase):
    def test_clean_unicode_passes_without_errors_or_warnings(self):
        errors, warnings = [], []
        validator.audit_myanmar_unicode_text(
            "အနည်းဆုံး အခကြေးငွေ၊ ပြဿနာ၊ အင်္ဂလိပ်စာ။",
            "fixture",
            errors,
            warnings,
        )
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_visual_vowel_e_before_consonant_is_error(self):
        errors, warnings = [], []
        # U+1031 immediately before U+1000 (က)
        validator.audit_myanmar_unicode_text("\u1031\u1000", "fixture", errors, warnings)
        self.assertEqual(len(errors), 1)
        self.assertIn("Visual-order U+1031", errors[0])

    def test_dangling_virama_is_error(self):
        errors, warnings = [], []
        validator.audit_myanmar_unicode_text("က\u1039 ", "fixture", errors, warnings)
        self.assertEqual(len(errors), 1)
        self.assertIn("Malformed Virama", errors[0])

    def test_zero_width_space_and_medial_order_are_warnings(self):
        errors, warnings = [], []
        validator.audit_myanmar_unicode_text(
            "စာ\u200bသား \u103c\u103b",
            "fixture",
            errors,
            warnings,
        )
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 2)

    def test_zawgyi_like_codepoint_is_warning(self):
        errors, warnings = [], []
        validator.audit_myanmar_unicode_text("text \u1064", "fixture", errors, warnings)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertIn("U+1064", warnings[0])


class TestSkipUnicodeAuditFlag(unittest.TestCase):
    def _write_evals(self, tmp_dir: Path, payload: dict) -> Path:
        evals_path = tmp_dir / "fixtures.json"
        evals_path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        return evals_path

    def test_skip_unicode_audit_suppresses_input_errors(self):
        payload = {
            "test_cases": [
                {
                    "id": "ORTHO-01",
                    "type": "positive",
                    "expected_skill": "burmese-pali-orthography",
                    "skip_unicode_audit": True,
                    "prompt": "သတ်ပုံစစ်ပေးပါ။",
                    "input": "\u1031\u1000",
                    "pass_criteria": ["Fixes visual order"],
                }
            ]
        }
        errors, warnings = [], []
        with tempfile.TemporaryDirectory() as tmp:
            evals_path = self._write_evals(Path(tmp), payload)
            validator.validate_evals(evals_path, errors, warnings)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_without_skip_unicode_audit_flags_input_errors(self):
        payload = {
            "test_cases": [
                {
                    "id": "ORTHO-01",
                    "type": "positive",
                    "expected_skill": "burmese-pali-orthography",
                    "prompt": "သတ်ပုံစစ်ပေးပါ။",
                    "input": "\u1031\u1000",
                    "pass_criteria": ["Fixes visual order"],
                }
            ]
        }
        errors, warnings = [], []
        with tempfile.TemporaryDirectory() as tmp:
            evals_path = self._write_evals(Path(tmp), payload)
            validator.validate_evals(evals_path, errors, warnings)
        self.assertEqual(len(errors), 1)
        self.assertIn("ORTHO-01", errors[0])


class TestValidateSkillsMd(unittest.TestCase):
    def _write_skill_md(self, root: Path, skill_name: str, content: str) -> None:
        skill_dir = root / skill_name
        skill_dir.mkdir(parents=True, exist_ok=True)
        (skill_dir / "SKILL.md").write_text(content, encoding="utf-8")

    def test_folded_description_passes_validation(self):
        skill_name = "burmese-donor-report-writer"
        content = (
            "---\n"
            f"name: {skill_name}\n"
            "description: >\n"
            "  Drafts evidence-grounded Burmese donor reports, indicator variance notes,\n"
            "  and safeguarding updates for NGO and ILO grants.\n"
            "---\n\n"
            "# Donor Report Writer\n"
        )
        errors, warnings = [], []
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write_skill_md(root, skill_name, content)
            validator.validate_skills_md(root, errors, warnings, skill_names=[skill_name])

        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_missing_frontmatter_is_error(self):
        skill_name = "burmese-legal-policy-translator"
        content = "# Legal Policy Translator\n\nNo frontmatter block here.\n"
        errors, warnings = [], []
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write_skill_md(root, skill_name, content)
            validator.validate_skills_md(root, errors, warnings, skill_names=[skill_name])

        self.assertEqual(len(errors), 1)
        self.assertIn("Missing or unclosed YAML frontmatter", errors[0])

    def test_name_mismatch_is_error(self):
        skill_name = "burmese-technical-manual-writer"
        content = (
            "---\n"
            "name: wrong-skill-name\n"
            "description: >\n"
            "  Writes clear step-by-step SOPs, runbooks, and UI walkthroughs in Burmese.\n"
            "---\n"
        )
        errors, warnings = [], []
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._write_skill_md(root, skill_name, content)
            validator.validate_skills_md(root, errors, warnings, skill_names=[skill_name])

        self.assertEqual(len(errors), 1)
        self.assertIn("does not match directory", errors[0])


if __name__ == "__main__":
    unittest.main()

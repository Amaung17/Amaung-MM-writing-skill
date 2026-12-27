#!/usr/bin/env python3
"""Validate Burmese agent skill SKILL.md frontmatter, references/, and evals/ fixtures."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

REQUIRED_TSV_COLUMNS = [
    "source_term",
    "preferred_myanmar",
    "forbidden_variants",
    "register",
    "lock_verbatim",
]

CORE_SKILLS = [
    "burmese-prose-rehumanizer",
    "burmese-pali-orthography",
    "burmese-literary-translator",
    "burmese-legal-policy-translator",
    "burmese-technical-manual-writer",
    "burmese-donor-report-writer",
]

ALLOWED_SKILLS = set(CORE_SKILLS) | {
    "NONE_OR_ORTHOGRAPHY_ONLY",
    "NONE_OR_NONFICTION",
}

# Heuristic patterns for Myanmar Unicode ordering & Zawgyi-like artifacts.
# Visual-order ေ precedes its base consonant, so it is not itself preceded by a
# base consonant/medial. (Original pattern flagged normal syllables like နေ in
# နေထိုင်, where ေ is followed by the next syllable's consonant.)
VISUAL_VOWEL_E_BEFORE_CONSONANT = re.compile(
    r"(?<![\u1000-\u1021\u103b-\u103e])\u1031(?=[\u1000-\u1021])"
)
MEDIAL_RA_BEFORE_YA = re.compile(r"\u103c\u103b")
MEDIAL_HA_BEFORE_WA = re.compile(r"\u103e[\u103b\u103c]?\u103d")
DANGLING_VIRAMA = re.compile(r"\u1039(?![\u1000-\u1021\u1004\u103a])")
ZAWGYI_LIKE_RANGE = re.compile(r"[\u105a-\u1099\u109e-\u109f]")


def _extract_frontmatter_fields(markdown_text: str) -> dict[str, str] | None:
    """Parse minimal YAML frontmatter (top-level scalar/folded/block keys) without PyYAML."""
    lines = markdown_text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None

    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None

    fm_lines = lines[1:end_idx]
    fields: dict[str, str] = {}
    current_key: str | None = None
    current_parts: list[str] = []
    block_mode: str | None = None

    def flush_current() -> None:
        if current_key is None:
            return
        if block_mode == ">":
            value = " ".join(part.strip() for part in current_parts if part.strip())
        elif block_mode == "|":
            value = "\n".join(current_parts).strip()
        else:
            value = " ".join(part.strip() for part in current_parts if part.strip()).strip("'\"")
        fields[current_key] = value

    for line in fm_lines:
        key_match = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", line)
        if key_match and not line.startswith((" ", "\t")):
            flush_current()
            current_key = key_match.group(1).strip()
            raw_val = key_match.group(2).strip()
            current_parts = []
            block_mode = None
            if raw_val in {">", ">-", "|", "|-"}:
                block_mode = raw_val[0]
            elif raw_val:
                current_parts.append(raw_val)
        elif current_key is not None and (line.startswith("  ") or line.startswith("\t")):
            current_parts.append(line.strip())

    flush_current()
    return fields


def validate_skills_md(
    repo_root: Path,
    errors: list[str],
    warnings: list[str],
    skill_names: list[str] | None = None,
) -> None:
    """Validate YAML frontmatter (name, description) across all core SKILL.md files."""
    targets = skill_names if skill_names is not None else CORE_SKILLS

    for skill_dir_name in targets:
        skill_path = repo_root / skill_dir_name / "SKILL.md"
        if not skill_path.exists():
            errors.append(f"Missing SKILL.md for '{skill_dir_name}': {skill_path}")
            continue

        raw_text = skill_path.read_text(encoding="utf-8")
        fields = _extract_frontmatter_fields(raw_text)
        if fields is None:
            errors.append(f"{skill_path}: Missing or unclosed YAML frontmatter block ('---').")
            continue

        name = fields.get("name", "").strip()
        description = fields.get("description", "").strip()

        if not name:
            errors.append(f"{skill_path}: Frontmatter missing required 'name' field.")
        elif name != skill_dir_name:
            errors.append(
                f"{skill_path}: Frontmatter 'name' ('{name}') does not match directory '{skill_dir_name}'."
            )

        if not description:
            errors.append(f"{skill_path}: Frontmatter missing required 'description' field.")
        elif len(description) < 30:
            warnings.append(
                f"{skill_path}: Frontmatter 'description' is very short ({len(description)} chars); "
                "include trigger & negative-trigger guidance."
            )


def audit_myanmar_unicode_text(
    text: str,
    location: str,
    errors: list[str],
    warnings: list[str],
) -> None:
    """Check Myanmar text for Zawgyi-like codepoints and Unicode ordering defects."""
    if not text:
        return

    if "\u200b" in text:
        warnings.append(f"{location}: Zero-width space (U+200B) detected.")

    if VISUAL_VOWEL_E_BEFORE_CONSONANT.search(text):
        errors.append(
            f"{location}: Visual-order U+1031 before consonant detected (likely Zawgyi/non-Unicode)."
        )

    if DANGLING_VIRAMA.search(text):
        errors.append(
            f"{location}: Malformed Virama (U+1039) sequence without valid following base."
        )

    if MEDIAL_RA_BEFORE_YA.search(text):
        warnings.append(
            f"{location}: Medial ordering anomaly (U+103C before U+103B); verify logical order."
        )

    if MEDIAL_HA_BEFORE_WA.search(text):
        warnings.append(
            f"{location}: Medial ordering anomaly (U+103E before U+103D); verify logical order."
        )

    zawgyi_matches = sorted({f"U+{ord(ch):04X}" for ch in ZAWGYI_LIKE_RANGE.findall(text)})
    if zawgyi_matches:
        warnings.append(
            f"{location}: Zawgyi-like/legacy codepoints found ({', '.join(zawgyi_matches)}); "
            "confirm whether intentional ethnic/extended script."
        )


def validate_termbase(tsv_path: Path, errors: list[str], warnings: list[str]) -> None:
    if not tsv_path.exists():
        errors.append(f"Missing termbase file: {tsv_path}")
        return

    raw_bytes = tsv_path.read_bytes()
    if raw_bytes.startswith(b"\xef\xbb\xbf"):
        warnings.append(f"{tsv_path}: UTF-8 BOM detected; prefer UTF-8 without BOM.")

    text = raw_bytes.decode("utf-8")
    reader = csv.DictReader(text.splitlines(), delimiter="\t")

    if reader.fieldnames != REQUIRED_TSV_COLUMNS:
        errors.append(
            f"{tsv_path}: Invalid header {reader.fieldnames}; expected {REQUIRED_TSV_COLUMNS}"
        )
        return

    seen_terms: set[str] = set()
    for row_num, row in enumerate(reader, start=2):
        if None in row or any(v is None for v in row.values()):
            errors.append(f"{tsv_path}:{row_num}: Column count mismatch or malformed tab row.")
            continue

        source = row["source_term"].strip()
        preferred = row["preferred_myanmar"].strip()
        forbidden_raw = row["forbidden_variants"].strip()
        register = row["register"].strip()
        lock_raw = row["lock_verbatim"].strip().lower()

        if not source or not preferred:
            errors.append(f"{tsv_path}:{row_num}: source_term and preferred_myanmar are required.")

        key = source.lower()
        if key in seen_terms:
            errors.append(f"{tsv_path}:{row_num}: Duplicate source_term '{source}'.")
        seen_terms.add(key)

        if lock_raw not in {"true", "false"}:
            errors.append(
                f"{tsv_path}:{row_num}: lock_verbatim must be 'true' or 'false', got '{row['lock_verbatim']}'."
            )

        if not register:
            warnings.append(f"{tsv_path}:{row_num}: Empty register for '{source}'.")

        audit_myanmar_unicode_text(preferred, f"{tsv_path}:{row_num}:preferred_myanmar", errors, warnings)
        audit_myanmar_unicode_text(
            forbidden_raw, f"{tsv_path}:{row_num}:forbidden_variants", errors, warnings
        )

        if "/" in preferred and lock_raw == "true":
            warnings.append(
                f"{tsv_path}:{row_num}: Locked term '{source}' contains '/' variants ('{preferred}')."
            )

        variants = [v.strip() for v in re.split(r"[;|]", forbidden_raw) if v.strip()]
        if preferred in variants:
            errors.append(
                f"{tsv_path}:{row_num}: preferred_myanmar '{preferred}' also appears in forbidden_variants."
            )


def validate_termbase_copies(repo_root: Path, canonical: Path, errors: list[str]) -> None:
    """Every skill carries its own termbase copy; all copies must match the canonical file."""
    if not canonical.exists():
        return
    canonical_bytes = canonical.read_bytes()
    for copy in sorted(repo_root.glob("*/references/termbase-ngo-labor.tsv")):
        if copy.resolve() == canonical.resolve():
            continue
        if copy.read_bytes() != canonical_bytes:
            errors.append(
                f"{copy}: Termbase copy differs from canonical {canonical}; keep all copies in sync."
            )


def validate_evals(evals_path: Path, errors: list[str], warnings: list[str]) -> None:
    if not evals_path.exists():
        errors.append(f"Missing evals file: {evals_path}")
        return

    try:
        data = json.loads(evals_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{evals_path}: Invalid JSON ({exc})")
        return

    cases = data.get("test_cases")
    if not isinstance(cases, list) or not cases:
        errors.append(f"{evals_path}: 'test_cases' must be a non-empty list.")
        return

    seen_ids: set[str] = set()
    for idx, case in enumerate(cases, start=1):
        case_id = str(case.get("id", f"CASE_{idx}")).strip()
        if not case.get("id"):
            errors.append(f"{evals_path}: Test case #{idx} missing 'id'.")
        elif case_id in seen_ids:
            errors.append(f"{evals_path}: Duplicate test case id '{case_id}'.")
        seen_ids.add(case_id)

        case_type = case.get("type")
        expected = case.get("expected_skill")
        forbidden = case.get("forbidden_skill")
        criteria = case.get("pass_criteria")
        skip_audit = bool(case.get("skip_unicode_audit", False))

        prompt_val = case.get("prompt")
        if isinstance(prompt_val, str):
            audit_myanmar_unicode_text(prompt_val, f"{evals_path} ({case_id}).prompt", errors, warnings)

        input_val = case.get("input")
        if isinstance(input_val, str) and not skip_audit:
            audit_myanmar_unicode_text(input_val, f"{evals_path} ({case_id}).input", errors, warnings)

        if expected not in ALLOWED_SKILLS:
            warnings.append(f"{evals_path} ({case_id}): Unknown expected_skill '{expected}'.")

        if forbidden and forbidden == expected:
            errors.append(
                f"{evals_path} ({case_id}): expected_skill and forbidden_skill conflict ('{expected}')."
            )

        if case_type == "negative_trigger" and not forbidden:
            errors.append(
                f"{evals_path} ({case_id}): negative_trigger case must specify 'forbidden_skill'."
            )

        if not isinstance(criteria, list) or not criteria:
            errors.append(f"{evals_path} ({case_id}): 'pass_criteria' must be a non-empty list.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate skill docs, references, and eval fixtures.")
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path("."),
        help="Repository root containing the six SKILL.md directories.",
    )
    parser.add_argument(
        "--termbase",
        type=Path,
        default=Path("burmese-prose-rehumanizer/references/termbase-ngo-labor.tsv"),
        help="Path to TSV termbase file.",
    )
    parser.add_argument(
        "--evals",
        type=Path,
        default=Path("evals/fixtures.json"),
        help="Path to eval fixtures JSON file.",
    )
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    validate_skills_md(args.repo_root, errors, warnings)
    validate_termbase(args.termbase, errors, warnings)
    validate_termbase_copies(args.repo_root, args.termbase, errors)
    validate_evals(args.evals, errors, warnings)

    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)

    if errors:
        print(f"\nValidation FAILED ({len(errors)} error(s), {len(warnings)} warning(s)).")
        return 1

    print(f"\nValidation PASSED (0 errors, {len(warnings)} warning(s)).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
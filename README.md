# Burmese Writing & Orthography Agent Skills

Production-oriented agent skills for Burmese (Myanmar script) prose polishing, Pāḷi/Unicode orthography validation, literary translation, legal/policy translation, technical manuals, and donor reporting. Each skill is kept modular so routing stays deterministic, context stays lean, and domain glossaries or continuity states remain separated from instructions.

Start with `SYSTEM_ROUTING_PROMPT.md`: it decides which single skill handles a request, which skills are forbidden for it, and the sequential pipelines for multi-stage work.

## Included Skills

| # | Skill | Primary domain | Key guardrail / lock |
| :--- | :--- | :--- | :--- |
| 1 | `burmese-prose-rehumanizer` | Rewriting stiff AI/MT Burmese into natural, register-calibrated prose | `termbase-ngo-labor.tsv` (`lock_verbatim = true`); never on binding legal text |
| 2 | `burmese-pali-orthography` | Myanmar Unicode, kinzi, medials, Pāḷi stacking audit | Encoding/spelling only; minimal diff, no prose rewrite |
| 3 | `burmese-literary-translator` | Fiction, memoir, dialogue, subtext translation | Character bible, kinship/honorifics, chapter continuity |
| 4 | `burmese-legal-policy-translator` | Statutes, contracts, MOUs, ILO/NGO policy | Modal calibration (shall/must/may/should), clause structure, termbase locks |
| 5 | `burmese-technical-manual-writer` | Manuals, SOPs, runbooks, UI guides | Action-first numbered steps; UI labels/CLI/paths verbatim |
| 6 | `burmese-donor-report-writer` | Donor progress narratives, variance, logframe, safeguarding | Evidence-grounded indicators; never invent counts or impact |

## Asset & Precedence Rules

1. **Routing first.** `SYSTEM_ROUTING_PROMPT.md` wins over any single skill's self-description. Route by primary intent; never blend conflicting skills in one pass.
2. **Verbatim locks beat style.** Statutory clauses, UI labels, CLI flags, JSON keys, grant IDs, and `lock_verbatim = true` termbase entries are never rewritten for smoothness.
3. **Termbase is shared.** `burmese-prose-rehumanizer/references/termbase-ngo-labor.tsv` is the single source for preferred/forbidden NGO-labour terms (24 rows: the original 20 Gemini proposals plus 4 Thihah-approved locked terms — Labour Dispute Case, Union Leader (Paralegal), အကျိုးခံစားခွင့်ရှိသူ, ဓမ္မတာခွင့်); other skills reference it instead of keeping copies.
4. **References are templates until filled.** Files marked "Template created 2026-12-26" were named in the original conversation but never given contents; they carry structure and examples only, no invented facts. Replace example rows with verified data before relying on them.
5. **Orthography runs last, alone.** `burmese-pali-orthography` may close a pipeline as an encoding/spelling check; it never changes wording, register, or obligations.

## Validation & Testing

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_skills_assets.py \
  --repo-root . \
  --termbase burmese-prose-rehumanizer/references/termbase-ngo-labor.tsv \
  --evals evals/fixtures.json
```

The validator (stdlib only) checks SKILL.md frontmatter (`name`/`description`, name = folder) for all six skills, termbase header/locks/duplicates, eval fixture structure, and Myanmar Unicode ordering/Zawgyi-like artifacts. CI runs the same two commands on pull requests and pushes to `main` (`.github/workflows/validate-skills.yml`).

## Package Layout

```text
burmese-writing-skills/
├── .github/
│   └── workflows/
│       └── validate-skills.yml
├── README.md
├── SYSTEM_ROUTING_PROMPT.md
├── scripts/
│   └── validate_skills_assets.py
├── tests/
│   └── test_validate_skills_assets.py
├── evals/
│   └── fixtures.json
├── burmese-prose-rehumanizer/
│   ├── SKILL.md
│   └── references/
│       ├── termbase-ngo-labor.tsv
│       └── register-presets.json
├── burmese-pali-orthography/
│   ├── SKILL.md
│   └── references/
│       ├── pali-loanwords-allowlist.txt
│       └── unicode-edge-cases.md
├── burmese-literary-translator/
│   ├── SKILL.md
│   └── references/
│       ├── character-bible.md
│       ├── kinship-honorifics.md
│       └── chapter-continuity.json
├── burmese-legal-policy-translator/
│   ├── SKILL.md
│   └── references/
│       ├── statutory-citations.md
│       └── clause-exceptions.md
├── burmese-technical-manual-writer/
│   ├── SKILL.md
│   └── references/
│       ├── ui-glossary.tsv
│       ├── safety-callouts.md
│       └── hardware-env-notes.md
└── burmese-donor-report-writer/
    ├── SKILL.md
    └── references/
        ├── grant-indicators.md
        └── risk-register-notes.md
```

## Source Note

Extracted verbatim from the original Gemini conversation of 2026-12-26 ("မြန်မာစာပေ အရေးအသားကျွမ်းကျင်မှုများ", https://share.gemini.google/ZMZI7ttndICz), where the package existed only as chat text. Deliberate changes made during packaging, and nothing else:

- The three core skills (`burmese-prose-rehumanizer`, `burmese-pali-orthography`, `burmese-literary-translator`) merge the fuller turn 17 versions with the later, shorter turn 35 versions, keeping every section from both.
- `SYSTEM_ROUTING_PROMPT.md` is the turn 23 five-skill routing prompt plus the sixth skill, `burmese-donor-report-writer` (routing row, donor-vs-legal tie-breaker, Donor Report QC pipeline), as the conversation itself directed in turn 27.
- `scripts/validate_skills_assets.py` is the turn 36 validator with one fix: the visual-order U+1031 regex gained a negative lookbehind so correct words like ကြိုးစား (U+1031 after a medial) are not flagged as Zawgyi order.
- `evals/fixtures.json` merges the three original suites (turns 13, 21, 28; 22 cases) into one file, with `"skip_unicode_audit": true` added to the four intentional-error cases (ORTHO-01, ORTHO-02, MANUAL-NEG-02, DONOR-NEG-03) so the validator does not fail on its own test inputs.
- Reference files the conversation named but never wrote are included as clearly marked templates (see Asset & Precedence Rules, rule 4).
- Comparison-driven fixes (2026-12-26, Thihah-approved): every skill carries the priority line "Thihah's instruction and approved terminology override this skill"; the literary explicit-content guardrail was deleted entirely at Thihah's direction; the legal skill's termbase path points to the shared file in `burmese-prose-rehumanizer/references/`; four Thihah-approved locked terms were added to the termbase (20 → 24 rows).

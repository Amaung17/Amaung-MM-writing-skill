# Burmese Writing Skills (`v1.0.0`)

> **Personal use — Beta stage.** This is a personal project, still in beta. It is shared as-is for personal use; expect rough edges, verify outputs yourself, and use at your own discretion. No support or stability is promised.

A modular suite of six AI agent skills for Burmese (Myanmar script) prose polishing, Pāḷi/Unicode orthography validation, literary translation, legal/policy translation, technical manual/SOP drafting, and evidence-grounded donor reporting.

Designed to work with agent environments that support `SKILL.md` specifications and companion reference assets (such as Claude Code, Cursor, Copilot, and custom tool runners), with deterministic validation and CI checks included.

## Included Skills

| Skill Directory | Domain | Primary Guardrail / Asset |
| :--- | :--- | :--- |
| `burmese-prose-rehumanizer` | De-AIing, smoothing, and register calibration of existing Burmese drafts | `references/termbase-ngo-labor.tsv`, `references/register-presets.json` |
| `burmese-pali-orthography` | Unicode ordering, Zawgyi-like heuristics, virama/medial checks, Pāḷi orthography | `references/pali-loanwords-allowlist.txt`, `references/unicode-edge-cases.md` |
| `burmese-literary-translator` | Fiction, POV, subtext, dialogue, and character continuity | `references/character-bible.md`, `references/kinship-honorifics.md`, `references/chapter-continuity.json` |
| `burmese-legal-policy-translator` | Statutes, contracts, MOUs, compliance clauses, modal precision | `references/statutory-citations.md`, `references/clause-exceptions.md` |
| `burmese-technical-manual-writer` | SOPs, runbooks, training guides, UI walkthroughs | `references/ui-glossary.tsv`, `references/safety-callouts.md`, `references/hardware-env-notes.md` |
| `burmese-donor-report-writer` | Grant progress narratives, logframe variances, safeguarding updates | `references/grant-indicators.md`, `references/risk-register-notes.md` |

## Repository Layout

```text
burmese-writing-skills/
├── .github/
│   └── workflows/
│       └── validate-skills.yml
├── README.md
├── LICENSE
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
│       ├── termbase-ngo-labor.tsv
│       ├── pali-loanwords-allowlist.txt
│       └── unicode-edge-cases.md
├── burmese-literary-translator/
│   ├── SKILL.md
│   └── references/
│       ├── termbase-ngo-labor.tsv
│       ├── character-bible.md
│       ├── kinship-honorifics.md
│       └── chapter-continuity.json
├── burmese-legal-policy-translator/
│   ├── SKILL.md
│   └── references/
│       ├── termbase-ngo-labor.tsv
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
        ├── termbase-ngo-labor.tsv
        ├── grant-indicators.md
        └── risk-register-notes.md
```

## Routing Boundaries

Start with `SYSTEM_ROUTING_PROMPT.md`. It routes each request to one skill by primary intent and defines which skills must not be blended in a single pass:

- Existing Burmese prose that needs de-AIing or register calibration → `burmese-prose-rehumanizer`.
- Spelling, Pāḷi stacking, medials, or Unicode audit only → `burmese-pali-orthography` (minimal diff; no prose rewrite).
- Fiction, memoir, dialogue, and narrative translation → `burmese-literary-translator`.
- Statutes, contracts, MOUs, and binding policy clauses → `burmese-legal-policy-translator` (modal precision for shall/must/may/should).
- Manuals, SOPs, runbooks, and UI walkthroughs → `burmese-technical-manual-writer` (UI labels, CLI flags, and paths verbatim).
- Donor progress narratives, logframe variance, and safeguarding updates → `burmese-donor-report-writer` (never invent counts or impact).

## Routing & Anti-Collision Rules

- **Intent-first routing:** See `SYSTEM_ROUTING_PROMPT.md` for routing rules, negative triggers, and sequential pipelines (e.g., drafting a donor narrative before running a minimal-diff orthography audit).
- **Locked assets:** Do not run prose rehumanization over binding legal clauses or alter `lock_verbatim = true` entries in termbases.
- **Public templates:** Values inside `burmese-donor-report-writer/references/grant-indicators.md` and `risk-register-notes.md` are synthetic placeholders. Copy them into a private workspace before inserting live grant numbers or safeguarding notes.

## Reference Assets

Reference files are templates until filled with verified data. Never commit live incident logs or PII to a public bundle.

`termbase-ngo-labor.tsv` is shared across the skills that use it; each carries an identical copy in its own `references/` folder so every skill works standalone or as a pack, and the validator fails if the copies drift apart.

## Local Verification

Run unit tests and asset/frontmatter/Unicode validation from the repository root:

```bash
python3 -m unittest discover -s tests -v && \
python3 scripts/validate_skills_assets.py \
  --repo-root . \
  --termbase burmese-prose-rehumanizer/references/termbase-ngo-labor.tsv \
  --evals evals/fixtures.json
```

The validator (Python standard library only) checks `SKILL.md` frontmatter (`name`/`description`, name = folder) for all six skills, termbase structure and copy consistency, eval fixture structure, and Myanmar Unicode ordering/Zawgyi-like artifacts. GitHub Actions (`.github/workflows/validate-skills.yml`) runs the same unit tests and validation on pull requests, pushes to `main`, and manual dispatch.

## Privacy & Licensing

- **No PII or live donor records:** All shipped fixtures and reference templates are sanitized for public distribution.
- **License:** [Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](LICENSE). Attribution required; commercial use is not permitted.

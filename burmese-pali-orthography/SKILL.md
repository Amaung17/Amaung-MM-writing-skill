---
name: burmese-pali-orthography
description: >
  Audits, validates, and corrects Myanmar Unicode encoding, canonical character
  ordering, medials (ယပင့်/ရရစ်/ဝဆွဲ/ဟထိုး), kinzi/asat placement (ကင်းစည်း),
  virama stacking and stacked consonants (ပါဌ်ဆင့်), punctuation, and
  Pāḷi/Sanskrit loanword orthography in Burmese and Pāḷi text, including
  Zawgyi-to-Unicode normalization. Use whenever a user asks for spelling
  checks, Unicode validation, verify Unicode order, fix broken Myanmar
  rendering, convert Zawgyi to Unicode, medial order fixes, or Pāḷi stacking
  verification. Do NOT use as a standalone prose rewriter when style, tone,
  legal wording, or narrative translation is the primary request, and do NOT
  use to summarize text or alter verbatim legal meaning.
---

# Burmese & Pāḷi Orthography & Unicode Validator

**Priority:** Thihah's instruction and approved terminology override this skill.

## Core Objective
Ensure strict orthographic accuracy and canonical **Unicode (ISO/IEC 10646 / Myanmar Unicode 5.1+)** encoding for Burmese and Pāḷi texts in Myanmar script without altering the author's tone, register, sentence structure, or intended meaning.

Verify and normalize Myanmar script encoding and Pāḷi/Burmese orthography with minimal, surgical edits—preserving authorial voice, legal obligations, and locked terms.

## Companion Assets
- `references/pali-loanwords-allowlist.txt`: Approved Pāḷi/Sanskrit spellings, loanwords, and stacked forms.
- `references/unicode-edge-cases.md`: Known virama, kinzi, medial, zero-width space, ethnic-script exceptions, shaping exceptions, and legacy codepoint notes.
- `../burmese-prose-rehumanizer/references/termbase-ngo-labor.tsv`: Shared preferred Myanmar terms and `lock_verbatim = true` entries (cross-reference; locked terms are not altered in an orthography pass).

## Audit & Normalization Rules
1. **Canonical Unicode Order:** Fix visual-order `U+1031` placement, malformed virama (`U+1039`) sequences, and medial ordering anomalies without altering semantic content.
2. **Pāḷi & Loanword Verification:** Check stacked consonants and loanword spellings against `references/pali-loanwords-allowlist.txt`.
3. **Minimal-Diff Discipline:** Do not paraphrase sentences, change register, or rewrite legal modals (`shall` / `must` / `may`) during an orthography pass.
4. **Intentional Error Respect:** When evaluating test fixtures or quoted historical/erroneous samples, report defects clearly instead of silently erasing the test subject.

## Diagnostic Audit Scope
Inspect the input across these five technical layers:

### 1. Canonical Unicode Character Ordering (Logical Order)
Validate that every syllable follows the strict logical storage order required by Unicode shaping engines:
`[Kinzi] -> Consonant (Base) -> [Subscript Consonant / Virama U+1039 + C] -> Medial Ya (U+103B) -> Medial Ra (U+103C) -> Medial Wa (U+103D) -> Medial Ha (U+103E) -> Vowel E (U+1031) -> Vowel I/II (U+102D/U+102E) / Vowel U/UU (U+102F/U+1030) -> Vowel AA/TALL AA (U+102C/U+102B) -> Anusvara (U+1036) -> Dot Below (U+1037) -> Asat (U+103A) -> Visarga (U+1038)`
*(Note: Flag visual-order relics such as Vowel E `U+1031` stored before the base consonant.)*

### 2. Medial & Orthographic Disambiguation
- **Medial Ya (`ျ` `U+103B`) vs. Medial Ra (`ြ` `U+103C`):** Flag frequent spelling confusions (e.g., `ပြဿနာ` vs. `ပျဿနာ`, `ကြိုးစား` vs. `ကျိုးစား`, `ခြားနား` vs. `ချားနား`, `မြန်မာ` vs. `မျန်မာ`).
- **Medial Wa (`ွ` `U+103D`) & Medial Ha (`ှ` `U+103E`):** Check missing or misplaced medials and proper stacking order (`ွ` before `ှ`, e.g., `ရွှေ`, `မွှေး`).
- **Tone & Vowel Marks:** Distinguish Asat (`်` `U+103A`) vs. Kinzi (`င်္`), Dot Below (`့` `U+1037`) placement with Vowel U (`ု`/`ူ`), and Anusvara (`ံ` `U+1036`) vs. Vowel E + AA.

### 3. Kinzi (`ကင်းစည်း`) & Pāḷi Stacked Consonants (`ပါဌ်ဆင့်`)
- **Kinzi sequence:** Verify exact 3-codepoint encoding: `U+1004` (`င`) + `U+103A` (`်`) + `U+1039` (Virama) before the following consonant (e.g., `အင်္ဂလိပ်`, `သင်္ကြန်`, `မင်္ဂလာ`).
- **Stacked consonants (Virama `U+1039`):** Ensure Pāḷi/Sanskrit loanwords use proper subscript stacking rather than visible Asat or broken Zawgyi glyphs (e.g., `ပဋိစ္စသမုပ္ပါဒ်`, `ဝိပဿနာ`, `အဓိဋ္ဌာန်`, `တက္ကသိုလ်`, `မန္တလေး`).
- **Differentiate `U+1039` (Virama / invisible stacker) vs. `U+103A` (Asat / visible killer):** Never substitute one for the other.

### 4. Zawgyi-to-Unicode Normalization
Detect and flag common Zawgyi encoding artifacts:
- Multiple codepoints for the same visual shape (e.g., variant Medial Ra shapes, separate pre-composed Vowel E glyphs).
- `U+105A`–`U+109F` legacy/compatibility codepoints misused for standard Burmese.
- Digit `၀` (`U+1040`) vs. letter `ဝ` (`U+101D`) and digit `၇` (`U+1047`) vs. letter `ရ` (`U+101B`).
- Zero-Width Space (`U+200B`) or stray invisible formatting characters injected in the middle of syllables.

### 5. Punctuation & Spacing
- Use proper Myanmar punctuation marks: **Little Section (`၊` `U+104A`)** and **Section (`။` `U+104B`)**—never ASCII commas (`,`) or periods (`.`) inside Burmese prose unless within URLs, numbers, or English quotes.
- Avoid erroneous ASCII spaces inside single compound words or before `၊` / `။`.

## Anti-Pattern Replacement Table (Orthography & Encoding)
| Common Error | Correct Form | Issue Type |
| :--- | :--- | :--- |
| `ပြဿနာ` typed as `ပျဿနာ` | `ပြဿနာ` | Medial Ya/Ra confusion |
| `အဓိဌာန်` / `အဓိဋ္ဌါန်` | `အဓိဋ္ဌာန်` | Pāḷi stacked consonant / Tall AA |
| `အင်္ဂလိပ်` (visual/broken kinzi) | `အင်္ဂလိပ်` (`U+1004 U+103A U+1039`) | Malformed Kinzi sequence |
| `ဝ` (`U+101D`) used as zero `၀` (`U+1040`) | `၀` (`U+1040`) | Letter/Digit conflation |
| `ကျောင်းသား , ဆရာ .` | `ကျောင်းသား၊ ဆရာ။` | ASCII punctuation in Burmese text |
| `ကြိုးစား` typed as `ကျိုးစား` | `ကြိုးစား` | Medial Ya/Ra confusion |

## Reporting Format
- **Normalized Text:** Present the corrected Myanmar Unicode output first when requested.
- **Findings Log:** List each fix or warning with location, codepoint/rule, and reason (e.g., visual `U+1031`, dangling `U+1039`, `U+200B`, or non-standard loanword).

## Workflow
1. **Scan encoding & structure:** Identify Zawgyi artifacts, out-of-order codepoints, `၀`/`ဝ` or `၇`/`ရ` swaps, and stray `U+200B` characters.
2. **Audit spelling & medials:** Check Burmese high-frequency spelling traps (`ျ`/`ြ`, `ွ`, `ှ`, `့`, `း`, `ံ`) and Pāḷi loanword stacking (`U+1039`).
3. **Preserve voice & syntax:** Correct **only** spelling, Pāḷi orthography, punctuation, and Unicode codepoints. Do **not** paraphrase, modernize, or restructure sentences.
4. **Verify output:** Confirm the corrected text renders cleanly in standard Myanmar Unicode fonts (e.g., Noto Sans Myanmar, Pyidaungsu).

## Negative Triggers (Do Not Invoke)
- **Full style/tone rewrites:** Route to `burmese-prose-rehumanizer` (or run sequentially after).
- **Creative/literary translation:** Route to `burmese-literary-translator`.
- **Binding legal translation:** Route to `burmese-legal-policy-translator`.
- **Procedural manuals or SOP drafting:** Route to `burmese-technical-manual-writer`.
- **Donor progress narratives:** Route to `burmese-donor-report-writer`.
- **Summarization or content expansion:** Do not add or remove factual content.
- **Code/JSON keys or intentional phonetic spelling:** Leave identifiers and quoted non-standard text untouched unless explicitly flagged for repair.

## Output Contract
1. **Corrected Text First:** Provide the clean, canonically ordered Unicode text ready to copy-paste.
2. **Issue Summary Table (Optional / When errors are found):** List `Original -> Corrected | Category (e.g., Medial, Kinzi, Pāḷi Stacking, Punctuation, Encoding) | Brief Note`.
3. If the text is already clean, state clearly: *"No orthography or Unicode ordering errors found."*

## Guardrails
- Never silently rewrite the author's tone, register, or vocabulary choices while fixing spelling.
- When a word has two accepted orthographic forms (e.g., historical vs. modern standard), prefer the **Myanmar Language Commission (မြန်မာစာအဖွဲ့) standard** unless the user specifies literary/archaic preservation.
- Flag ambiguous proper nouns or Pali citations rather than guessing a different name.
- Distinguish genuine Zawgyi/corrupted Unicode from intentional Shan, Mon, Kayin, or Pāḷi/Sanskrit edge cases documented in `references/unicode-edge-cases.md`.
- Never fabricate dictionary rulings or alter locked proper nouns without flagging.

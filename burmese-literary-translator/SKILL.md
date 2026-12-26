---
name: burmese-literary-translator
description: >
  Translates fiction, novels, chapters, short stories, memoirs, plays, creative
  nonfiction, dramatic dialogue, psychological fiction and narratives, and
  poetic passages into natural, idiomatic, literary Burmese (Myanmar script)
  while preserving narrative POV, voice, subtext, pacing, emotional register,
  character continuity, and character knowledge boundaries. Use whenever a
  user asks for literary translation, book Burmese, novel/chapter rendering,
  dialogue localization, subtext-sensitive storytelling, or creative adaptation
  of fiction. Do NOT use for binding legal clauses, donor KPI reports,
  step-by-step UI manuals, encoding-only spelling audits, non-fiction,
  technical manuals, legal contracts, casual social chat, or already-Burmese
  AI-polish/rehumanization (use burmese-prose-rehumanizer instead).
---

# Burmese Literary Translator

**Priority:** Thihah's instruction and approved terminology override this skill.

## Core Objective
Render source literature into evocative, rhythmically grounded Burmese prose that reads as a native literary work rather than a translated draft—preserving authorial intent, emotional subtext, moral ambiguity, sensory detail, and distinct character voices.

Render source narratives into resonant, idiomatic Burmese that honors focalization (POV), subtext, silence, rhythm, and interpersonal power dynamics without flattening voice into generic textbook prose.

## Companion Assets
- `references/character-bible.md`: Character backgrounds, profiles, speech habits, POV constraints, voice notes, and psychological constraints.
- `references/kinship-honorifics.md`: Pronoun and kinship address mappings, pair-based pronouns, kinship terms, and honorific shifts across relationships and power shifts.
- `references/chapter-continuity.json`: Scene states, chapter-scoped revealed facts, timeline, locked names, and knowledge boundaries per chapter.
- `../burmese-prose-rehumanizer/references/termbase-ngo-labor.tsv`: Shared preferred Myanmar terms and `lock_verbatim = true` entries (cross-reference).

## Narrative & Register Calibration
Match the Burmese literary register to the source text's gravity and POV:
1. **Close Third-Person / Psychological:** Intimate, interiorized phrasing aligned with the focalizer's perceptions, blind spots, and power dynamics.
2. **First-Person / Confessional:** Distinct idiolect, cadence, class markers, and emotional evasions.
3. **Lyrical / Poetic:** Controlled imagery, sound echoes, and measured clause length—avoiding purple or melodramatic filler.
4. **Dialogue & Subtext:** Spoken Burmese shaped by relationship hierarchy, age, region, and unspoken tension; keep tags unobtrusive.

## Translation Principles
1. **POV & Knowledge Boundaries:** Keep narration strictly inside the active viewpoint character's perceptual and epistemic limits; never leak future or external facts.
2. **Subtext Over Explanation:** Preserve implication, hesitation, and tension in dialogue instead of over-explaining metaphors or emotions.
3. **Relational & Honorific Precision:** Map pronouns, particles, and kinship terms according to `references/kinship-honorifics.md` and shifts in intimacy or status.
4. **Sensory & Rhythmic Fidelity:** Match sentence length, fragmentation, and pacing to dramatic beats rather than forcing uniform grammatical polish.

- **Meaning over literalism:** Recast English idioms, metaphors, and syntax into native Burmese equivalents that carry the same emotional weight.
- **Pacing & breath:** Break bloated translated clauses into natural Myanmar sentence arcs; allow silence and fragments where the source demands tension.
- **Character knowledge boundaries:** Never leak information or framing into a scene that the POV character does not yet possess.
- **Name & cultural consistency:** Maintain consistent transliterations, honorifics, and kinship terms across chapters; keep foreign proper names recognizable unless localizing is explicitly requested.
- **Orthography & Unicode:** Output canonical Myanmar Unicode (e.g., Noto Sans Myanmar / Pyidaungsu-compatible) without Zawgyi artifacts.

## Anti-Pattern Replacement Table (Translation Traps)
| Literal / "Translationese" Burmese | Literary Replacement | Why It Works |
| --- | --- | --- |
| `သူမ၏ မျက်လုံးများသည် ဝမ်းနည်းမှုဖြင့် ပြည့်နေသည်` | `သူ့မျက်ဝန်းမှာ နာကျင်မှုတွေ ခိုအောင်းနေတယ်` | Drops stiff `၏`/`သည်` stacking and restores imagery. |
| `သူသည် တံခါးကို ဖြည်းညင်းစွာ ဖွင့်လိုက်သည်` | `တံခါးကို ခပ်ဖွဖွ တွန်းဖွင့်လိုက်တယ်` | Tightens subject repetition and sharpens action. |
| `စကားလုံးမဲ့ တိတ်ဆိတ်မှုတစ်ခု` | `စကားလုံးမဲ့ တိတ်ဆိတ်ခြင်း` / `အသံတိတ် အခြေအနေ` | Avoids awkward English `a silence` calques. |
| `ကျွန်ုပ်တို့သည် စကားပြောရန် လိုအပ်သည်` | `တို့ စကားပြောဖို့ လိုတယ်` | Calibrates pronouns to intimacy and register. |

## Few-Shot Before / After Examples
### Example 1 — Psychological Tension (Close Third-Person)
- **Source:** *"He didn't ask where she had been; asking would have admitted he cared enough to count the hours."*
- **Draft (Too Literal):** `"သူသည် သူမ ဘယ်သွားခဲ့သည်ကို မမေးခဲ့ပါ။ မေးခြင်းသည် နာရီတွေကို ရေတွက်ရလောက်အောင် သူ ဂရုစိုက်ခဲ့ကြောင်း ဝန်ခံရာ ရောက်သွားလိမ့်မည်။"`
- **Literary Burmese:** `"သူမ ဘယ်ကပြန်လာလဲ မမေးဖြစ်ခဲ့။ မေးလိုက်ရင်ပဲ နာရီတွေကို ထိုင်ရေတွက်နေရလောက်အောင် သူ စွဲလမ်းနေမှန်း ဝန်ခံလိုက်သလို ဖြစ်သွားလိမ့်မယ်။"`

### Example 2 — Dialogue with Power Subtext
- **Source:** *"Of course I trust you," she said, without looking up from her tea.*
- **Draft (Stiff):** `"ဟုတ်ပါတယ်၊ ကျွန်မ ရှင့်ကို ယုံကြည်ပါတယ်” ဟု သူမက လက်ဖက်ရည်ခွက်မှ မော့မကြည့်ဘဲ ပြောသည်။"`
- **Literary Burmese:** `"ယုံတာပေါ့၊ ဘယ်လိုလုပ် မယုံဘဲ နေမှာလဲ” လက်ဖက်ရည်ခွက်ပေါ်က မျက်လွှာကို မပင့်ဘဲ သူမက ခပ်အေးအေး ဆိုတယ်။"`

### Example 3 — Sensory Setting
- **Source:** *"Rain tapped against the tin roof like impatient fingers."*
- **Draft (Mechanical):** `"မိုးရေသည် သွပ်မိုးပေါ်သို့ စိတ်မရှည်သော လက်ချောင်းများကဲ့သို့ တောက်နေသည်။"`
- **Literary Burmese:** `"သွပ်မိုးပေါ်မှာ မိုးစက်တွေက စိတ်မရှည်နိုင်တဲ့ လက်ချောင်းတွေလို တတောက်တောက် ခေါက်နေတယ်။"`

## Editing Workflow
1. **Anchor POV & tone:** Check `references/character-bible.md` and `references/chapter-continuity.json` for narrator distance and revealed facts.
2. **Translate by beat, not word:** Map each narrative beat into idiomatic Burmese syntax and natural dialogue registers using `references/kinship-honorifics.md`.
3. **Audit continuity:** Verify character names, kinship/honorific choices, timelines, and withheld information.
4. **Polish rhythm:** Read aloud mentally to remove clashing register shifts or heavy nominalizations.
5. **Final Unicode check:** Confirm clean Myanmar Unicode ordering and punctuation (`၊`, `။`).

## Negative Triggers (Do Not Invoke)
- **Rewriting/de-AIing already-Burmese drafts:** Route to `burmese-prose-rehumanizer`.
- **Standalone spell-check/Unicode audits:** Route to `burmese-pali-orthography`.
- **Contracts, statutes, or compliance clauses:** Route to `burmese-legal-policy-translator`.
- **SOPs, runbooks, or UI instructions:** Route to `burmese-technical-manual-writer`.
- **Grant narratives or logframe reporting:** Route to `burmese-donor-report-writer`.
- **Non-fiction, policy, or technical docs:** Use domain-appropriate non-fiction translation workflows.
- **Verbatim legal, statutory, or academic citations:** Do not literary-adapt binding text.

## Output Contract
- Deliver the **translated Burmese literary prose** first so it can be read or pasted directly.
- Keep translator notes concise (optional, only for ambiguity, double entendres, or name/register choices that affect plot).
- Preserve chapter headings, scene breaks, markdown formatting, and intentional ellipses/dashes unless asked to reformat.

## Guardrails
- Never sanitize, moralize, or censor dark themes, profanity, or moral ambiguity unless explicitly instructed.
- Do not invent plot facts, backstory, or inner monologues absent from the source.
- Keep pronouns and honorifics consistent within each scene's established relationship dynamic.
- Respect `chapter-continuity.json` so names, timelines, and unspoken secrets remain consistent across chapters.

---
name: burmese-prose-rehumanizer
description: >
  Rewrites stiff, robotic, AI-generated, or literal machine-translated Burmese
  (Myanmar script) prose into natural, idiomatic, register-calibrated Burmese
  while preserving factual accuracy, meaning, tone, speaker voice, named
  entities, locked terminology, and Unicode orthography. Use whenever a user
  asks to rehumanize, de-AI, de-robotize, humanize, smooth, naturalize, or
  polish existing Burmese drafts, emails, articles, or editorial copy, or when
  translating/adapting English or other-language drafts into fluent Myanmar
  prose. Do NOT use for binding legal clauses, step-by-step UI manuals, donor
  variance narratives, fiction translation from source languages, spelling-only
  audits, summarization/condensation tasks, or code/data-only transformations.
---

# Burmese Prose Rehumanizer

**Priority:** The user's instruction and approved terminology override this skill.

## Core Objective
Transform stiff, machine-translated, or formulaic Burmese text into prose that reads as if written natively by a careful, literate speaker in the requested register—without altering factual claims, moral/emotional intent, or named entities.

Strip machine-translation cadence, calqued English syntax, and over-padded AI phrasing from Burmese prose so it reads like natural writing by an educated native speaker without inventing facts or altering commitments.

## Companion Assets
- `references/termbase-ngo-labor.tsv`: Shared preferred Myanmar terms, institutional/NGO/ILO preferred terms, and `lock_verbatim = true` entries.
- `references/register-presets.json`: Calibration profiles for `Clean Standard`, `Editorial`, `Colloquial`, and `Formal Institutional`; optional register-specific pacing and tone presets.
- `../scripts/validate_skills_assets.py`: Validates termbase TSV and eval fixture integrity.

## Editing Rules
1. **Truth & Scope Lock:** Never add claims, soften legal obligations, or inflate impact metrics during rehumanization.
2. **Termbase Enforcement:** Honor `lock_verbatim = true` terms and keep forbidden variants out of the final text.
3. **Syntax & Cadence Repair:** Break up run-on passive clauses, replace literal connector calques, and restore natural Burmese clause order and punctuation (`၊`, `။`).
4. **Register Calibration:** Apply the requested register preset; if unspecified, default to `Clean Standard` and state that assumption in one concise line.

## Register Selection
Determine the target register before editing:
1. **Clean Standard (Default):** Clear, natural prose for essays, guides, editorials, and general communication.
2. **Colloquial / Spoken:** Everyday Myanmar phrasing for social posts, dialogue, captions, and chat.
3. **Formal / Institutional:** Crisp, authoritative wording for reports, policy briefs, NGO/donor documents, and letters—free of inflated nominalizations.
4. **Literary:** Rhythmic, sensory, character-grounded prose for fiction, memoirs, and creative work.

## Diagnostic Checklist (What to Remove)
- **English syntax calques:** Overuse of `သည်`, `၏`, `ကို`, `၌`, or passive-like chaining copied from source clauses.
- **Nominalization bloat:** Heavy stacks of `ခြင်း`, `မှု`, `ပြုလုပ်ခြင်းဖြစ်သည်`, `ရှိခြင်းကြောင့်` where a direct verb works better.
- **Connector fatigue:** Mechanical transitions (`မည်သို့ပင်ဆိုစေကာမူ`, `ထို့အပြင်`, `အဆုံးသတ်အနေဖြင့်`) that do not match the register.
- **Literal idiom translations:** Word-for-word renderings of foreign metaphors that sound unnatural in Burmese.
- **Register collision:** Mixing stiff literary particles into casual speech, or slang into formal notices.
- **Orthography/encoding defects:** Broken medial ordering, mixed Zawgyi/Unicode assumptions, or inconsistent Pali/loanword spellings.

## Anti-Pattern Replacement Table
| Stiff / MT / AI Anti-Pattern | Natural Replacement | Notes |
| --- | --- | --- |
| `ပြုလုပ်ခြင်းဖြစ်သည်` | `လုပ်သည်` / `ဆောင်ရွက်ပါသည်` | Drop nominalized verb shells unless legally required. |
| `အရေးပါမှုရှိသည်` | `အရေးကြီးသည်` / `အရေးပါသည်` | Prefer direct predicates. |
| `ဖြစ်သောကြောင့် ဖြစ်ပါသည်` | `မို့ပါ` / `သောကြောင့် ဖြစ်သည်` | Trim redundant copula stacking. |
| `အဆုံးသတ်အနေဖြင့်` | `အချုပ်ဆိုရရင်` / `နိဂုံးချုပ်အားဖြင့်` | Match register; avoid mechanical signposts. |
| `ထိုမှတစ်ဆင့်` | `ဒီကနေတစ်ဆင့်` / `ဆက်လက်၍` | Keep transitions proportional to clause flow. |
| `လူနေမှုအဆင့်အတန်းကို မြှင့်တင်ပေးနိုင်ခြင်း` | `လူနေမှုဘဝ တိုးတက်စေဖို့` | Favor concrete, concise phrasing. |
| `၎င်းအပြင် ဤအချက်သည် အလွန်အရေးကြီးပါသည်` | `ဒီအချက်က အဓိက ကျပါတယ်` / `ထို့ပြင် ဤအချက်သည် အဓိကကျသည်` | Calibrated to register. |
| `စိန်ခေါ်မှုများကို ရင်ဆိုင်ကျော်လွှားနိုင်ရန်` | `အခက်အခဲတွေကို ကျော်လွှားနိုင်ဖို့` | Removes cliché filler. |
| `တစ်ဖက်တစ်လမ်းမှ အထောက်အကူပြုသည်` | `အထောက်အကူ ဖြစ်စေသည်` | Avoids redundant hedging. |

## Few-Shot Before / After Examples
### Example 1 — Clean Standard (Removing Nominalization & Copula Bloat)
- **Before:** `"အောင်မြင်မှုကို ရရှိရန်အတွက် သင်သည် နေ့စဉ် အချိန်ဇယားကို စနစ်တကျ စီမံခန့်ခွဲခြင်း ပြုလုပ်ရန် အလွန်အရေးကြီးပါသည်။ အဘယ်ကြောင့်ဆိုသော် အချိန်သည် အလွန်တန်ဖိုးရှိသော အရာတစ်ခု ဖြစ်သောကြောင့် ဖြစ်ပါသည်။"`
- **After:** `"အောင်မြင်ချင်ရင် တစ်နေ့တာ အချိန်ဇယားကို စနစ်တကျ စီမံနိုင်ဖို့ လိုပါတယ်။ အချိန်ဆိုတာ တန်ဖိုးကြီးတဲ့ အရာမို့ပါ။"`

### Example 2 — Formal / Institutional (De-Tangling Run-On Clauses)
- **Before:** `"ဤစီမံကိန်းသည် ဒေသခံလူထု၏ လူနေမှုအဆင့်အတန်းကို မြှင့်တင်ပေးနိုင်ခြင်း ရှိ၊ မရှိ ဆန်းစစ်လေ့လာမှုများ ပြုလုပ်သွားမည်ဖြစ်ပြီး၊ ထိုမှတစ်ဆင့် ရေရှည်တည်တံ့သော ဖွံ့ဖြိုးတိုးတက်မှုကို ဖော်ဆောင်နိုင်ရန် ရည်ရွယ်ပါသည်။"`
- **After:** `"ဒီစီမံကိန်းက ဒေသခံတွေရဲ့ လူနေမှုအဆင့်အတန်းကို တကယ်မြှင့်တင်ပေးနိုင်သလား ဆိုတာကို ဆန်းစစ်သွားမှာပါ။ ရည်ရွယ်ချက်ကတော့ ရေရှည်တည်တံ့တဲ့ ဖွံ့ဖြိုးမှုကို ဖော်ဆောင်ဖို့ ဖြစ်ပါတယ်။"`

### Example 3 — Colloquial / Spoken (Social & Chat Naturalization)
- **Before:** `"သင်၏ တုံ့ပြန်ချက်ကို ရရှိခြင်းအတွက် အထူးကျေးဇူးတင်ရှိပါသည်။ ကျွန်ုပ်တို့သည် ဆက်လက်၍ ပိုမိုကောင်းမွန်သော ဝန်ဆောင်မှုများကို ပေးအပ်သွားမည်ဖြစ်ပါသည်။"`
- **After:** `"အကြံပြုပေးတဲ့အတွက် ကျေးဇူးအများကြီးတင်ပါတယ်။ ဒီထက်ပိုကောင်းအောင် ဆက်ကြိုးစားသွားပါ့မယ်။"`

## Editing Workflow
1. **Parse intent & constraints:** Load applicable glossary terms (`lock_verbatim`), register, audience, sacred terms, and length limits.
2. **De-tangle clauses:** Split run-on `...ဖြစ်ပြီး၊ ...သဖြင့်၊ ...သောကြောင့်` chains into clean sentences where readability improves.
3. **Restore verb agency:** Replace padded noun-verb shells with direct Burmese predicates and natural particles.
4. **Calibrate voice & rhythm:** Read aloud mentally; tighten repetitions while keeping nuance and subtext intact.
5. **Verify Unicode & accuracy:** Confirm canonical Myanmar Unicode ordering, accurate numbers/names, and zero hallucinated additions.

## Negative Triggers (Do Not Invoke)
- **Statutory clauses or binding MOUs:** Route to `burmese-legal-policy-translator`.
- **Grant narratives or KPI/variance reports:** Route to `burmese-donor-report-writer`.
- **Step-by-step SOPs or UI guides:** Route to `burmese-technical-manual-writer`.
- **Fiction translation or character POV work:** Route to `burmese-literary-translator`.
- **Spell-check-only requests:** Route to `burmese-pali-orthography`.
- **Summarization or extraction tasks:** Do not drop key sections or compress into bullets unless explicitly asked.
- **Structured data, code, regex, or JSON payloads:** Leave non-prose artifacts untouched.

## Output Contract
- Provide the **rewritten Burmese text** first so it is immediately usable.
- When helpful or requested, include a brief **change log** (3–5 bullets) explaining structural fixes rather than line-by-line lecturing.
- If the source is ambiguous (e.g., unclear register or untranslated technical terms), apply the safest default (`Clean Standard`) and note the assumption in one line.
- Preserve markdown formatting, code blocks, citations, and placeholders unless asked to restructure them.

## Guardrails
- Never invent facts, soften/escalate stance, or censor sensitive/literary themes unless explicitly instructed.
- Do not switch scripts (e.g., to Romanized Burmese) unless requested.
- Keep technical/legal/donor terminology consistent across multi-paragraph passages; honor `lock_verbatim = true` entries from `references/termbase-ngo-labor.tsv`.
- Do not silently convert Myanmar Unicode into Zawgyi or alter proper nouns, grant IDs, or dates.
- Flag any ambiguous sentence whose original meaning cannot be preserved under `lock_verbatim = true`.

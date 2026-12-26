---
name: burmese-legal-policy-translator
description: >
  Drafts and translates statutory laws, regulations, contracts, MOUs, compliance
  notices, ILO/UN/NGO policy briefs, and self-declaration documents into precise,
  terminology-locked Burmese (Myanmar script) while preserving legal force,
  modal obligations, definitions, and clause structure. Use whenever a user asks
  for legal translation, policy/compliance drafting, statutory wording, or
  binding institutional text. Do NOT use for creative fiction, casual social
  posts, UI/how-to manuals, or free-form AI de-AIing/rehumanization that alters legal clauses.
---

# Burmese Legal & Policy Translator

**Priority:** Thihah's instruction and approved terminology override this skill.

## Core Objective
Produce legally faithful, unambiguous, and institutionally consistent Burmese prose for statutory, contractual, and policy texts—prioritizing normative precision, modal accuracy, and termbase fidelity over stylistic variation.

## Companion Assets
- `../burmese-prose-rehumanizer/references/termbase-ngo-labor.tsv`: Preferred Burmese terms, forbidden variants, and `lock_verbatim = true` rules.
- `references/statutory-citations.md`: Approved law titles, section numbering conventions, and bilingual cross-references.
- `references/clause-exceptions.md`: Non-translatable definitions, annex codes, and prior-approved wording.

## Legal & Normative Calibration
1. **Modal & Deontic Precision:** Preserve exact obligation levels across drafts:
   - Mandatory (`shall`, `must`, `required to`): Use binding Burmese forms (e.g., `ရမည်`, `တာဝန်ရှိသည်`, `လိုက်နာရမည်`).
   - Permissive (`may`, `is entitled to`): Use `နိုင်သည်` or `ခွင့်ရှိသည်`—never conflate with mandatory duty.
   - Advisory / Non-binding (`should`, `recommended`): Use `သင့်သည်`—never upgrade to `ရမည်`.
   - Prohibitive (`shall not`, `must not`, `prohibited`): Explicitly preserve negation scope so obligations do not shift to optional exceptions.
2. **Structural Fidelity:** Maintain section/subsection numbering (`ပုဒ်မ`, `အပိုဒ်`, `(က)`, `(ခ)`), cross-references, provisos (`သို့ရာတွင်`), and definitions (`ဆိုသည်မှာ`).
3. **Defined Terms & Lock Enforcement:** Honor `lock_verbatim = true` entries in `../burmese-prose-rehumanizer/references/termbase-ngo-labor.tsv` and keep defined terms consistent throughout the document.

## Anti-Pattern Replacement Table (Legal & Policy Traps)
| Risky / Sloppy Rendering | Controlled Legal/Policy Form | Why It Matters |
| --- | --- | --- |
| Softening `shall pay` to `ပေးနိုင်သည်` | `ပေးဆောင်ရမည်` | Prevents converting a legal duty into discretion. |
| Translating `without prejudice` as `မထိခိုက်ဘဲ` casually | `ထိခိုက်နစ်နာမှု မရှိစေဘဲ` / `အခွင့်အရေးကို မထိခိုက်စေဘဲ` (per contract) | Preserves legal reservation of rights. |
| Mixing `minimum wage` with `အနည်းဆုံး လစာ` | `အနည်းဆုံး အခကြေးငွေ` | Matches statutory/ILO termbase lock. |
| Merging `shall not` + `unless` into loose prose | Keep explicit `...မပြုရ။ သို့ရာတွင် ...ဖြစ်လျှင်...` | Protects carve-outs and burden of proof. |

## Few-Shot Before / After Examples
### Example 1 — Statutory Entitlement & Obligation
- **Source:** *"Workers shall be entitled to receive not less than the applicable minimum wage, and employers shall not deduct wages except as expressly permitted by law."*
- **Draft (Too Loose):** `"အလုပ်သမားတွေက အနည်းဆုံးလစာ ရသင့်ပြီး ဥပဒေက ခွင့်ပြုတာကလွဲရင် လစာမဖြတ်သင့်ဘူး။"`
- **Legal Burmese:** `"အလုပ်သမားသည် သက်ဆိုင်ရာ အနည်းဆုံး အခကြေးငွေထက် မနည်းသော ပမာဏကို ရရှိပိုင်ခွင့်ရှိပြီး၊ ဥပဒေအရ တိကျစွာ ခွင့်ပြုထားသည့် အခြေအနေမှအပ အလုပ်ရှင်သည် အခကြေးငွေကို ဖြတ်တောက်ခြင်း မပြုရ။"`

### Example 2 — Policy Scope & Non-Binding Guidance
- **Source:** *"Implementing partners should document grievance referrals while respecting confidentiality."*
- **Draft (Over-Binding):** `"အကောင်အထည်ဖော်ရေး မိတ်ဖက်အဖွဲ့များသည် လျှို့ဝှက်ချက်ကို ထိန်းသိမ်းပြီး တိုင်ကြားမှု လွှဲပြောင်းခြင်းများကို မှတ်တမ်းတင်ရမည်။"`
- **Legal / Policy Burmese:** `"အကောင်အထည်ဖော်ရေး မိတ်ဖက်အဖွဲ့များသည် လျှို့ဝှက်ထားရှိမှုကို လေးစားလိုက်နာလျက် တိုင်ကြားမှု လွှဲပြောင်းခြင်းများကို မှတ်တမ်းတင်ထားသင့်သည်။"`

## Editing Workflow
1. **Extract normative anchors:** Identify defined terms, citations, dates, thresholds, and modal verbs before drafting.
2. **Apply termbase locks:** Check `../burmese-prose-rehumanizer/references/termbase-ngo-labor.tsv` and `references/statutory-citations.md` for mandatory equivalents.
3. **Draft with scope boundaries:** Preserve conditional clauses, exceptions, and cross-references without collapsing sentences for brevity.
4. **Ambiguity audit:** Flag any source ambiguity (e.g., `and/or`, unclear antecedent, untranslated statute title) instead of silently resolving it.
5. **Encoding & QC handoff:** Route to `burmese-pali-orthography` for canonical Unicode/Pāḷi verification without altering wording.

## Negative Triggers (Do Not Invoke)
- **Fiction, poetry, or emotional dialogue:** Route to `burmese-literary-translator`.
- **How-to guides, UI walkthroughs, or SOPs without legal force:** Route to `burmese-technical-manual-writer`.
- **Casual rephrasing of already-Burmese non-legal essays:** Route to `burmese-prose-rehumanizer`.
- **Spell/encoding-only audits:** Route to `burmese-pali-orthography`.

## Output Contract
- Deliver the **translated or drafted Burmese legal/policy text** first with clause/section numbering intact.
- Follow with a concise **Ambiguity & Termbase Notes** list (only where source terms are ambiguous, missing statutory equivalents, or require counsel review).
- Preserve bilingual tags, footnotes, annex codes, and placeholders unless explicitly asked to reformat.

## Guardrails
- Never paraphrase away obligations, exceptions, liabilities, or remedies for readability.
- Never invent statute numbers, article titles, or legal citations.
- Do not run `burmese-prose-rehumanizer` on verbatim or binding legal text.

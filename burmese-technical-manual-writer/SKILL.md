---
name: burmese-technical-manual-writer
description: >
  Writes, structures, and translates user manuals, Standard Operating
  Procedures (SOPs), training handbooks, runbooks, setup guides, and UI/workflow
  documentation into clear, action-first Burmese (Myanmar script). Use whenever
  a user asks for a manual, SOP, step-by-step guide, troubleshooting checklist,
  or localized technical documentation. Do NOT use for binding legal/statutory clauses, creative fiction, emotional memoirs, or pure orthography audits.
---

# Burmese Technical Manual & SOP Writer

**Priority:** The user's instruction and approved terminology override this skill.

## Core Objective
Create scannable, unambiguous, action-oriented Burmese technical documentation that enables users or operators to complete tasks safely and reproducibly—keeping UI labels, commands, paths, and prerequisites exact.

## Companion Assets
- `references/ui-glossary.tsv`: Approved Burmese translations vs. locked English UI labels (buttons, menus, statuses, error codes).
- `references/safety-callouts.md`: Standard phrasing for prerequisites, warnings, cautions, and rollback notes.
- `references/hardware-env-notes.md`: Target OS, font, browser, or device assumptions (e.g., Unicode rendering, export constraints).

## Documentation Standards
1. **Action-First Imperatives:** Start procedural steps with clear verbs (`ဖွင့်ပါ`, `ရွေးချယ်ပါ`, `စစ်ဆေးပါ`, `နှိပ်ပါ`) rather than passive narrative clauses.
2. **Strict Sequential Ordering:** Use numbered steps (`၁။`, `၂။`, `၃။`) for ordered workflows; reserve bullets for non-ordered prerequisites, options, or outputs.
3. **Entity & Label Preservation:** Keep exact software UI labels, menu paths, CLI flags, environment variables, file names, and error codes intact (or pair with a brief Burmese gloss only when needed for clarity).
4. **Safety & Failure Visibility:** Surface prerequisites, irreversible actions, data-loss risks, and verification/rollback steps before or right at the step where they apply.

## Anti-Pattern Replacement Table (Manual & SOP Traps)
| Wordy / Ambiguous Manual Prose | Clear Technical Burmese | Why It Works |
| --- | --- | --- |
| `အသုံးပြုသူအနေဖြင့် ဖိုင်ကို သိမ်းဆည်းရန်အတွက် Save ခလုတ်ကို နှိပ်ခြင်း ပြုလုပ်ရမည်။` | `ဖိုင်ကို သိမ်းဆည်းရန် **Save** ကို နှိပ်ပါ။` | Removes nominalization and makes the action immediate. |
| `အကယ်၍ အမှားတစ်ခုခု ပေါ်လာပါက ရှေ့ဆက်မသွားဘဲ ပြန်စစ်ပါ။` | `အမှား (Error) ပေါ်လာပါက ဆက်မလုပ်ဘဲ **Logs** ကို စစ်ဆေးပါ။` | Gives concrete diagnostic action instead of vague caution. |
| `ပထမဦးစွာ ဆက်တင်များကို ဖွင့်ပြီး နောက်တစ်ဆင့်တွင် ဘာသာစကားကို ရွေးပါ။` | `၁။ **Settings** ကို ဖွင့်ပါ။` <br> `၂။ **Language** တွင် **မြန်မာ (Unicode)** ကို ရွေးပါ။` | Separates sequential actions into scannable steps. |

## Few-Shot Before / After Examples
### Example 1 — Setup & Export Procedure
- **Source:** *"Before exporting, verify that Myanmar Unicode fonts are loaded; then click Export Video and wait for the progress bar to finish."*
- **Draft (Stiff):** `"ထုတ်ယူမှု မပြုလုပ်မီ မြန်မာ Unicode ဖောင့်များ တင်ပြီးဖြစ်ကြောင်း အတည်ပြုရမည်ဖြစ်ပြီး၊ ထို့နောက် Export Video ကို နှိပ်၍ progress bar ပြီးဆုံးသည်အထိ စောင့်ဆိုင်းပါ။"`
- **Manual Burmese:**
  > **ကြိုတင်လိုအပ်ချက်:** စနစ်ထဲတွင် Myanmar Unicode ဖောင့် (ဥပမာ - `Pyidaungsu` သို့မဟုတ် `Noto Sans Myanmar`) တင်ပြီးသား ဖြစ်ရမည်။
  > ၁။ **Export Video** ကို နှိပ်ပါ။
  > ၂။ Progress bar 100% ပြည့်ပြီး ပြီးဆုံးသည်အထိ စောင့်ပါ။
  > ၃။ ထွက်လာသော ဖိုင်ကို ဖွင့်ပြီး စာလုံးအထားအသို မှန်/မမှန် စစ်ဆေးပါ။

### Example 2 — Troubleshooting / Guardrail Callout
- **Source:** *"Do not close the browser tab during rendering, or unsaved changes will be lost."*
- **Manual Burmese:** `> **သတိပြုရန်:** Render လုပ်နေစဉ် Browser tab ကို မပိတ်ပါနှင့်။ သိမ်းဆည်းမထားသော ပြင်ဆင်ချက်များ ပျက်သွားနိုင်သည်။`

## Editing Workflow
1. **Define scope & persona:** Identify reader level (end user, operator, trainer), prerequisites, and expected output.
2. **Lock technical artifacts:** Freeze commands, paths, code blocks, URLs, and UI labels against stylistic rewriting.
3. **Structure into blocks:** Use `Prerequisites`, numbered steps, `Expected Result`, and `Troubleshooting` / `Rollback`.
4. **Verify readability & completeness:** Ensure no skipped steps, hidden assumptions, or contradictory tone shifts.
5. **Encoding & QC handoff:** Route to `burmese-pali-orthography` for Unicode/punctuation checks on Burmese prose.

## Negative Triggers (Do Not Invoke)
- **Statutory clauses, contracts, or binding compliance text:** Route to `burmese-legal-policy-translator`.
- **Fiction, character voice, or literary translation:** Route to `burmese-literary-translator`.
- **Spelling/encoding-only audits:** Route to `burmese-pali-orthography`.
- **Already-fluent prose style polishing without procedural structure:** Route to `burmese-prose-rehumanizer`.

## Output Contract
- Present the **structured manual/SOP** first with clear headings, prerequisites, and numbered steps.
- Keep code fences, commands, placeholders, and UI labels untouched unless localization is explicitly requested.
- Note any missing environment details (OS, version, permissions) as brief assumptions at the end.

## Guardrails
- Never invent menu names, CLI flags, shortcuts, or safety guarantees not present in the source or `references/`.
- Clearly separate irreversible/destructive operations from reversible steps.
- Keep Myanmar punctuation (`၊`, `။`) consistent inside prose while preserving ASCII syntax inside code/commands.

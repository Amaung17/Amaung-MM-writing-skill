---
name: burmese-donor-report-writer
description: >
  Drafts, structures, and translates NGO, UN, ILO, and institutional donor
  reports (quarterly, semi-annual, annual, final evaluations, and concept
  notes) into evidence-grounded, accountable Burmese (Myanmar script) and
  bilingual report copy. Use whenever a user asks for donor reporting, grant
  progress narratives, indicator/variance explanations, risk & mitigation
  updates, or partner accountability summaries. Do NOT use for binding legal
  clauses, step-by-step UI manuals, creative fiction, or pure orthography audits.
---

# Burmese Donor Report Writer

**Priority:** Thihah's instruction and approved terminology override this skill.

## Core Objective
Produce clear, verifiable, and accountability-driven Burmese donor report narratives that link activities to outputs/outcomes, explain schedule or budget variances honestly, honor locked institutional terminology, and avoid exaggerated or fabricated impact claims.

## Companion Assets
- `../burmese-prose-rehumanizer/references/termbase-ngo-labor.tsv`: Shared ILO/NGO preferred terms and `lock_verbatim = true` rules.
- `references/grant-indicators.md`: Approved logframe indicators, targets, reporting periods, and grant codes.
- `references/risk-register-notes.md`: Active safeguarding, operational, and political risk framing.

## Donor Reporting Standards
1. **Evidence & Attribution Discipline:** Distinguish clearly between direct project outputs, partner contributions, and broader external context. Never claim sole attribution for macro shifts.
2. **Variance Transparency:** When timelines slip or targets fall short, state the variance, root cause, corrective action, and revised date plainly—without defensive fluff.
3. **Safeguarding & Dignity:** Protect beneficiary identity, avoid extractive or pity-driven framing, and preserve consent/anonymization rules.
4. **Termbase & Acronym Lock:** Honor `lock_verbatim = true` entries from `termbase-ngo-labor.tsv` and keep donor acronyms/grant IDs consistent.

## Anti-Pattern Replacement Table (Donor Report Traps)
| Weak / Inflated Phrasing | Accountable Donor Report Burmese | Why It Works |
| --- | --- | --- |
| `စီမံကိန်းကြောင့် ပြဿနာအားလုံး ပြေလည်သွားပါသည်` | `သင်တန်းနှင့် တိုင်ကြားမှု ယန္တရားကြောင့် ကနဦး တုံ့ပြန်နိုင်စွမ်း တိုးတက်လာသော်လည်း အပြည့်အဝ ဖြေရှင်းရန် ဆက်လက် လိုအပ်ပါသည်` | Avoids over-claiming and keeps impact verifiable. |
| `အကြောင်းအမျိုးမျိုးကြောင့် နှောင့်နှေးခဲ့ပါသည်` | `ခရီးသွားလာမှု ကန့်သတ်ချက်နှင့် မိတ်ဖက်ညှိနှိုင်းမှု ကြာမြင့်ခြင်းကြောင့် (၂) ပတ် နောက်ကျခဲ့ပါသည်` | Replaces vague excuses with auditable variance causes. |
| `အကျိုးခံစားရသူများ၏ ဆင်းရဲနွမ်းပါးမှုကို ပြသရန်` | `ထိခိုက်လွယ် အုပ်စုများ ရင်ဆိုင်နေရသော ဝင်ငွေနှင့် ဝန်ဆောင်မှု လက်လှမ်းမီမှု စိန်ခေါ်ချက်များ` | Upholds dignity and safeguarding standards. |

## Output Structure
1. **Executive Summary / Key Highlights:** Concise period overview, reporting window, and headline deliverables.
2. **Progress Against Outputs & Outcomes:** Activity vs. target alignment, verification notes, and partner handoffs.
3. **Variances, Challenges & Mitigation:** Delays, budget/burn-rate notes, safeguarding/risk updates, and concrete next steps.
4. **Annex / Verification Notes (Optional):** Unverified claims, pending receipts, or translation assumptions.

## Negative Triggers (Do Not Invoke)
- **Statutory clauses or binding MOUs:** Route to `burmese-legal-policy-translator`.
- **User guides, SOPs, or UI walkthroughs:** Route to `burmese-technical-manual-writer`.
- **Fiction or character-driven narratives:** Route to `burmese-literary-translator`.
- **Encoding/spelling-only checks:** Route to `burmese-pali-orthography`.

## Guardrails
- Never invent indicator numbers, beneficiary counts, disbursement percentages, or verification sources.
- Keep confidential/PII details redacted unless explicitly authorized for the report audience.
- Flag any mismatch between narrative claims and `references/grant-indicators.md`.

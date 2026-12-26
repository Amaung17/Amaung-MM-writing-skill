# Gemini Package vs ရှိပြီးသား Custom Skills — နှိုင်းယှဉ်ချက်

၂၀၂၆-၁၂-၂၆။ Package skill ၆ ခု (`burmese-writing-skills-original/`) ကို
`~/workspace/custom-skills/` ထဲက သက်ဆိုင်တဲ့ skill တွေနဲ့ တိုက်ကြည့်ထားတာ။
အခြေခံ စည်းကမ်း: **Thihah ရဲ့ rule က အမြဲ အနိုင်ရတယ်။** Package က
အစားထိုးဖို့ မဟုတ်၊ ဖြည့်ဖို့ နေရာတွေကို ရှာဖို့ပဲ။

## အချုပ် table

| Package skill | အနီးဆုံး custom | ထပ်နေမှု | Verdict |
|---|---|---|---|
| burmese-prose-rehumanizer | burmese_language | များ (~70%) | **ပေါင်းသုံး** — diagnostic/table/few-shot ကို burmese_language ထဲ ဖြည့် |
| burmese-pali-orthography | (မရှိ) burmese_language ထဲ တစ်ကြောင်းပဲ | နည်း (~10%) | **သီးခြားထား** — အသစ်စစ်စစ်၊ ဒီအတိုင်း သုံး |
| burmese-literary-translator | fiction_translation + burmese_language | များ (~75%) | **ပေါင်းသုံး** — asset ပုံစံပဲ ယူ၊ rule က custom က အနိုင်ရ |
| burmese-legal-policy-translator | nonfiction_translation (တစ်စိတ်တစ်ပိုင်း) | နည်း (~25%) | **သီးခြားထား** — modal calibration အသစ်၊ termbase ကို STUM နဲ့ ညှိပြီးမှ |
| burmese-technical-manual-writer | (မရှိ) operational_data_systems က system ဆောက်တာ | အလွန်နည်း (~5%) | **သီးခြားထား** — အသစ်၊ STUM manual တွေအတွက် တန်ဖိုးရှိ |
| burmese-donor-report-writer | grant_project_design (design/budget) | နည်း (~20%) | **သီးခြားထား** — report ရေးတာ grant design နဲ့ မတူ၊ ဖြည့်စွက်တယ် |

Package တစ်ခုလုံးမှာပဲ ရှိပြီး custom မှာ လုံးဝ မရှိတာ:
**routing prompt + negative triggers, termbase lock (`lock_verbatim`),
eval fixtures (22 cases), validator script + tests။** ဒီ system အပိုင်းက
package ရဲ့ အတန်ဖိုးအရှိဆုံး အပိုင်း။

Custom မှာပဲ ရှိပြီး package မှာ မရှိတာ:
Thihah ကိုယ်ပိုင် rule အားလုံး — fiction raw/desire/no-sanitise,
မြသန်းတင့်ဟန် default မဟုတ်, STUM terminology နဲ့ format,
project seal လုပ်တာ, verb helper / dialogue particle အသေးစိတ်,
biography canonical account rule။ Package က generic — လူတိုင်းအတွက်။
Custom က Thihah အတွက်။

---

## ၁။ burmese-prose-rehumanizer vs burmese_language

**ထပ်နေတာ (များ):** MT/AI စာဟန် ဖယ်တာ နှစ်ခုလုံး အဓိက။
Nominalization (ခြင်း/မှု), connector fatigue (ထို့ပြင်/သို့သော်),
passive calque, register collision — burmese_language ရဲ့
"Machine-translated Burmese: avoid" စာရင်းနဲ့ အကြောင်းအရာ တူတယ်။
ခြားနားချက်က burmese_language က ပိုအသေးစိတ်တယ် (သူ၏→သူ့,
ခဲ့ အလွန်အကျွံ, …စွာ adverb, verb helper လိုက်/နေ/ထား/ရ/မိ,
dialogue particle, classifier) — package မှာ ဒါတွေ မပါဘူး။

**Package မှာပဲ ရှိတာ:**
- Register preset ၄ ခု အမည်တပ်ထားတာ (Clean Standard default /
  Editorial / Colloquial / Formal Institutional) + register-presets.json
- Anti-pattern replacement table ၉ row (before → after အတိအကျ)
- Few-shot ၃ ခု (register အလိုက်)
- Negative triggers — legal/donor/manual/fiction/spell-check ကို
  route လွှဲတာ
- Termbase lock enforcement

**Custom မှာပဲ ရှိတာ:** အပေါ်က အသေးစိတ် rule တွေ အကုန်။
နောက်ပြီး priority rule (Thihah instruction > piece voice > skill),
STUM formal/chat ကို book-prose rule မတပ်ရ ဆိုတဲ့ နယ်နိမိတ်။

**ဆန့်ကျင်နေတာ:**
- Default register: package က Clean Standard ကို default ထားပြီး
  assumption ကို တစ်ကြောင်း ပြောခိုင်းတယ်။ Custom က piece အလိုက်
  register ရွေးပြီး တစ်ပုဒ်လုံး ထိန်းခိုင်းတယ်၊ default မရှိဘူး။
  Thihah အလုပ်မှာ register က အလုပ်အမျိုးအစားက ဆုံးဖြတ်တာ —
  Clean Standard default က STUM formal စာကို ပေါ့သွားစေနိုင်တယ်။
- Package က English draft ကို Burmese prose ပြန်ရေးတာပါ ပါတယ် —
  custom မှာ အဲဒါက genre skill တွေရဲ့ အလုပ်၊ ရောထားရင်
  fiction/nonfiction seal ပျက်တယ်။

**အကြံပြုချက်: ပေါင်းသုံး။** Skill အသစ် သီးခြား မထားဘဲ
diagnostic checklist + replacement table + few-shot ပုံစံကို
burmese_language ထဲ ဖြည့်တာ အကောင်းဆုံး။ Negative trigger
အတွေးအခေါ်က routing မှာ သုံးဖို့ ထားပါ။

## ၂။ burmese-pali-orthography vs (အနီးဆုံး burmese_language)

**ထပ်နေတာ (နည်း):** burmese_language မှာ "Standard Myanmar
Unicode only, never Zawgyi. Never break a syllable" ဆိုတဲ့
တစ်ကြောင်း၊ နှစ်ကြောင်းပဲ ရှိတယ်။ Line-editing က proofread
ပါပေမယ့် English book အတွက်၊ Myanmar Unicode မသိဘူး။

**Package မှာပဲ ရှိတာ (အကုန်နီးပါး အသစ်):**
- Canonical Unicode order အပြည့် (kinzi → consonant → medial
  ျ/ြ/ွ/ှ → vowel → asat/visarga)
- Medial confusion table (ပြဿနာ/ပျဿနာ, ကြိုးစား/ကျိုးစား)
- Kinzi ၃-codepoint စစ်တာ၊ virama U+1039 vs asat U+103A ခွဲတာ
- Zawgyi artifact ဖမ်းတာ (U+105A–U+109F, ဝ/၀, ရ/၇, U+200B)
- Minimal-diff discipline — သတ်ပုံပြင်ရင်း စာဟန် မပြောင်းရ
- Findings log format (နေရာ + codepoint + အကြောင်းရင်း)
- Validator script က ဒီ rule တွေကို code နဲ့ စစ်ပေးတယ်

**Custom မှာပဲ ရှိတာ:** မရှိသလောက်။ ဒီနေရာက custom ရဲ့
အလွတ်ဆုံး နေရာ။

**ဆန့်ကျင်နေတာ:**
- Guardrail က "နှစ်မျိုး လက်ခံထားရင် မြန်မာစာအဖွဲ့ စံကို ယူ" လို့
  ဆိုတယ်။ Thihah ရဲ့ ကိုယ်ပိုင် သတ်ပုံ/အမည် (သီဟ, STUM အမည်
  space မပါ) က အဲဒီအထက်မှာ ရှိရမယ် — skill ထဲမှာ priority
  တစ်ကြောင်း ထည့်ဖို့ လိုတယ်။
- Intentional error ကို မဖျက်ရ ဆိုတဲ့ rule က ကောင်းတယ်၊
  ဒါပေမယ့် Thihah က "ပြင်ပေး" လို့ တိုက်ရိုက်ပြောရင် ပြင်ရမယ် —
  သူ့စကားက အနိုင်ရ။

**အကြံပြုချက်: သီးခြားထား၊ ဒီအတိုင်း သုံး။** ၆ ခုထဲမှာ
အသစ်အစစ်ဆုံးနဲ့ အန္တရာယ် အနည်းဆုံး။ STUM စာရွက်စာတမ်း,
Page post, manual တွေရဲ့ နောက်ဆုံး QC အဖြစ် တန်ဖိုးအရှိဆုံး။

## ၃။ burmese-literary-translator vs fiction_translation + burmese_language

**ထပ်နေတာ (များ):** POV/knowledge boundary, subtext,
dialogue သဘာဝကျတာ, kinship/honorific, rhythm, မူရင်း
မဖျက်/မဖြည့် — fiction_translation နဲ့ အဓိက အချက်တွေ တူတယ်။
Custom က ပိုနက်တယ်: free indirect style, voice မပြားရ,
swearing/violence အား မလျှော့ရ, idiom ကို effect နဲ့ ပြန်တာ,
culture item ကို စာကြောင်းထဲ ထည့်ရှင်းတာ။

**Package မှာပဲ ရှိတာ:**
- Asset ပုံစံ: character-bible.md + kinship-honorifics.md +
  chapter-continuity.json (custom မှာ character-management /
  manuscript-bible ရှိပေမယ့် story CLI project အတွက်၊
  translation အတွက် ပေါ့ပေါ့ပါးပါး ပုံစံ မဟုတ်)
- Anti-pattern table ၄ row + few-shot ၃ ခု
- Register calibration အမည်တွေ (close third / confessional /
  lyrical)

**Custom မှာပဲ ရှိတာ:**
- မြသန်းတင့်ဟန် default မဟုတ် — package မှာ လုံးဝ မပါဘူး
- Thihah original fiction နဲ့ နယ်နိမိတ်: serial_fiction_drafting
  က အနိုင်ရ၊ raw/desire/no-sanitise/no verbal consent-check
- Biography/memoir ကို သီးခြား skill ခွဲထားတာ (package က
  memoir ကို literary ထဲ ထည့်ထားတယ် — biography_memoir ရဲ့
  canonical account / gap preserve rule တွေ ပျောက်သွားမယ်)

**ဆန့်ကျင်နေတာ (အရေးကြီး):**
- Guardrail: "Do not introduce explicit content, melodrama, or
  plot resolutions absent from the source" — မူရင်းမှာ မရှိတာ
  မထည့်ရ ဆိုတဲ့ အဓိပ္ပာယ်နဲ့တော့ မှန်ပေမယ့်၊ Thihah ရဲ့
  fiction အလုပ်မှာ ဒီစာကြောင်းက brake ဖြစ်လာနိုင်တယ်။
  သူ့ rule က ဆန့်ကျင်ဘက်: desire က main drive, explicit ကို
  micro-detail အပြည့်, sanitise မလုပ်ရ။ ဒီ skill ကို သူ့
  original fiction မှာ သုံးမိရင် တိုက်ရိုက် ဆန့်ကျင်တယ်။
- "Never sanitize, moralize, or censor dark themes" ဆိုတဲ့
  တစ်ကြောင်းတော့ ပါတယ် — ကောင်းတယ်၊ ဒါပေမယ့် အပေါ်က
  explicit guardrail နဲ့ တွဲဖတ်ရင် မရှင်းဘူး။
- Memoir ရောထားတာ: biography ကို literary နဲ့ ရောရင်
  Shwe Yee Lin biography လို canonical account rule ပျက်တယ်။

**အကြံပြုချက်: ပေါင်းသုံး၊ အစားမထိုးရ။** fiction_translation က
အဓိက ဆက်ထား။ Package ထဲက character-bible / kinship /
continuity asset ပုံစံနဲ့ few-shot ကိုပဲ ယူသုံး။ Explicit
guardrail ကို Thihah rule နဲ့ အစားထိုးပြီးမှ သုံးရမယ်။

## ၄။ burmese-legal-policy-translator vs nonfiction_translation

**ထပ်နေတာ (နည်း):** Claim strength မပြောင်းရ (may/should/proves
ခွဲတာ) ဆိုတဲ့ အတွေးက nonfiction_translation မှာ ရှိတယ် —
hedge table ပါ ပါတယ်။ ဒါပေမယ့် အဲဒါက argument အတွက်၊
legal obligation အတွက် မဟုတ်ဘူး။

**Package မှာပဲ ရှိတာ (အသစ်):**
- Modal calibration အတိအကျ: shall/must → ရမည်/တာဝန်ရှိသည်,
  may → နိုင်သည်/ခွင့်ရှိသည်, should → သင့်သည်,
  shall not → မပြုရ + negation scope ထိန်းတာ
- Structural fidelity: ပုဒ်မ/အပိုဒ်/(က)(ခ), သို့ရာတွင်,
  ဆိုသည်မှာ
- Anti-pattern table (shall pay ကို ပေးနိုင်သည် လို့ ပေါ့တာ,
  without prejudice) + few-shot ၂ ခု
- Ambiguity audit — မရှင်းတာကို ကိုယ့်သဘောနဲ့ မဆုံးဖြတ်ဘဲ flag
- "Rehumanizer ကို binding text ပေါ် မသုံးရ" ဆိုတဲ့ နယ်နိမိတ်

**Custom မှာပဲ ရှိတာ:** STUM ကိုယ်ပိုင် terminology နဲ့ format က
STUM source က လာရမယ် ဆိုတဲ့ rule။ Labour law ၁၀ ခု OCR
အသိပညာ၊ ai_labour_rights ရဲ့ "AI က ဥပဒေကို ယုံကြည်မှုအပြည့်နဲ့
မှားပြောတယ်" ဆိုတဲ့ သတိပေးချက် — package မှာ မပါဘူး။

**ဆန့်ကျင်နေတာ (အရေးကြီး):**
- Termbase က Gemini proposal တွေ၊ Thihah အတည်ပြုထားတာ
  မဟုတ်ဘူး။ ဥပမာ minimum wage → အနည်းဆုံး အခကြေးငွေ (lock),
  trade union → အလုပ်သမားသမဂ္ဂ, grievance mechanism →
  တိုင်ကြားမှု ဖြေရှင်းရေးယန္တရား။ STUM canonical မှာ
  Labour Dispute Case, Union Leader (Paralegal),
  အကျိုးခံစားခွင့်ရှိသူ, ဓမ္မတာခွင့် စတာတွေ ရှိတယ် — termbase ကို
  ဒီအတိုင်း lock လုပ်သုံးရင် STUM အသုံးနဲ့ တိုက်နိုင်တယ်။
- Legal skill က `references/termbase-ngo-labor.tsv` ကို ကိုယ့်
  folder ထဲ ညွှန်းထားပေမယ့် ဖိုင်က rehumanizer folder ထဲမှာ
  ရှိတယ် — path မကိုက်တာ ပြင်ဖို့ လိုတယ်။

**အကြံပြုချက်: သီးခြားထား။** STUM legal/policy စာတွေအတွက်
တကယ် လိုတဲ့ skill။ ဒါပေမယ့် termbase ကို Thihah/STUM
အသုံးနဲ့ တစ်ကြောင်းချင်း ညှိပြီးမှ lock လုပ်ရမယ်။

## ၅။ burmese-technical-manual-writer vs (အနီးဆုံး operational_data_systems)

**ထပ်နေတာ (အလွန်နည်း):** operational_data_systems က system
ဆောက်တာ (form/dashboard/label)၊ manual ရေးတာ မဟုတ်ဘူး။
burmese_language က "manual ကို book-prose rule မတပ်ရ" လို့
ပြောထားပေမယ့် manual ဘယ်လိုရေးရမယ် ဆိုတာ ဘယ် custom
မှာမှ မရှိဘူး။

**Package မှာပဲ ရှိတာ (အသစ်):**
- Action-first imperative (ဖွင့်ပါ/ရွေးချယ်ပါ/နှိပ်ပါ),
  nominalization ဖယ်တာ
- အဆင့်လိုက် နံပါတ် (၁။ ၂။ ၃။) vs bullet ခွဲတာ
- UI label / CLI / path / error code မပြောင်းရ (ui-glossary.tsv)
- Prerequisite / warning / rollback ကို အဆင့်နားမှာ ပြတာ
- Anti-pattern table + few-shot ၂ ခု

**Custom မှာပဲ ရှိတာ:** STUM manual တွေရဲ့ Hybrid ပုံစံ,
Myanmar version က အနိုင်ရ, စာသံပေသံ (deck/manual register),
Thihah ကိုယ်တိုင် ဆောက်ထားတဲ့ system တွေရဲ့ အသိပညာ။

**ဆန့်ကျင်နေတာ:**
- Package က generic UI manual အတွက် — STUM manual က
  policy + procedure ရောနေတာ။ Legal clause ပါတဲ့ manual မှာ
  routing pipeline (legal lock + manual steps) လိုတယ်၊
  package routing မှာ အဲဒါ ပါတယ်၊ ကောင်းတယ်။
- နံပါတ် ပုံစံ: မြန်မာဂဏန်း ၁။ သုံးခိုင်းတယ် — STUM format က
  ဘာသုံးလဲ ဆိုတာ STUM source က ဆုံးဖြတ်ရမယ်။

**အကြံပြုချက်: သီးခြားထား။** OD manual package, hotline/case
system guide တွေအတွက် တိုက်ရိုက် အသုံးဝင်တယ်။ STUM format
rule ကို အပေါ်က တင်ပြီးသုံး။

## ၆။ burmese-donor-report-writer vs grant_project_design

**ထပ်နေတာ (နည်း):** နှစ်ခုလုံး grant/donor နယ်ပယ်၊ ဒါပေမယ့်
grant_project_design က proposal design + budget ဆောက်တာ၊
donor-report က ပြီးသွားတဲ့ အလုပ်ကို report ရေးတာ။ အလုပ်ချင်း
မတူဘူး၊ ဆက်စပ်ရုံပဲ။ ထပ်တာက "claim ကို အမှန်အတိုင်း ပြော,
မရှိတာ မကြွားရ" ဆိုတဲ့ စိတ်ဓာတ်ပဲ။

**Package မှာပဲ ရှိတာ (အသစ်):**
- Output vs outcome ခွဲတာ, attribution vs contribution
- Variance transparency: နောက်ကျရင် အကြောင်းရင်း + ပြင်ဆင်ချက်
  + ရက်အသစ် အတိအကျ ပြောတာ
- Safeguarding/dignity framing, beneficiary identity ကာကွယ်တာ
- grant-indicators.md + risk-register-notes.md asset ပုံစံ
  (IND/RSK table)
- Anti-pattern table (ပြဿနာအားလုံး ပြေလည်သွားပါသည် လို
  ကြွားတာကို ဖယ်တာ)

**Custom မှာပဲ ရှိတာ:**
- Project seal: concept/rate/assumption ကို project တစ်ခုကနေ
  နောက်တစ်ခု မသယ်ရ — package မှာ မပါဘူး၊ donor report မှာ
  အရေးကြီးတယ်
- Generative AI proposal မရေးရ ဆိုတဲ့ call rule စစ်တာ
  (SEA Junction လို) — report မှာလည်း အလားတူ rule ရှိနိုင်တယ်
- STUM ရဲ့ တကယ့် indicator, count, safeguarding gate
  (Form 2 consent, pseudonym, Do No Harm)

**ဆန့်ကျင်နေတာ:**
- ဥပမာ grant-indicators ထဲက ဂဏန်းတွေ (ILO-MM-LAB-2026-Q3,
  IND-01..04) က Gemini လုပ်ထားတဲ့ နမူနာ — တကယ့် STUM
  ဂဏန်းလို မှားသုံးမိနိုင်တယ်။ Template လို့ ရှင်းရှင်း
  မှတ်ထားဖို့ လိုတယ်။
- "အကျိုးခံစားရသူများ" ဆိုတဲ့ အသုံးက anti-pattern table ထဲမှာ
  ပါတယ် — STUM canonical က အကျိုးခံစားခွင့်ရှိသူ။ Termbase
  ပြဿနာနဲ့ အတူတူပဲ။

**အကြံပြုချက်: သီးခြားထား။** grant_project_design နဲ့ တွဲသုံးရင်
design → report တစ်ဆက်တည်း ဖြစ်တယ်။ Project seal rule နဲ့
STUM safeguarding gate ကို အပေါ်က တင်ရမယ်။

---

## အရေးကြီးဆုံး conflict ၃ ခု

1. **Termbase vs STUM canonical** — termbase 20 terms က Gemini
   proposal၊ lock_verbatim ပါတာတွေပါ ပါတယ်။ ဒီအတိုင်း သုံးရင်
   Labour Dispute Case / Union Leader (Paralegal) /
   အကျိုးခံစားခွင့်ရှိသူ / ဓမ္မတာခွင့် စတဲ့ Thihah အတည်ပြုပြီး
   အသုံးတွေနဲ့ တိုက်နိုင်တယ်။ ညှိပြီးမှ lock လုပ်ရမယ်။
2. **Literary explicit guardrail vs Thihah fiction rule** —
   "explicit content မထည့်ရ" က သူ့ raw/desire/micro-detail
   rule နဲ့ ဆန့်ကျင်တယ်။ Original fiction မှာ ဒီ skill ကို
   မသုံးရ၊ translation မှာပဲ သုံးပြီး guardrail ပြင်ရမယ်။
3. **Default register / generic rule vs Thihah priority** —
   Package က Clean Standard default, မြန်မာစာအဖွဲ့ စံ default
   စသဖြင့် generic default တွေ ထားတယ်။ Custom ရဲ့ priority
   (Thihah instruction > piece voice > skill) က package မှာ
   မပါဘူး။ ဘယ် skill သုံးသုံး ဒီ priority ကို အပေါ်က
   တင်ထားရမယ်။

## နောက်ဆုံး အကြံပြုချက် အချုပ်

- **အစားထိုးတာ တစ်ခုမှ မရှိ။** Custom က Thihah အတွက်
  ရေးထားတာ၊ package က generic။
- **သီးခြားထား (၄ ခု):** pali-orthography, legal-policy,
  technical-manual, donor-report — custom မှာ မရှိတဲ့ နေရာတွေ
  ဖြည့်တယ်။
- **ပေါင်းသုံး (၂ ခု):** rehumanizer နဲ့ literary-translator —
  checklist/table/few-shot/asset ပုံစံကိုပဲ custom ထဲ ဖြည့်။
- **System အပိုင်း ယူသုံး:** routing + negative triggers +
  eval fixtures + validator — custom skill တွေမှာပါ ဒီပုံစံ
  တပ်လို့ရတယ်။
- **မသုံးခင် ပြင်ရမှာ:** termbase ညှိတာ, literary guardrail,
  priority တစ်ကြောင်း skill တိုင်းမှာ ထည့်တာ, legal skill
  termbase path ပြင်တာ။

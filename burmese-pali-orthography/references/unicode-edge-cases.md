# Unicode Edge Cases

Template created 2026-12-26; the original Gemini conversation named this file
but never gave its contents. Record verified exceptions here before treating
them as errors.

## Kinzi (ကင်းစည်း)
- Canonical sequence: U+1004 + U+103A + U+1039, followed by the base consonant
  (e.g. အင်္ဂလိပ်). A bare U+1004 + U+103A without the virama, or the virama
  placed before the asat, is malformed.

## Medials (ယပင့် / ရရစ် / ဝဆွဲ / ဟထိုး)
- Logical order: medial ya (U+103B) and medial ra (U+103C) come before medial
  wa (U+103D) and medial ha (U+103E). U+103C before U+103B, or U+103E before
  U+103D, is an ordering anomaly to verify, not auto-rewrite.

## Virama stacking (ပါဌ်ဆင့်)
- U+1039 must be followed by a valid base consonant (U+1000–U+1021). A virama
  at end of word or before punctuation/space is dangling and is an error,
  unless it is part of a documented kinzi sequence.

## Visual-order vowel sign
- U+1031 (ေ) is stored after its consonant in logical order even though it
  renders before it. U+1031 appearing before a consonant in the byte stream is
  Zawgyi/visual order, except when the preceding character already closes the
  previous syllable (e.g. ကြိုးစား, where U+1031 follows a medial).

## Zero-width space
- U+200B is a warning, not an automatic error: it is sometimes inserted
  deliberately for line-breaking. Report it; remove only when asked.

## Zawgyi-like codepoints
- U+105A–U+109F can be legacy Zawgyi, but parts of that range are legitimate
  Shan, Mon, and Kayin script. Confirm the language of the passage before
  flagging; never convert ethnic-script text to Burmese.

## Digits vs. letters
- Letter ဝ (U+101D) used where digit ၀ (U+1040) belongs (e.g. ၂ဝ၂၆) is an
  error in dates and counts; in ordinary words ဝ is correct.

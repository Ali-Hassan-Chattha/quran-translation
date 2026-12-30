# Quality Control

Automatic checking supports human verification; it does not replace it.
**The human ear is the strongest protection so far** — errors found by
listening passed automatic checks (see below).

## Protections in place
1. **Pronunciation dictionary** — all 6,236 ayahs analyzed; 157 curated
   candidate words (names, religious terms, ambiguous vowels,
   muqatta'at) + 47 auto-discovered frequent diacritic/ligature words,
   each with occurrence counts and example ayahs. Candidates are not
   confirmed errors; only تعالیٰ → تعالا is confirmed and applied.
   A 24-item pronunciation test audio is prepared; rendering it needs a
   brief generation pause, deferred by Ali on 2026-12-29 ("test later").
2. **Automatic ASR error checker** — faster-whisper (MIT), CPU, Urdu.
   Transcribes generated ayahs, compares with original text, flags low
   matches for human listening first. Proof on 20 ayahs: mean match
   0.912, flagged 2:1 الم.
3. **Phonetic comparison + calibration** — MFCC/DTW comparison of actual
   sounds (speed-independent). It distinguished the incorrect "Ta'ali"
   from corrected "Ta'ala" in a small test. Calibrated on Mozilla
   Common Voice Urdu CC0 (150 validated human clips): human mean ASR
   match 0.805 vs AI 0.912 — clean TTS scores higher than real humans,
   so match mostly measures transcriber weakness, not correctness.
   26% of correct human clips scored below the old 0.75 threshold;
   flag threshold tightened to **<0.60** (6.7% of correct human clips),
   watch tier 0.60–0.75.

## Current flags (calibrated batch: Surah 1 + 2:1–50, mean match 0.895)
- Flagged: **2:1 الم** (0.571), **2:25** (0.571), **2:26** (0.553)
- Watch: 2:20 (0.717), 2:30 (0.663), 2:33 (0.682)
- Surah 1: no flags — yet Ali heard errors there (اللہ, تجھ ہی سے,
  وہ لوگ, عمل پیرا نہیں ہوئے). Recorded in `corrections.md`.
- Remaining 2:51–286 not yet checked at seeding.

## Honest limits
- ASR can output the correct written word even when pronunciation was
  wrong, hiding the error.
- The checker flagged the right Baqarah ayahs but could not pinpoint
  the wrong words, and missed Al-Fatiha's errors entirely.
- No ayah-by-ayah authorized human Junagarhi reference exists yet
  (see `licenses.md`), so phonetic comparison has no matched reference.
- Flags mean "listen here first," not proof of error; a high match is
  not proof of correctness.
- Native-speaker verification of every ayah is planned before any
  version is called verified.

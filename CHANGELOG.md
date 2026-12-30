# Changelog

## 2026-12-29
- Ali decided: **continue generating the other audios, verify with
  the verification method, review later.** No pause, no
  regenerate-from-start. Ear-found corrections (اللہ, تجھ ہی, وہ لوگ,
  عمل پیرا, نیچے, ہم, ستھری, جنتوں + tone switch, ایمان, کفار,
  الم → الف لام میم) remain pending test/fix.
- Verification sweep completed over all finished audio: Surah 1 +
  Al-Baqarah 2:1–286 (293 ayahs, mean match 0.920). Flagged: 2:1 الم
  only. Watch: 2:276. Phoneme/word assess run on both. Flags are
  listen-first priorities, not proof of error or correctness.
- Checker bug found and fixed: `difflib` autojunk deflated match
  ratios for long ayahs; earlier 2:25/2:26 flags were artifacts of
  the bug (now 0.909/0.914). See `qc.md`. Ali's ear-found errors in
  those ayahs remain recorded.
- Public tracking record created (this repository), seeded with real
  progress, corrections, QC, and licensing data. GitHub publication and
  a dashboard Space approved by Ali; repository published the same day.
- Surah 2 Al-Baqarah generation completed (286 ayahs, 95.0 min, draft);
  Surah 3 Aal-e-Imran generating (checkpoint 75/200 ayahs at seeding).
- Ali's ear-found pronunciation errors recorded in `corrections.md`
  (اللہ, تجھ ہی سے, وہ لوگ, عمل پیرا نہیں ہوئے, نیچے, ہم, صاف ستھری,
  جنتوں + tone switch at part boundary, ایمان والے, کفار read "kiffar"
  instead of kuffār). Status: pending test.
- الم confirmed by Ali to be read as three separate letter-name words:
  الف لام میم. Same for other muqatta'at. Status: confirmed, pending
  application.
- Reference-based pronunciation assessment investigated: no clearly
  authorized human Junagarhi recording exists for automated analysis;
  Darussalam audio was **not** downloaded; permission-request draft
  prepared, not sent. Mozilla Common Voice Urdu (CC0) adopted for
  calibration instead. No voice cloning.
- ASR checker calibrated on 150 Common Voice Urdu clips: human mean
  match 0.805 vs AI 0.912; flag threshold tightened to <0.60. Flagged
  ayahs 2:1, 2:25, 2:26; watch 2:20, 2:30, 2:33.
- Pronunciation dictionary built (157 curated candidates + 47
  auto-discovered) and automatic ASR error checker built; proof mean
  match 0.912 on 20 ayahs, flagged 2:1 الم.
- تعالیٰ → تعالا spelling fix approved by Ali (voice read "Ta'ali";
  approved spelling reads "Ta'ala") and applied to TTS-input copy;
  affected ayahs regenerated. ~1,156 occurrences.
- Open decision recorded: pause-fix-regenerate vs continue. Ali deciding.

## 2026-12-28
- Urdu AI-voice sample (Surah Al-Ikhlas, Libra TTS voice "omar",
  Junagarhi text) approved by Ali as "perfect".
- Quran daily YouTube uploads paused to devote resources to whole-Quran
  translation audio generation, Urdu first, one language at a time.
  Native-speaker verification planned per language.
- Whole-Quran Urdu generation started, surah by surah, ayah by ayah,
  resumable pipeline; all 114 surah texts cached (6,236 ayahs).
- Model check: Libra TTS was the only genuinely open-licensed
  Urdu-capable model runnable on the available computer among those
  checked (VoxCPM2/Chatterbox/Qwen3-TTS/Kokoro lack Urdu; Indic
  Parler-TTS gated/heavy; MMS-TTS Urdu non-commercial license).

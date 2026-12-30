# Quran Urdu Translation Audio — Public Tracking Record

This repository is the public record for a project to produce whole-Quran
Urdu translation audio, so that anyone can see what was made, what was
wrong, what changed, and which version they are listening to.

**Status (seeded 2026-12-29): draft and unverified.** Surah 1 Al-Fatiha
(50.7s) and Surah 2 Al-Baqarah (95.0 min, 286 ayahs) are generated;
Surah 3 Aal-e-Imran is generating. Nothing from this Urdu generation has
been uploaded to YouTube. Native-speaker verification is planned before
any version is called verified. Estimated full set: ~21.8 hours of
audio, ~63 hours of generation.

## What this is

- **Text:** Muhammad Junagarhi's Urdu translation via QuranEnc.com,
  version 1.1.3. Display text is unchanged; credit to the publisher and
  QuranEnc.com with version, per QuranEnc republishing terms. Only a
  separate text-to-speech (TTS) input copy is adjusted for pronunciation
  (see `corrections.md`); footnote markers are stripped for speech.
- **Voice:** AI voice — Libra TTS (Apache 2.0), voice "omar". This is a
  translation narration, not Quran recitation. Any published AI-voice
  video must carry YouTube AI disclosure marked **Yes**.
- **Arabic recitation** for channel videos is separate: real human
  recitation by Aaqib Azeez under CC0, credited. No AI voice is used for
  Arabic recitation.
- **No voice cloning.** No human narrator's voice is cloned, and no
  copyrighted narration is included in final audio. Human recordings are
  used, if at all, only as an authorized pronunciation reference, kept
  separate from final audio (see `licenses.md`).

## How to verify

1. `progress.md` / `progress.json` — per-surah status for all 114 surahs,
   ayah counts, durations, verification status.
2. `corrections.md` / `corrections.json` — every known pronunciation or
   text-processing issue: who found it, when, proposed fix, how many
   ayahs it affects, and its status (reported → tested → approved →
   applied → regenerated).
3. `qc.md` — quality-control methods, calibration numbers, flagged
   ayahs, and the honest limits of automatic checking.
4. `versions.md` — audio/text version scheme and what each version means.
5. `licenses.md` — text, model, and reference-source licensing.
6. `CHANGELOG.md` — dated record of changes to the project and process.

Audio files are not stored in this repository (size); this record tracks
their versions and status. When audio is published, links and checksums
will be added here.

## Decision (2026-12-29)

Pronunciation errors found by ear (see `corrections.md`) raised a
decision: pause generation, fix, and regenerate, or continue. Ali
decided on 2026-12-29 to **continue generating the other audios,
verify with the verification method, and review later** — no pause,
no regenerate-from-start. Ear-found corrections remain pending
test/fix, and generated audio remains draft and unverified until
native-speaker verification.

## Updating this record

`update_progress.py` refreshes `progress.json`/`progress.md` from the
generation state file. Corrections and changelog entries are added by
hand so a person is accountable for each entry.

# Versions

## Scheme
Audio is versioned as `urdu-junagarhi vMAJOR.MINOR[-draft]`:

- **v0.1-draft** (current): first generation pass. Draft and
  **unverified**. Known pronunciation corrections are pending (see
  `corrections.md`). Do not treat as verified.
- **v0.x-draft**: subsequent draft passes after approved corrections are
  applied and affected ayahs regenerated. Still unverified until
  native-speaker checking.
- **v1.0**: first version verified ayah-by-ayah by native speakers,
  with corrections log showing no open known errors. Only then may a
  version be described as verified.
- Later minor versions record correction batches; major versions record
  a change of text source, voice model, or full regeneration.

## Rules
- Every surah in `progress.json` carries the audio version it belongs to.
- A correction is not "in" a version until affected ayahs are
  regenerated and the version number is bumped in this record.
- Display text version is always QuranEnc Junagarhi v1.1.3 unless a
  changelog entry says otherwise; TTS-input spelling changes are tracked
  in `corrections.md`, not by changing the display text.
- Old versions are kept identifiable in this record even if audio files
  are replaced, so listeners can tell which version they heard.
- Unverified audio is always labeled draft, in this record and anywhere
  it is shared.

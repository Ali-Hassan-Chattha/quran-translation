# Corrections Log

Every known pronunciation/text issue, who found it, and its status.
Display text (QuranEnc Junagarhi v1.1.3) is never changed; fixes apply to the TTS-input copy only.
Status flow: reported → tested → approved → applied → regenerated → verified.

## C-001 — اللہ تعالیٰ (throughout, e.g. 1:1)

- Date: 2026-12-29 · Found by: Ali (by ear) · Status: **approved-applied**
- Issue: Voice read 'Allah Ta-ali' instead of 'Allah Ta'ala'.
- Proposed fix: TTS-input spelling تعالا (display text unchanged). Ali approved variant 3 of a 4-way test.
- Occurrences in full text: 1156

## C-002 — الم (2:1, 3:1 and other muqatta'at openings)

- Date: 2026-12-29 · Found by: Ali (by ear) + ASR checker flag · Status: **confirmed-pending-application**
- Issue: Voice read the letters as one word (ASR heard علمہ) instead of three separate letter-name words.
- Proposed fix: TTS-input: الف لام میم (three separate words). Same letter-name treatment for other muqatta'at (حم, الر, طسم, کہیعص, etc.). Display text stays الم.
- Occurrences in full text: not counted

## C-003 — اللہ (1:1, 1:2 and throughout)

- Date: 2026-12-29 · Found by: Ali (by ear) · Status: **reported-pending-test**
- Issue: Pronunciation of Allah should be read better (Ali).
- Proposed fix: Test diacritic/spelling variants in full sentences; Ali to approve by ear.
- Occurrences in full text: 3135

## C-004 — تجھ ہی سے (1:5)

- Date: 2026-12-29 · Found by: Ali (by ear) · Status: **reported-pending-test**
- Issue: Read unclearly ('tujhee se') in 'صرف تجھ ہی سے مدد چاہتے ہیں'.
- Proposed fix: Test spelling/diacritic variants in the full ayah sentence.
- Occurrences in full text: not counted

## C-005 — وه لوگ (1:7 and throughout)

- Date: 2026-12-29 · Found by: Ali (by ear) · Status: **proposed-pending-test**
- Issue: وہ written with Arabic ه (وه) instead of Urdu ہ in source text; likely causes misreading.
- Proposed fix: TTS-input normalization وه → وہ (context-aware, display text unchanged).
- Occurrences in full text: 2356

## C-006 — عمل پیرا نہیں ہوئے (1:7)

- Date: 2026-12-29 · Found by: Ali (by ear) · Status: **reported-pending-test**
- Issue: 'amal paira nahin hue' pronunciation unclear/wrong (Ali).
- Proposed fix: Test spelling/diacritic variants in full sentence.
- Occurrences in full text: 1

## C-007 — نیچے (2:25)

- Date: 2026-12-29 · Found by: Ali (by ear) + ASR checker flag · Status: **proposed-pending-test**
- Issue: 'jin ke neeche nehren' — source text has missing space: کےنیچے.
- Proposed fix: TTS-input: کےنیچے → کے نیچے.
- Occurrences in full text: not counted

## C-008 — ہم (2:25)

- Date: 2026-12-29 · Found by: Ali (by ear) · Status: **reported-pending-test**
- Issue: Pronunciation of ہم flagged by Ali.
- Proposed fix: Test variants in full sentence.
- Occurrences in full text: not counted

## C-009 — صاف ستھری (2:25)

- Date: 2026-12-29 · Found by: Ali (by ear) · Status: **reported-pending-test**
- Issue: 'saaf suthri' — ستھری pronunciation flagged by Ali.
- Proposed fix: Test diacritic variants (e.g. سُتھری) in full sentence.
- Occurrences in full text: 3

## C-010 — جنتوں (2:25)

- Date: 2026-12-29 · Found by: Ali (by ear) · Status: **reported-pending-test**
- Issue: 'jannaton' pronunciation flagged; also sudden tone switch immediately after جنتوں at the part boundary (long ayahs generated in parts, voice resets tone).
- Proposed fix: Test diacritic variants (e.g. جنّتوں); generate complete ayahs in one pass where possible, split only at natural sentence boundaries, measure pitch/volume jumps, regenerate unnatural transitions.
- Occurrences in full text: 35

## C-011 — ایمان والے / ایمان والوں (2:25, 2:26)

- Date: 2026-12-29 · Found by: Ali (by ear) · Status: **reported-pending-test**
- Issue: ایمان pronunciation flagged by Ali.
- Proposed fix: Test diacritic variants in full sentences.
- Occurrences in full text: 625

## C-012 — کفار (2:26)

- Date: 2026-12-29 · Found by: Ali (by ear) + ASR checker flag · Status: **confirmed-error-pending-test**
- Issue: Read 'kiffar'; correct reading is kuffār (کُفّار). Confirmed against text کفار.
- Proposed fix: TTS-input diacritics کُفّار, tested in full sentence.
- Occurrences in full text: 38

## C-013 — ﻻ (ligature forms, e.g. واﻻ, ﻻئے) (throughout)

- Date: 2026-12-29 · Found by: Text audit · Status: **proposed-pending-test**
- Issue: Presentation-form ligature ﻻ in source text may affect pronunciation.
- Proposed fix: TTS-input normalization ﻻ → لا (display text unchanged).
- Occurrences in full text: 1627

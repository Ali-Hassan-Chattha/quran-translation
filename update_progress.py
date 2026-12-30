#!/usr/bin/env python3
"""Refresh progress.json/progress.md from the generation state file.

Usage: python3 update_progress.py [path-to-state.json]
Default state path is the local pipeline location; pass a path when the
pipeline lives elsewhere. Corrections and changelog are edited by hand.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser(
    "~/workspace/quran_channel/ai_tts_urdu/state.json")

def main():
    state = json.load(open(STATE))
    progress = json.load(open(os.path.join(HERE, "progress.json")))
    done = 0
    for s in progress["surahs"]:
        st = state["surahs"].get(str(s["surah"]), {})
        status = st.get("status")
        if status == "done":
            s["status"] = "complete-draft"
            s["ayahs_done"] = s["ayahs_total"]
            s["duration_s"] = st.get("duration_s")
            s["audio_version"] = s["audio_version"] or "urdu-junagarhi v0.1-draft"
            done += 1
        elif status == "in_progress":
            s["status"] = "generating"
            s["ayahs_done"] = st.get("ayahs_done", s["ayahs_done"])
            s["audio_version"] = s["audio_version"] or "urdu-junagarhi v0.1-draft"
    progress["surahs_complete_draft"] = done
    progress["state_updated_utc"] = state.get("updated")
    json.dump(progress, open(os.path.join(HERE, "progress.json"), "w"),
              ensure_ascii=False, indent=2)
    rows = "\n".join(
        f"| {s['surah']} | {s['name']} | {s['ayahs_done']}/{s['ayahs_total']} | "
        f"{s['status']} | {s['duration_s'] if s['duration_s'] else '—'} | "
        f"{'yes' if s['verified_by_native_speaker'] else 'no'} |"
        for s in progress["surahs"])
    gen = [s for s in progress["surahs"] if s["status"] == "generating"]
    gen_line = (f"Generating: Surah {gen[0]['surah']} {gen[0]['name']} "
                f"(checkpoint {gen[0]['ayahs_done']}/{gen[0]['ayahs_total']} ayahs)"
                if gen else "Generating: none at last update")
    open(os.path.join(HERE, "progress.md"), "w").write(f"""# Progress

Updated from generation state file (state updated {state.get('updated')} UTC).
All generated audio is **draft and unverified** until native-speaker verification.

- Surahs complete (draft): **{done} of 114**
- {gen_line}
- Estimate for full set: ~21.8 hours of audio, ~63 hours of generation
- Nothing from this Urdu generation has been uploaded to YouTube.
- **Open decision:** {progress['open_decision']}

| # | Surah | Ayahs done | Status | Duration (s) | Native-speaker verified |
|---|---|---|---|---|---|
{rows}
""")
    print(f"progress refreshed: {done}/114 complete-draft")

if __name__ == "__main__":
    main()

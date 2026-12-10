# NEET-MBBS: @hey.rishish Shorts editing system

Everything needed to keep making **no-narration NEET / MBBS shorts** in the style built for @hey.rishish,
in any new Claude session. **Start here.**

The engine and edit files live in `videos/med-expenses/` (see "Where things are" below). This folder holds
the style rules, the lessons learned and the setup steps.

---

## 1. How to continue in a new Claude session (copy-paste this to Claude)

> Open my repo `claude-code-git-hub`, branch `claude/confident-thompson-vius0w`. Read `NEET-MBBS/README.md` and
> `NEET-MBBS/STYLE_GUIDE.md` first, then run `bash NEET-MBBS/setup.sh`. My footage is in this Google Drive folder:
> https://drive.google.com/drive/folders/1evPdvN3AHBinl2gRElAAk-G63sEwpc_7 and new B-rolls in
> https://drive.google.com/drive/folders/1fqdEIq-4qI-3cpnVY7e2RuhUmEDxFiBQ . Use `videos/med-expenses/CLIP_LIBRARY.md`
> to pick fresh clips (rating A, used 0–2 times). Make new videos in the same style.

**Important about footage:** clips you upload directly in chat are NOT saved after the session ends.
Put every new clip in the Google Drive folder above (the December hospital and study clips too), so any
future session can download them.

## 2. Want a separate "NeetMBBS" GitHub repo?
Claude can't create GitHub repositories. Do this yourself:
1. github.com → **New repository** → name `NeetMBBS` (private is fine) → Create.
2. In a new Claude session say: *"Add my repo NeetMBBS and copy the NEET-MBBS system from claude-code-git-hub into it."*

## 3. Where things are
| What | Path |
|---|---|
| Style rules + what worked (data) | `NEET-MBBS/STYLE_GUIDE.md` |
| One-time setup (Python env, fonts, footage) | `NEET-MBBS/setup.sh` |
| **Edit engine** (clips + text + transitions + SFX → video) | `videos/med-expenses/textedit.py` |
| Example edit files (one per video) | `videos/med-expenses/edits/` (latest: `edits/batch_dec/`) |
| Posting guides (titles, descriptions, tags) | `videos/med-expenses/batch_dec/POSTING_GUIDE.md`, `batch10/POSTING_GUIDE.md` |
| Clip library (every clip watched, named, rated A/B/C, times used) | `videos/med-expenses/CLIP_LIBRARY.md` |
| Clip name map (descriptive name ↔ original file) | `videos/med-expenses/clip_names.csv` |
| Rename the clips inside Google Drive (run once) | `NEET-MBBS/rename_drive_clips.gs` |
| Patient face blur tool | `videos/med-expenses/tools/blur_heads.py` |
| End-card tool (not used right now) | `videos/med-expenses/tools/add_endcard.py` |
| Sound effects + catalog | `audio-lab/sfx/` |

## 4. Making a video (what Claude does)
1. Write an edit file like `videos/med-expenses/edits/batch_dec/01_become_a_doctor.py`
   (list of shots: clip name, start time, caption, options).
2. Render:
   ```bash
   S=<scratch dir>   # holds assets/ and edit/fonts/
   /opt/alab/bin/python -I videos/med-expenses/textedit.py <edit.py> "$S/assets/money spent" "$S/edit" out.mp4
   ```
3. Always verify smoothness (0 frozen / 0 jerky frames) and look at frames before sending.

# User Guide (English)

**中文：** [USAGE.zh-CN.md](USAGE.zh-CN.md) · [Home](../README.en.md)

## 1. Choose your workflow

### A. Use in an Agent Skills-compatible assistant

Have the assistant load `skills/lyric-composer-strict/SKILL.md` and the referenced material in `references/`. Example instructions:

- “Design the large-scale lyric and melody structure for a Mandarin youth-love song, including section-level rhyme plans and distinctive motifs; do not write full lyrics yet.”
- “Start from the first phrase and audit every character's pinyin, lexical tone, simplified ping/ze, rhyme final, pitch, and duration against the G0–G5 workflow.”
- “Write the complete original song, but only after every line has passed an auditable check; export the line-level JSON separately.”
- “Review these lines for forced rhyme, natural word grouping, singing difficulty, and concrete revision actions.”

A Skill is a **behavioral workflow**, not a system-level enforcement sandbox. Use actual annotations and validation results to determine whether the assistant followed it.

### B. Use as a private ChatGPT plugin

The repository includes an Agent Plugins 1.0 manifest at `plugin.json` and a skill at `skills/lyric-composer-strict/SKILL.md`. Package the repository and use the supported plugin-creation or update workflow to install it privately. Account and client support can vary. **A GitHub push does not itself install anything into ChatGPT.**

If the private plugin is already available on the account, invoke that plugin when writing or reviewing songs so the assistant receives the actual complete instructions, not just a summary from this README.

### C. Run local checks without an agent

Python 3.10 or newer, standard library only; no additional package installation.

## 2. Commands

Run from repository root:

```bash
python3 -m unittest discover -s skills/lyric-composer-strict/tests -v

python3 skills/lyric-composer-strict/scripts/validate.py \
  skills/lyric-composer-strict/examples/逐行质检卡样例.json

python3 skills/lyric-composer-strict/scripts/check_prompt.py prompt.txt 1000
```

Create `prompt.txt` as your own UTF-8 text. The counter uses Python's Unicode code-point length, including spaces, punctuation, and newline characters. If a music service applies different counting rules, its requirements take precedence.

## 3. From a brief to a finished song

1. **G0 — Request brief:** Identify the specific song genre, theme, desired vocal delivery, restrictions, and deliverable. Do not inherit a past experimental BPM or form blindly.
2. **G1 — Emotional concept:** Define what feeling changes across the song; establish related imagery rather than a list of generic “youth” objects.
3. **G2 — Melody and rhyme blueprint:** Design different rhythmic identities for verses, transitions, and memorable phrases; declare each section's rhyme finals and positions.
4. **G3 — Note-level phrase design:** Record absolute pitch, durations in eighth-note units, rests, pickups, stresses, and breaths. A vague rising/falling arrow without timing is not complete notation.
5. **G4 — Syllable fitting:** Choose meaningful Mandarin lexical units and record tone, sandhi, ping/ze, word stress, and a syllable-to-note mapping.
6. **G5 — Audit every line:** Fill a record based on `examples/逐行质检卡模板.json`; stop and revise on failure.
7. **G6/G7 — Section and song audit:** Evaluate rhyme continuity, motif development, imagery, emotion, and useful repetition.
8. **G8 — Delivery:** Supply only the requested artifact, and make the evidence level explicit. Written notation does not imply a verified performance.

## 4. Example JSON record

This abbreviated sample illustrates **the schema only**, not a finished song. Each lyric character maps to a `slots` entry; a slot may have multiple notes. See [Audit Schema](AUDIT-SCHEMA.en.md) for details and the repository example for a complete case.

```json
{
  "title": "Schema demonstration",
  "tonic": "1=G4",
  "meter": "4/4",
  "sections": [
    {
      "name": "A1",
      "allowed_finals": ["ian"],
      "rhyme_lines": [1],
      "lines": [
        {
          "id": "A1.01",
          "text": "春天",
          "segments": ["春", "天"],
          "semantic_role": "Demonstration, requires genuine human review",
          "melody_relation": "opening",
          "entry": "first beat",
          "breath": "after the line",
          "revision_note": "schema demonstration only",
          "slots": [
            {"char":"春","pinyin":"chun1","surface_tone":1,"pingze":"平","notes":[{"pitch":"G4","eighths":1}],"stress":"weak"},
            {"char":"天","pinyin":"tian1","surface_tone":1,"pingze":"平","notes":[{"pitch":"D5","eighths":3}],"stress":"strong"}
          ],
          "checks": {
            "meaning":"pass", "word_choice":"pass", "syntax":"pass", "lexical_units":"pass",
            "tone_fit":"pass", "stress":"pass", "rhyme":"pass", "singability":"pass",
            "musical_relation":"pass", "originality":"pass"
          }
        }
      ]
    }
  ]
}
```

The `pass` values above are **editor-supplied assertions**. The software does not prove that “春天” is a remarkable lyric or that the notes create a beautiful phrase. A real reviewer must assess and record outcomes truthfully.

## 5. Understand the results

- `PAPER_RECORD_PASS`: Required fields, character-to-slot counts, note formats, declared rhyme finals, and manually marked review states satisfy the implemented checks. **This is a record-level success only.**
- `AUDIO_UNTESTED`: No vocal or audio verification has occurred.
- `FAIL`: An error prevents declaring the lyric final. Common codes include `RHYME`, `SAME_SOUND`, `SYLLABLE_MAP`, `PINGZE`, `PITCH`, `DURATION`, `MANUAL_CHECK`.

```bash
python3 skills/lyric-composer-strict/scripts/validate.py my-song.json
# exit 0 = valid audit record
# exit 1 = audit errors
# exit 2 = unreadable input or invalid JSON
```

## 6. How to revise a failing lyric

- **Rhyme failure:** Recheck actual pronunciation and the planned rhyme family; choose an honest alternative instead of forcing syntax.
- **Awkward sound or lexical grouping:** Check sandhi, semantic stress, beat placement, and duration; rewrite either the words or the phrase's musical timing.
- **Diary-like narration:** Change the emotional perspective and image system; merely deleting grammatical subjects is not enough.
- **Overly uniform forms:** Preserve recognizable motifs but vary phrase endings, rests, and transitions instead of changing line lengths at random.
- **Weak chorus hook:** Redesign motif, rhythmic identity, and musical development; additional adjectives are not a musical solution.
- **Music generator diverges from the design:** A text prompt cannot guarantee exact pitches. Evaluate the generated audio before revising lyric, score, or production prompt.

## 7. Privacy and publication

The source references contain a creator's specific feedback and limited original lyric excerpts. Review the files before publishing a repository publicly. The project has no bundled open-source license; the owner should decide terms before authorizing outside reuse.

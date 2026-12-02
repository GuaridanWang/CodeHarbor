# Audit Data Schema & Validation Boundaries (English)

**中文：** [AUDIT-SCHEMA.zh-CN.md](AUDIT-SCHEMA.zh-CN.md) · [Home](../README.en.md)

> This document describes the **actual behavior in v1.0.0** of `skills/lyric-composer-strict/scripts/validate.py`. It deliberately avoids describing prospective features as implemented ones.

## 1. Project root

| Field | Type | Implemented behavior |
|---|---|---|
| `title` | String | Must be truthy/nonempty |
| `tonic` | String | Must be truthy, e.g. `1=G4`; **syntax is not parsed** |
| `meter` | String | Must be truthy, e.g. `4/4`; **no bar duration verification** |
| `tempo_bpm` | Number (recommended) | Used in the sample but **not validated** |
| `emotional_core` | String (recommended) | Used in the sample but **not validated** |
| `sections` | Nonempty array | Required, with at least one section |

## 2. Section `sections[]`

| Field | Type | Meaning |
|---|---|---|
| `name` | String | Section identifier; missing values receive a placeholder |
| `allowed_finals` | Nonempty array | Allowed syllable finals such as `['ian']` or `['an','ian']` |
| `rhyme_lines` | Nonempty array of integers | 1-indexed positions required to rhyme; all must be within `lines` bounds |
| `lines` | Nonempty array | Line records |

A line not listed in `rhyme_lines` need not end with one of `allowed_finals`. Putting both `an` and `ian` on the allowed list means the **editor chose to permit that near/cross rhyme**; the program does not decide whether the combination sounds good.

## 3. Line `lines[]`

| Field | Type | What the validator does |
|---|---|---|
| `id` | String | Must be unique if supplied; missing IDs receive a generated fallback |
| `text` | String | Must contain at least one CJK Han character |
| `segments` | Array of strings | Concatenated Han characters must reconstruct exactly the Han characters in `text`; empty groups are rejected |
| `semantic_role` | Nonempty string | Required annotation; actual meaning is not judged |
| `melody_relation` | Nonempty string | Required annotation of related motifs |
| `entry` | Nonempty string | Required pickup/entry-beat annotation |
| `breath` | Nonempty string | Required breath/rest annotation |
| `revision_note` | Nonempty string | Required revision annotation |
| `slots` | Array | Must have one entry per Han character in `text` |
| `checks` | Object | Ten editor-supplied check keys must equal literal string `pass` |

## 4. Character-to-note slot `slots[]`

| Field | Example | Implemented rule |
|---|---|---|
| `char` | `春` | Must match the corresponding Chinese character in `text` |
| `pinyin` | `chun1` | Numeric tone suffix 0–4, no spacing; **not dictionary verified** |
| `surface_tone` | `1` | Number in {0,1,2,3,4}; editor supplies contextual tone sandhi |
| `pingze` | `平` | Calculated from the **entered** dictionary tone: 1/2→平, 3/4→仄, 0→轻 |
| `notes` | `[{"pitch":"G4","eighths":1}]` | Nonempty; each pitch matches A–G, optional sharp/flat, octave 0–8; `eighths` must be positive |
| `stress` | `weak` | One of `weak`, `normal`, `strong` |

A character may contain multiple `notes` to represent melisma or pitch changes. The checker does not validate per-bar sums, actual playable tessitura, or suitability of instrumentation. It parses common `y`, `w`, and `j/q/x` spellings but is **not a complete Mandarin pronunciation dictionary**.

## 5. Manual review states `checks`

Every key must equal the literal string `pass` for the line to pass:

```text
meaning          semantic content
word_choice      appropriate diction
syntax           idiomatic word order and syntax
lexical_units    intact, meaningful word groups
tone_fit        intelligible syllable-to-melody relationship
stress           appropriate semantic and musical stress
rhyme            musically and linguistically convincing rhyme
singability      real singing and breathing suitability
musical_relation development or reply to adjacent phrases
originality      independent expressive choice
```

**These are human conclusions, not automated measurements.** A user who enters `pass` without review may still get a passing exit code. The return value must never be presented as proof of lyrical quality or musical beauty.

## 6. Validation error codes

| Code | Meaning |
|---|---|
| `META` | Missing title, tonic, meter, or section |
| `SECTION` | Missing or empty lines array |
| `RHYME_PLAN` | Missing finals/positions or invalid rhyme indices |
| `EMPTY` | Line contains no Han characters |
| `WORD_GROUPS` | Segments do not reconstruct text or contain an empty Han segment |
| `ANNOTATION` | A required line-level annotation is missing |
| `SYLLABLE_MAP` | Syllable-slot count differs from Han character count |
| `CHAR` | A slot character differs from source text |
| `PINYIN` | Invalid numeric pinyin format |
| `SURFACE_TONE` | Missing or invalid surface tone |
| `PINGZE` | Inconsistent simplified ping/ze for entered tone |
| `PITCH` | Empty note array or malformed pitch |
| `DURATION` | Nonpositive or invalid note duration |
| `STRESS` | Invalid or missing stress |
| `MANUAL_CHECK` | A required manual check is missing or not `pass` |
| `RHYME` | End syllable final does not match the declared allowed finals |
| `SAME_SOUND` | Neighboring participating rhyme positions have identical pinyin base (ignoring tone) |
| `DUPLICATE` | Repeated line ID |

## 7. CLI, exit codes, and tests

```bash
python3 skills/lyric-composer-strict/scripts/validate.py path/to/song.json
```

- `0`: Emits `PAPER_RECORD_PASS`, then explicitly prints `AUDIO_UNTESTED` and a notice about human-entered pinyin/check flags.
- `1`: Prints audit errors; the project cannot be marked final.
- `2`: Invalid command use, unreadable file, or invalid JSON.

The included unit tests cover a valid record, a missing syllable slot, a wrong rhyme, a failed manual review, neighboring duplicate pronunciation bases, and invalid ping/ze, pitch and duration. The CI workflow uses the same checks.

## 8. Not implemented

The program does not independently confirm a Han character's dictionary pinyin, its tone sandhi, semantic quality, original metaphors, melodic beauty, timing against meter, physical breath capacity, or audio pronunciation. These tasks require **human evaluation or future engineering**, and should not be advertised as existing automatic validation.

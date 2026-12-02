# Architecture & Composition Principles (English)

**中文：** [ARCHITECTURE.zh-CN.md](ARCHITECTURE.zh-CN.md) · [Home](../README.en.md)

## 1. Problem statement

A common lyric-generation flow is to select a theme, write several verse and chorus blocks, patch the rhymes, and add an arrangement prompt. In Mandarin songs that ordering often misses essential constraints:

- **Words appear before musical timing.** Lines may look balanced on the page without having defined pitch, duration, stresses, breaths, or space for ornaments.
- **Rhyme is evaluated in isolation.** A final may belong to an approved rhyme set yet repeat the same audible syllable, force unnatural word order, or place a meaningless filler word on the longest note.
- **Lexical tones are confused with musical notes.** Mandarin's four tone categories are not the seven scale degrees of a score. Mapping one mechanically to the other does not solve sung intelligibility.
- **The writer alternates between formula and chaos.** Repeated 3+3 patterns and eight-line choruses are replaced by arbitrary prose-like lengths as soon as the user asks for less symmetry.

The response is a workflow combining **creative constraints, traceable per-line annotation, automated consistency checks, and human vetoes**. It is not an algorithm that can objectively prove a song is beautiful.

## 2. Components and responsibilities

| Layer | File | Responsibility |
|---|---|---|
| Portable plugin | `plugin.json` | Agent Plugins 1.0 metadata and skill discovery |
| Agent instruction | `skills/lyric-composer-strict/SKILL.md` | Mandatory process for writing, revising, evaluating, delivering |
| Requirements ledger | `references/01-用户要求总账.md` | Global rules vs. conditional genre-specific constraints; precedence |
| State machine | `references/02-逐步执行流水线.md` | G0–G8 gates and revision paths |
| Prosody/music criteria | `references/03-字音与旋律核对准则.md` | Tone, sandhi, finals, ping/ze, pitch, note duration, breaths |
| Quality criteria | `references/04-作品质量与返工.md` | Reject empty imagery, forced rhyme, narrative filler, unsupported claims |
| Genre/listening context | `references/05–07-*.md` | Conditional music preferences, Suno constraints, approved/rejected examples |
| Audit data | `examples/*.json` | Inspectable line-by-line syllable and note mappings |
| Validator | `scripts/validate.py` | Structural, formatting, rhyme, note, check-state verification |
| Prompt counter | `scripts/check_prompt.py` | Unicode character count for prompts |
| Tests | `tests/test_validator.py` | Positive and negative behavior tests |

There are **three levels of evidence**, not one:

- **FAIL**: Required information is missing, an internal error is found, or a human check has not passed.
- **PAPER_RECORD_PASS**: The submitted annotation passes consistency checks and the author has self-reported all human checks as `pass`. This is **not independent artistic verification**.
- **AUDIO_PASS**: A human has actually auditioned or sung the material and reviewed diction, timing, note placement, and breaths. The current Python validator **never issues** this status.

## 3. The nine-stage, fail-and-revise process

```text
G0 → G1 → G2 → G3 → G4 → G5 (line) → G6 (section) → G7 (song) → G8 (deliver)
                ↑      ↑              |               |
                └──────┴──────────────┴── revise at the failed stage
```

### G0 — Resolve the actual request

Identify the current theme, genre, desired deliverable, vocal characteristics, forbidden choices, whether the user asked for a structure, a single line, a full song, or a production prompt. **Specific current instructions outrank older experiments**. An earlier song's BPM or verse length must not become a permanent template.

### G1 — Establish an emotional concept

Define a distinct feeling with room for change rather than merely listing “youth,” “first love,” “rain,” or “school.” Choose a coherent set of connected images. A good concept gives words and melody an emotional direction; it is not a prewritten diary plot.

### G2 — Choose mode, rhyme scheme, and motifs

For each section, decide key/mode, meter, tempo, vocal range, allowed rhyme finals and rhyme positions. Design several melodic motifs with identifiable rhythms, intervals, registers, and development paths. Rhyme groups may change across sections but should not drift accidentally. **This gate does not claim to have written finished lyrics.**

### G3 — Specify the actual melodic skeleton

For each phrase record pitch (e.g., `G4`), note durations in eighth-note units, beat of entry, accents, rests, breaths, melodic leaps, and sustained syllables. A syllable may cover several notes. A text string such as `3→5→6` without rhythm is insufficient to claim a composed or singable phrase.

### G4 — Select meaningful word groups and fit syllables

Use intact, naturally intelligible Mandarin lexical units; do not carve phrases into 2+2+3 just to match a visual pattern. Record underlying pinyin tone, context-dependent surface tone, simplified ping/ze, finals, stress, assigned pitches, and durations. If the words cannot fit the melody naturally, **both words and melody may be revised**.

### G5 — Mandatory line-level review

Every line must pass checks for meaning, word choice, syntax, lexical integrity, tone fit, stress, rhyme, singability, relationship to adjacent motifs, and originality. The script verifies whether those fields are marked `pass`; it cannot make those judgments independently. Failure returns the author to G3 or G4. A user asking for a full song does not justify skipping these gates.

### G6 — Section-level review

Check that actual rhyme endings match the precommitted plan, no adjacent rhyming lines have an accidental identical syllable base, line-length variation has a musical reason, and melodic repetition develops rather than repeating an identical generic rise-and-fall shape.

### G7 — Whole-song review

Assess contrast and connection between sections, multiple memorable melodic moments, emotional progression, and meaningful repeated lyrics. If audio exists, review the performance. Otherwise retain the explicit `AUDIO_UNTESTED` qualification.

### G8 — Deliver the requested artifact

Provide a structure when asked for a structure; a line audit when asked for an audit; lyrics when asked for lyrics; and a prompt when asked for a prompt. For Suno text prompts, measure **characters**, including spaces and punctuation (the common requested maximum is 1,000). Do not attach an unsolicited essay to a lyrics-only deliverable.

## 4. Two distinct coordinate systems: speech and music

A Mandarin lyric requires two independently recorded layers:

- **Linguistic layer:** Character, pinyin with dictionary tone (1/2/3/4/0), tone after sandhi, simplified ping/ze, lexical word grouping, semantic stress.
- **Musical layer:** Absolute pitch (`G4`, `A4`), relative scale degree, note duration, accent location, leaps, repeated pitches, rests, ornaments, breaths.

Identical melodic contours can support sentences with different Mandarin tone sequences. The target is **intelligible word groups with convincing musical stress and phrasing**, not an identity such as “third lexical tone = scale degree 3.” Ping/ze here is a rough modern-Mandarin aid, not full historical Chinese prosody.

## 5. Rhyme checking model

Each section declares `allowed_finals` and `rhyme_lines`. Example: `allowed_finals: ["ian"]` with `rhyme_lines: [1,2,4]` requires only lines 1, 2, and 4 to end with an `ian` final.

The validator **parses user-entered numeric pinyin strings** to derive finals. Neighboring participating rhyme lines with the same pinyin base, for example `xi1` and `xi4`, trigger `SAME_SOUND` even though the tones differ.

Important limitations:

- Near/cross-rhymes such as `an` and `ian` must be explicitly selected in the allowed list; the software cannot determine whether they are artistically convincing.
- The parser does not consult an independent Mandarin dictionary to verify that an entered pinyin string actually belongs to the written character.
- `SAME_SOUND` compares the pinyin base; it is **not an acoustic similarity model** and may not catch every kind of repetitive rhyme.

## 6. Durations, stress, and breath

One **eighth note equals one unit**. A quarter note is `eighths: 2`; a dotted quarter is `eighths: 3`. A single syllable with a two-note ornament may have two `notes` objects with different pitches. The validator checks positive note durations but **does not sum all durations within each bar or enforce 4/4 or 6/8 completeness**. A human musical review is required.

Semantic stress and metrical accents need not always coincide, but disagreements need intent. Meaningful content words are preferable for emotional high notes and extended vowels. Real breaths cannot be validated merely by counting characters.

## 7. Failure-to-revision loop

1. **Wrong rhyme or pinyin ending** → Revisit pronunciation and the rhyme plan; replace a word or redesign the section rhyme rather than twisting syntax.
2. **Too many syllables for the musical duration** → Return to G3 and adjust rhythm, rests, or phrase length, then refit the text at G4.
3. **Diary-like, shallow narration** → Return to the emotional perspective at G1; deleting the subject of a sentence is not a solution in itself.
4. **Only one memorable hook** → Return to G2/G3 to develop identifiable rhythmic and melodic motifs, rather than arbitrarily changing the number of chorus lines.
5. **Unnatural vocal articulation** → Examine actual audio where available; revise both syllable selection and musical placement.

## 8. Trust and automation boundaries

**Automated checks establish that annotations exist and meet a limited set of consistency constraints.** They cannot establish artistic excellence. This version does not analyze audio, independently assess pinyin dictionary correctness, enforce bar-level duration budgets, or detect plagiarism. The editor supplies every `checks` value, so even all-green audit data remains a self-report. A passing CI run proves that unit tests and the provided example succeeded—not that a song is beautiful.

These are the **implemented behaviors of version 1.0.0**, not a roadmap disguised as current capabilities.

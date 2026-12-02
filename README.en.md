# Chinese Lyric & Melody Craft — Strict, Auditable Workflow

**简体中文:** [README.md](README.md) · **Deep dive:** [Architecture in English](docs/ARCHITECTURE.en.md) / [中文原理](docs/ARCHITECTURE.zh-CN.md)

> **Not a one-click song generator or a generic prompt template.** This project is an Agent Skill for original Mandarin lyric-and-melody development. It uses mandatory stage gates so that rhyme, meaning, lexical tones, melodic pitch, note duration, stress, word order, and breath placement are examined together. A failing line must be revised rather than justified after an entire song has already been written.

## What is this project?

Writing poetic Chinese lyrics is not the same thing as writing lyrics that can be sung naturally. A syllable simultaneously carries a dictionary tone, a context-dependent spoken tone (tone sandhi), lexical stress, and a musical pitch and duration. Those properties must coexist with phrase boundaries, rhyme, rests, melodic motifs, and emotional development.

**Chinese Lyric & Melody Craft** organizes the writing process into **nine quality gates, G0–G8**, with one lyric line as the smallest accepted unit. It does not impose a universal verse/chorus shape: varied line lengths, section-level rhyme changes, motif repetition, and variation are all allowed when musically motivated. It rejects both robotic symmetry and arbitrary, prose-like free-form lines.

**Use cases:** Original Mandarin songs; lyric revision; written melody sketches; line-by-line character-tone and rhyme analysis; preparation of text prompts for Suno; auditable lyric revisions.  
**Not its purpose:** Audio synthesis, automatic assessment of melodic beauty, replacing actual vocal testing, or reproducing the complete sheet music of existing works without verification.

## Foundational principles

1. **Music first, words fitted to music:** Establish expressive intent, key/mode, meter, vocal range, rhyme scheme, melodic motifs, pitch, durations, accents, rests, and breaths before choosing final words.
2. **Rhyme is a prerequisite:** Design rhyme positions and permissible finals for each section. Distinguish exact rhymes from near/cross rhymes; avoid neighboring rhyme words with identical pronunciation and never deform meaning to obtain a rhyme.
3. **Mandarin tones are not scale degrees:** Lexical tones 1–4 plus neutral tone are linguistic categories; scale degrees 1–7 are musical positions. Fit syllables through phrase-level intelligibility, tone sandhi, musical contour, word stress, and note durations—not a rule that rising tones must always get ascending notes.
4. **Account for every character:** Record source pinyin, spoken surface tone, simplified ping/ze, one or more pitches with durations, stress, and word-group membership.
5. **Structured freedom:** Avoid defaulting to 3+3 phrases, seven-character lines, or eight-line choruses. Also avoid randomly long diary sentences. Musical recurrence should create recognition; variation should produce development.
6. **Do not claim to have listened when no audio was heard:** The validator verifies the structure and some internal consistency of annotations. Meaning, originality, expressive quality, natural singing, and actual performance require independent human review and listening.

## Workflow

```text
G0  Parse the current request and its precedence
 ↓
G1  Define the emotional core and connected imagery
 ↓
G2  Choose key / meter / rhyme schemes / melodic motifs
 ↓
G3  Map pitches / durations / accents / rests / breaths
 ↓
G4  Select meaningful lexical units; fit tones and syllables
 ↓
G5  Audit each line (failure -> revise G3/G4)
 ↓
G6  Audit each section's rhyme, form, and musical development
 ↓
G7  Audit the whole song; record unresolved listening tests
 ↓
G8  Deliver only the requested artifact and its honest status
```

See [Architecture & Principles](docs/ARCHITECTURE.en.md) for gate contracts, tradeoffs, and the fail-and-revise loop.

## Repository layout

```text
zh-songcraft-strict/
├── plugin.json                         # Agent Plugins 1.0 manifest
├── README.md / README.en.md            # Chinese and English overview
├── docs/                               # Bilingual architecture, usage, audit schema, development
├── .github/workflows/ci.yml            # Tests and example audit
└── skills/lyric-composer-strict/
    ├── SKILL.md                         # Mandatory G0–G8 instructions
    ├── references/                      # Author requirements and prosody/music rules
    ├── examples/                        # JSON audit template and demonstration
    ├── scripts/validate.py              # Machine-readable audit validator
    ├── scripts/check_prompt.py          # Prompt character counter
    └── tests/test_validator.py          # Unit tests
```

The full original requirements are stored in `references/01-用户要求总账.md` (Chinese). Style-specific settings from past experiments, such as a particular BPM, meter, instrumentation, or section length, must **not** be treated as universal defaults.

## Quick start

**Runtime:** Python 3.10+; Python standard library only. Run these commands at repository root.

```bash
# Run the unit tests
python3 -m unittest discover -s skills/lyric-composer-strict/tests -v

# Validate the sample line-by-line record
python3 skills/lyric-composer-strict/scripts/validate.py \
  skills/lyric-composer-strict/examples/逐行质检卡样例.json

# Check whether a text prompt stays within 1,000 Unicode characters
python3 skills/lyric-composer-strict/scripts/check_prompt.py prompt.txt 1000
```

A successful validator run reports `PAPER_RECORD_PASS` and `AUDIO_UNTESTED`. This means the **self-reported audit data is structurally complete**—not that the program has proved the composition is musically compelling, correctly sung, or externally reviewed. The author must fill in real syllable-to-note annotations and human-check outcomes.

For hosts supporting Agent Skills, load `skills/lyric-composer-strict/` as the skill directory. For private ChatGPT plugin distribution, use the root `plugin.json` and `skills/` layout. **Pushing this repository to GitHub does not itself install the plugin into a ChatGPT account.**

See [User Guide](docs/USAGE.en.md) / [使用指南](docs/USAGE.zh-CN.md).

## What software can and cannot verify

| Machine-checkable | Requires human judgment or real audio |
|---|---|
| Required JSON fields and line IDs | Whether pinyin really matches the Chinese character in context |
| Character-to-syllable slot count | Whether tone sandhi and words sound natural when sung |
| Pitch notation format and positive note durations | Melodic quality, memorability, meaningful hooks |
| Listed finals against section's allowed finals | Whether a near rhyme is convincing or a line is emotionally resonant |
| Identical pinyin bases in neighboring rhyme positions | Whether performance accents, melisma, and breaths align |
| Presence of manually marked `pass` fields | Whether the self-reported `pass` judgments are trustworthy |

The tool does **not** analyze audio, auto-compose staff notation, sum durations into bars, independently verify pinyin against a dictionary, or score emotional originality. See [Audit Data Schema & Limits](docs/AUDIT-SCHEMA.en.md).

## Publication, privacy, and license

- Project version: `1.0.0`, preserving the existing skill workflow and validator behavior; this repository adds bilingual documentation and continuous integration.
- **Recommended repository visibility: Private** until the owner has reviewed the creator-specific preferences, feedback, and brief original lyric examples bundled in reference files.
- **No open-source license has been granted.** Public visibility does not automatically authorize copying, modification, or redistribution. The repository owner can choose an explicit license later.
- References to existing songs are for discussion of general writing and composition techniques; this repository does not distribute complete third-party lyrics, melodies, or recordings.

**Documentation:** [Architecture](docs/ARCHITECTURE.en.md) · [Usage](docs/USAGE.en.md) · [Schema](docs/AUDIT-SCHEMA.en.md) · [Development & QA](docs/DEVELOPMENT.en.md)

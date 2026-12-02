# Development, Testing & Maintenance (English)

**中文：** [DEVELOPMENT.zh-CN.md](DEVELOPMENT.zh-CN.md) · [Home](../README.en.md)

## Source and environment

Most of the project consists of an Agent Skill's Markdown instructions. Supporting tools use only Python's standard library. From repository root:

```bash
python3 -m unittest discover -s skills/lyric-composer-strict/tests -v
python3 skills/lyric-composer-strict/scripts/validate.py skills/lyric-composer-strict/examples/逐行质检卡样例.json
python3 skills/lyric-composer-strict/scripts/check_prompt.py path/to/prompt.txt 1000
```

No `pip install` is needed. GitHub Actions uses `.github/workflows/ci.yml` to run the unit tests, example audit, and basic manifest checks on push and pull requests.

## Changing a composition requirement

1. Decide whether the requirement is **universal** or **conditional on a song style or a specific request**.
2. Update `references/01-用户要求总账.md` first, preserving the context and precedence of the creator's instructions.
3. If the gate sequence changes, update both `references/02-逐步执行流水线.md` and `SKILL.md`; keep public documentation aligned with actual behavior.
4. When JSON fields change, update `examples/`, `scripts/validate.py`, the unit tests, and both localized `AUDIT-SCHEMA` documents.
5. For version or functionality changes, update `plugin.json` and the README documents. A new Git commit **does not automatically update a previously installed account plugin**; that requires the corresponding plugin update workflow.

## Minimum pre-commit checks

- All unit tests pass.
- The validator rejects deliberately malformed examples.
- Documented commands work from the repository root.
- Chinese and English docs agree on field names, gates, and implemented limits.
- No text claims that editor-supplied `pass` flags constitute automatic aesthetic proof.
- No written melodic sketch is described as having passed an audio audition when it has not.
- Rejected creator examples are not relabeled as positive case studies.
- Do not publish secrets, identifying personal information, or full third-party copyrighted lyrics/melodies/recordings without authorization.

## Known limitations and possible future work

The current version does not validate the syntax of `tonic`/`meter`, sum note values per bar, cross-check entered pinyin against a lexicon, or analyze actual singing and audio. Future work could add a formal JSON Schema, bar-level rest notation and duration checks, a context-sensitive Mandarin pronunciation resource, word-to-note timing alignment, audio comparison, and more precise diagnostics. These are **possible improvements, not existing features**.

## License and privacy

Private GitHub visibility is recommended initially; the reference material contains creator-specific requirements and feedback. Review the sources before making them public. No open-source license is included; the repository owner should explicitly choose one before allowing broader reuse. This is not a tool for cloning existing songs, and full third-party lyrics or melodic transcriptions should not be committed without permission.

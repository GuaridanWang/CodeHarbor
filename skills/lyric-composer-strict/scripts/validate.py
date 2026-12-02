#!/usr/bin/env python3
"""Fail-closed Chinese lyrics audit of *recorded* pitch, prosody and rhyme.

This program checks structure and internal consistency, NOT artistic merit. All
pinyin/tone labels and semantic checks are human supplied and require review.
"""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

HAN = re.compile(r"[\u3400-\u9fff]")
PIN = re.compile(r"^([a-züv:]+)([0-4])$", re.IGNORECASE)
NOTE = re.compile(r"^[A-G](?:#|b)?[0-8]$", re.IGNORECASE)
CHECKS = ["meaning", "word_choice", "syntax", "lexical_units", "tone_fit", "stress", "rhyme", "singability", "musical_relation", "originality"]
Y_FINALS = {"yi":"i", "yin":"in", "ying":"ing", "ya":"ia", "yan":"ian", "yang":"iang", "yao":"iao", "ye":"ie", "you":"iu", "yong":"iong", "yu":"ü", "yue":"üe", "yun":"ün", "yuan":"üan"}
W_FINALS = {"wu":"u", "wa":"ua", "wai":"uai", "wan":"uan", "wang":"uang", "wei":"ui", "wen":"un", "weng":"ueng", "wo":"uo"}
INITIALS = ["zh", "ch", "sh", "b", "p", "m", "f", "d", "t", "n", "l", "g", "k", "h", "j", "q", "x", "r", "z", "c", "s"]


def hanzi(s: str) -> list[str]:
    return HAN.findall(s)


def split_pinyin(p: str):
    m = PIN.fullmatch(str(p).lower().replace("u:", "ü").replace("v", "ü"))
    if not m:
        return None, None, None
    base, tone = m.group(1), int(m.group(2))
    if base in Y_FINALS:
        return base, int(tone), Y_FINALS[base]
    if base in W_FINALS:
        return base, int(tone), W_FINALS[base]
    tail = base
    for init in INITIALS:
        if base.startswith(init):
            tail = base[len(init):]
            if init in {"j", "q", "x"} and tail.startswith("u"):
                tail = "ü" + tail[1:]
            break
    if not tail:
        return base, tone, None
    return base, tone, tail


def audit(project: dict) -> list[tuple[str, str]]:
    errors: list[tuple[str, str]] = []
    def err(code, message):
        errors.append((code, message))
    for f in ("title", "tonic", "meter", "sections"):
        if not project.get(f):
            err("META", f"Missing project field: {f}")
    if not isinstance(project.get("sections"), list) or not project.get("sections"):
        return errors
    seen = set()
    for section in project["sections"]:
        name = section.get("name", "(unnamed section)")
        lines = section.get("lines")
        if not isinstance(lines, list) or not lines:
            err("SECTION", f"{name}: no lines")
            continue
        allowed = section.get("allowed_finals", [])
        positions = section.get("rhyme_lines", [])
        if not allowed:
            err("RHYME_PLAN", f"{name}: allowed_finals missing; each section needs a rhyme plan")
        if not positions:
            err("RHYME_PLAN", f"{name}: rhyme_lines missing; designate actual rhyme positions")
        if not all(isinstance(n, int) and 1 <= n <= len(lines) for n in positions):
            err("RHYME_PLAN", f"{name}: invalid rhyme_lines positions")
        rhymes = []
        for j, line in enumerate(lines, 1):
            line_id = line.get("id", f"{name}.{j}")
            if line_id in seen:
                err("DUPLICATE", f"{line_id}: repeated line ID")
            seen.add(line_id)
            prefix = f"{name}/{line_id}"
            chars = hanzi(line.get("text", ""))
            segments = line.get("segments", [])
            if not chars:
                err("EMPTY", f"{prefix}: no Chinese characters")
                continue
            if not segments or "".join(hanzi("".join(segments))) != "".join(chars):
                err("WORD_GROUPS", f"{prefix}: segment characters do not reconstruct the lyric exactly")
            if any(len(hanzi(s)) == 0 for s in segments):
                err("WORD_GROUPS", f"{prefix}: empty lexical segment")
            for field in ("semantic_role", "melody_relation", "entry", "breath", "revision_note"):
                if not str(line.get(field, "")).strip():
                    err("ANNOTATION", f"{prefix}: missing {field}")
            slots = line.get("slots", [])
            if len(slots) != len(chars):
                err("SYLLABLE_MAP", f"{prefix}: {len(chars)} Hanzi but {len(slots)} syllable slots")
            for k, (ch, sl) in enumerate(zip(chars, slots), 1):
                where = f"{prefix}[{k}:{ch}]"
                if sl.get("char") != ch:
                    err("CHAR", f"{where}: slot character mismatch {sl.get('char')!r}")
                _, tone, _ = split_pinyin(sl.get("pinyin", ""))
                if tone is None:
                    err("PINYIN", f"{where}: provide numeric pinyin, e.g. chun1")
                if sl.get("surface_tone") not in (0, 1, 2, 3, 4):
                    err("SURFACE_TONE", f"{where}: missing 0–4 tone after sandhi (human verified)")
                if tone is not None:
                    expected_pingze = "轻" if tone == 0 else ("平" if tone in (1,2) else "仄")
                    if sl.get("pingze") != expected_pingze:
                        err("PINGZE", f"{where}: expected {expected_pingze} for dictionary tone {tone}")
                notes = sl.get("notes", [])
                if not isinstance(notes, list) or not notes:
                    err("PITCH", f"{where}: no pitch note sequence")
                else:
                    for n in notes:
                        if not NOTE.fullmatch(str(n.get("pitch", ""))):
                            err("PITCH", f"{where}: invalid pitch {n.get('pitch')!r}")
                        if not isinstance(n.get("eighths"), (int, float)) or n.get("eighths", 0) <= 0:
                            err("DURATION", f"{where}: note requires positive eighth-note duration")
                if sl.get("stress") not in ("weak", "normal", "strong"):
                    err("STRESS", f"{where}: missing weak|normal|strong")
            checks = line.get("checks", {})
            for c in CHECKS:
                if checks.get(c) != "pass":
                    err("MANUAL_CHECK", f"{prefix}: {c}={checks.get(c, 'missing')}; cannot mark lyric final")
            if j in positions and slots:
                b, t, final = split_pinyin(slots[-1].get("pinyin", ""))
                if final is None:
                    err("RHYME", f"{prefix}: unable to resolve final of end syllable")
                elif final not in allowed:
                    err("RHYME", f"{prefix}: end syllable {b}{t}, final '{final}' not among {allowed}")
                rhymes.append((prefix,b,final))
        for (p1,b1,f1), (p2,b2,f2) in zip(rhymes, rhymes[1:]):
            if b1 and b1 == b2:
                err("SAME_SOUND", f"{p1} and {p2}: adjacent rhyming lines have identical pinyin base '{b1}'")
    return errors


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/validate.py PROJECT.json", file=sys.stderr)
        return 2
    try:
        project = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        print(f"FAIL: cannot read JSON: {exc}", file=sys.stderr)
        return 2
    problems = audit(project)
    if problems:
        print(f"FAIL: {len(problems)} audit errors (not suitable as final lyrics)")
        for code, msg in problems:
            print(f"[{code}] {msg}")
        return 1
    count = sum(len(s.get("lines", [])) for s in project["sections"])
    print(f"PAPER_RECORD_PASS: {count} lines have complete self-declared audits; manual judgments are NOT independently validated.")
    print("AUDIO_UNTESTED: this script cannot hear or verify a melody, voice or sung pronunciation.")
    print("NOTE: Pinyin labels and 'pass' judgments were supplied by the editor; spot-check them manually.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

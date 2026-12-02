#!/usr/bin/env python3
"""Count Unicode characters of a Suno prompt, including spaces and punctuation."""
import sys
from pathlib import Path
if __name__ == "__main__":
    if len(sys.argv) not in (2,3):
        sys.exit("usage: python3 scripts/check_prompt.py prompt.txt [max_characters=1000]")
    txt = Path(sys.argv[1]).read_text(encoding="utf-8")
    limit = int(sys.argv[2]) if len(sys.argv) == 3 else 1000
    length = len(txt)
    print(f"{length} Unicode characters / limit {limit}: {'PASS' if length <= limit else 'FAIL'}")
    sys.exit(0 if length <= limit else 1)

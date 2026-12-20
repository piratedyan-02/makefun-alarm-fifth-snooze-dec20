#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty 'The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze' ($2,
https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31), by @piratedyan-02.
Gate: one line, at most 139 characters. This line is 125 characters,
fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = "Fifth snooze. I told your 9 a.m. meeting you're 'in transit.' You're in bed. The blanket and I are now legally your managers."

def main() -> None:
    assert 1 <= len(LINE) <= 139
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()

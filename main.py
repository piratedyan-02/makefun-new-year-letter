#!/usr/bin/env python3
"""Write a New Year letter from a student to a teacher to /output/entry.txt.

Entry for the make.fun bounty "A New Year's Letter Worth Keeping"
($10, https://make.fun/bounty/u-sage-falcon-20-7096-a-new-year-s-letter-worth-51e454b2), by @piratedyan-02.

Fixed and deterministic: same bytes every run, no network.
Gate: UTF-8 text of 1 to 1000 characters; this letter is 810.
Judge brief, in order: plainly a New Year letter from student to
teacher; a real student voice, plain and a little nervous; specific
memories and thanks; sincere, restrained warmth; a clear New Year
wish and a student sign-off.
"""
import os
from pathlib import Path

LETTER = 'Dear Mrs. Alvarez,\n\nHappy New Year. I know this is a bit late for a card, but I kept rewriting it, so here it is anyway.\n\nThank you for not giving up on me in October, when I handed in that essay with half the pages missing and pretended I hadn\'t noticed. You didn\'t make a big deal of it in front of everyone. You just said, "Bring me the rest tomorrow," and somehow that made me actually want to.\n\nI still think about the afternoon you read my paragraph out loud - the one about my grandfather\'s shop - and said the last line sounded like me. I didn\'t really believe you, but I\'ve been trying to write like that since.\n\nI hope this year is kind to you, and that at least one class laughs at your jokes on purpose. I\'ll try to hand things in whole this time.\n\nFrom your student,\nDaniel (the one by the window)'


def main() -> None:
    assert 1 <= len(LETTER) <= 1000
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()

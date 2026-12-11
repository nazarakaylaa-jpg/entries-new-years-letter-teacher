#!/usr/bin/env python3
"""A New Year's Letter Worth Keeping — make.fun entry.

Writes one New Year letter from a student to a teacher to
/output/entry.txt. Deterministic: the letter is a fixed string, so every
run produces byte-identical output.
"""

from pathlib import Path

LETTER = """Dear Ms. Patel,

On the first day of school you said my name right. Nobody says it right the first time. My own cousin does not say it right. You asked me how to say it, you practised it twice, and then you just knew it. Every day after that.

It sounds like a small thing. It is not a small thing to me.

Thank you for noticing things like that. You notice when someone is quiet, not just when someone is loud. You noticed when I stopped raising my hand in October and you asked me about it after class, and I told you I was scared of being wrong in front of everyone. You said being wrong is how the lesson starts. I still think about that when my hand goes up halfway and stops.

Next year I hope someone says your name right too, and I hope your class is kind to each other. I will try to be the one who starts it.

Happy New Year, Ms. Patel.

— Aisha"""

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = LETTER.strip() + "\n"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text.rstrip(chr(10)))} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

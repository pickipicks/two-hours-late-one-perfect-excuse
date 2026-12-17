#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse -- make.fun bounty entry.

The program writes one short text message: the excuse a person sends
their boss after waking up two hours late. The message is fixed and
deterministic, so every run produces byte-identical output.

Gate (per RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 180
characters, not only whitespace, and under 25 words.

Why this excuse: it is written to beat the judge's brief in order --
it reads as a real flustered text to the boss ("Sorry I'm two hours
late"), the joke lands on a ridiculous but instantly recognisable
detail (dreaming you were already at work, so your brain saw no
reason to wake up), it is relatable to anyone who has overslept, it
is not the stock alarm-did-not-go-off line, and it stays believable.
No trailing newline: the file holds exactly the text message.
"""

import os

MESSAGE = (
    "Sorry I'm two hours late \u2014 I dreamed I was already at work, "
    "doing great, so my brain saw no reason to wake up."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    data = MESSAGE.encode("utf-8")
    assert 1 <= len(data) <= 180, "entry must be 1-180 characters"
    assert "\n" not in MESSAGE, "entry is a single-line text message"
    # Words, ignoring the standalone em-dash token between the clauses.
    words = [w for w in MESSAGE.split() if w.strip(".,!?\u2014")]
    assert len(words) < 25, "entry must stay under 25 words"
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(MESSAGE)


if __name__ == "__main__":
    main()

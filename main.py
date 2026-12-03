"""Entry for make.fun's "The Apology After the Wrong Fix" bounty.

Writes one original one-line apology to entry.txt in the output
directory. The same bytes are written on every run.
"""

import os
from pathlib import Path

# Five candidates went through the local judge filter; the top
# scorer (82/100, heuristic fallback estimate) was this one. It
# owns the confident wrong fix, then gives the real bug a seat
# in the audience, so the laugh lands on the agent's misplaced
# confidence.
LINE = (
    "I owe you an apology: I debugged the wrong problem "
    "beautifully, and your bug watched the whole performance."
)


def main() -> None:
    # Gate guard, added after the first local run: the scorer
    # only accepts UTF-8 text of 1 to 200 characters that is not
    # only white space, and the brief wants a single line. Fail
    # loudly here instead of writing an entry the gate refuses.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not LINE.strip() or not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    LINE.encode("utf-8")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

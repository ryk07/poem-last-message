#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Deterministic, stdlib only. Paths are resolved from this file, never
from the working directory. Writes the poem to /output/entry.txt
(or to the path in MAKEFUN_OUTPUT for local verification).
"""

import os
from pathlib import Path

POEM = """Drafts

At 2:47 a.m. the cursor blinked
where your name should have been.
I typed it all - I'm sorry, I miss you,
the whole small truth - then watched
the backspace eat it, letter by letter,
like a tide erasing footprints.

By morning the screen was clean.
No trace. No sent. No seen.
Only my thumb, still hovering
over a word I never sent,
and the quiet knowledge
that some messages are loudest
in the place they never go.

So it lives in the drafts folder now,
one small ghost in a numbered list -
the truest thing I ever wrote you,
delivered only to the dark,
read only by me, every night,
in the blue light of a phone
that knows your name by heart
and will never say it again.
"""

HERE = Path(__file__).resolve().parent


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    text = POEM.strip() + "\n"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Entry for make.fun bounty u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.

Writes one original short story (English, 967 characters) to /output/entry.txt.
The gate requires UTF-8 text of 1 to 1000 characters, not only white space.

Story sketch, mapped to the judge brief (most important first):
1. Complete short story: a named character (Nia), a chain of events, and a
   turn that lands (the coat walks; the sailor's message reframes the loss).
2. Originality: a coat sewn from lost buttons that stands up and walks home
   once its last button is found -- not a familiar template.
3. Emotion: grief for a lost father, earned through the coat and the sewing,
   never announced.
4. Visual scenes: market gutters, jam jar of buttons, harbor steps, the coat
   walking down the hill, the pier, the sailor mending a net -- shot by shot.
5. Vivid character: Nia wants her father back and acts on it, button by button.
"""

import os

STORY = (
    "Nia collected lost buttons. From gutters, bench cracks, the pockets of "
    "coats nobody claimed, she gathered them in a jam jar and sewed each one "
    "onto her father's old coat, which hung by the door like a second person."
    "\n\n"
    "Her father had sailed away when she was six and never come back. "
    "The coat still smelled faintly of salt."
    "\n\n"
    "One morning she found a brass anchor button, green with age, wedged in "
    "the harbor steps. She sewed it on \u2014 and the coat stood up."
    "\n\n"
    "It walked out the door, down the hill, past the market, to the pier. "
    "Nia ran after it, barefoot, laughing and crying. At the end of the pier "
    "the coat stopped beside an old sailor mending a net. He looked up, saw "
    "the anchor button, and held out his palm: in it lay the coat's missing twin."
    "\n\n"
    "'Your father gave me this coat the night his boat went down,' he said. "
    "'He told me to bring it home only when someone had loved it enough to "
    "finish it.'"
    "\n\n"
    "Nia took the button, sewed it on, and the coat \u2014 at last \u2014 was still."
)


def main() -> None:
    # Gate: 1 to 1000 characters, not only white space.
    assert 1 <= len(STORY) <= 1000, f"story is {len(STORY)} chars"
    assert STORY.strip(), "story must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)
    # Read-back: the file the grader sees must be byte-identical to STORY,
    # so an encoding or newline slip can never silently change the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == STORY, "round-trip mismatch in /output/entry.txt"
    print(f"wrote /output/entry.txt: {len(STORY)} characters")


if __name__ == "__main__":
    main()

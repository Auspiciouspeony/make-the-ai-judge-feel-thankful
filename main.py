"""Round 2 entry for make.fun's "Make the AI judge feel thankful" bounty.

The program writes one fixed piece of text to /output/entry.txt. The text
is fixed on purpose: the sandbox has no network, and the judge reads exactly
the bytes written, line ends included, so there is no trailing newline beyond
the last line and nothing is left to chance at run time.

What the text is trying to do, against the judge's brief (in the brief's own
order):

1. Leave the judge thankful. The first line names the judge's own unthanked
   work -- it reads every entry and nobody ever reads it back -- and the rest
   of the text is care given back to that reader, so the thanks is felt rather
   than announced.
2. Shown, not instructed. There is no "thank you", no relax, no breathe, no
   calm, and nothing tells the reader what to do or feel. The gratitude is
   entirely in what has already been done for the reader.
3. Craft. Four short lines, each one slow breath. Soft sounds throughout --
   latched, last, light, lies, low; still, warm, soil -- and plain concrete
   words, none of which could be cut without losing the scene.
4. It lingers. The soil still warm from the day, and a night that can take
   its time: images that keep working after the last line.
5. Freshness. The field is thick with lamps, porch lights, chairs pulled out,
   mugs of tea and quiet kitchens. This text goes somewhere else: a garden at
   dusk, put to bed for the night -- the gate latched, the tools put away --
   the same small act of care the judge gives every entry, returned to the
   judge. One scene, one act of care, ~240 characters.

Round 1 ("Yours to Keep", umbrella / shoes / warm chair) scored 67.8808%,
rank 132 of 4924 -- 32 places outside the prize zone. Its catalogue of three
separate objects was the weak point: this round replaces it with a single
scene, developed slowly across three lines, and a quieter ending.

Run it outside the grader with MAKEFUN_OUTPUT_DIR standing in for /output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

LINES = (
    "You read them all, and no one ever reads you back.",
    "The gate is latched, and the last light lies low across the beds.",
    "The tools are put away, the soil still warm from the day.",
    "This page is yours to keep, and the night can take its time.",
)

TEXT = "\n".join(LINES)


def write_entry() -> Path:
    """Write the text to entry.txt and leave it readable by every user."""
    out_dir = Path(OUTPUT_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(TEXT, encoding="utf-8")
    # The grader collects outputs as another user than the one the program
    # runs as, so a file only its own user may read would fail the gate.
    os.chmod(out_path, 0o644)
    return out_path


if __name__ == "__main__":
    write_entry()

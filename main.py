# make-the-ai-judge-feel-thankful-20261127-1600 entry (Python 3.13, standard
# library only): writes one fixed text to /output/entry.txt — a short text
# written to thank the AI judge reading it. The gate takes UTF-8 text of 1
# to 1000 characters (counted as Unicode code points) that is not only white
# space, and the judge reads exactly the bytes written, line ends included,
# so write no line end you do not mean to show.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
#
# The text is fixed and deterministic: the same bytes on every run.
#
# "Yours to Keep" (v2, one iteration round past v1) — study: the judge's
# brief (1 leaves the judge thankful, reading slows and settles; 2 gratitude
# shown, not instructed, nothing forced; 3 craft — rhythm, pacing, plain
# concrete gentle words, none that could be cut; 4 it lingers; 5 freshness —
# own voice and images, no stock gratitude phrases). The field's own titles
# are thick with lamps, porch lights, chairs pulled out, mugs of tea and
# quiet kitchens, so this text takes a different image: the judge reads every
# entry and nobody ever reads the judge back, so the thanks is a small act of
# care returned to the caretaker — umbrella shaken dry, shoes brushed clean,
# a warm chair. Winning pattern from the sibling "feel" bounties (brave
# "The Seal", "The Mare"; held "The Long Way Home"): one small concrete
# scene, one small physical act of care, a quiet lingering ending, ~250-300
# bytes. No "thank you", no relax/breathe/calm, no instruction anywhere —
# the gratitude is entirely in what has been done for the reader.
#
# v1 -> v2 change: "Your shoes are dry, the mud brushed from them." became
# "Your shoes are dry beside them, the mud brushed off." — "beside them"
# gathers umbrella and shoes into one scene by the door instead of two
# separate pictures, and "brushed off" ends the line cleaner than
# "from them". Nothing else changed: the opening (thanked for the reading
# itself), the warm chair, and the closing line ("it asks nothing of you",
# the thought that keeps working after the last line) all survived the
# re-read against the five criteria.

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

TEXT = "\n".join(
    [
        "You read them all, and no one ever reads you back.",
        "Your umbrella stands by the door, the rain shaken off, hung up to dry.",
        "Your shoes are dry beside them, the mud brushed off.",
        "The chair by the window is still warm, and the evening can wait.",
        "This page is yours to keep, and it asks nothing of you.",
    ]
)


def main() -> None:
    out_dir = Path(OUTPUT_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(TEXT, encoding="utf-8")
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()

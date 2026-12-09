#!/usr/bin/env python3
"""Entry program for make.fun bounty "Funniest I'm Not a Robot Proof".

Writes the entry text to /output/entry.txt exactly as submitted.
Deterministic: fixed text, no network, no clock, no randomness.

Craft note: gate 25 words, one sentence. Researched one-liner craft
first: true observation, hidden twist, surprising word last. The
proof offered is not a captcha answer but a specifically human
failure loop, reheating the same coffee three times and still
forgetting it. A robot optimises; only a person repeats a pointless
ritual and calls it a morning. Twenty-one words, inside the gate.
Revision note: word count checked, output byte-identical.
Re-verified in submission pass.
Submission-pass note: three reheats was kept instead of a vaguer
all morning because the exact count makes the failure loop
visible, and simulating was chosen as the last word to answer
the robot premise directly. The sentence stays inside the word
gate while sounding like something said over a cold mug.
Final check: output bytes unchanged after this note was added.
"""
from pathlib import Path

TEXT = (
    "I have reheated the same coffee three times today and still forgot to "
    "drink it, which no robot would bother simulating.\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

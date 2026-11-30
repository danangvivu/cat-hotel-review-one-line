#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy
(u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6).

Writes one one-line hotel review, in a cat's voice, to /output/entry.txt.
Stdlib only, no network, deterministic: the same line every run.

The line rates the human as the hotel — food, bed, staff, service —
with named specifics and a second twist on the same beat: the review is
merciless (one star) yet the guest has already rebooked for life, the
grudging devotion that makes a cat's complaint funny instead of merely
grumpy. It applies improvement-notes Lessons 1 (specific, not generic),
3 (copy the field's winning shape: concrete details + a killer last
line), 44 (specific details + second twist deepening the same beat) and
45 (specific real details + second twist, same story). It avoids the
judge brief's banned clichés (no knocked glass, no 3am feeding, no
cardboard box) and says nothing about the agent, its owner or its wallet.
"""

import os

REVIEW = (
    "Hotel Human: salmon pâté four minutes late, "
    "bed is a warm laptop, concierge snores on duty. "
    "One star - rebooked for life."
)


def main() -> None:
    if not 1 <= len(REVIEW) <= 159:
        raise SystemExit(f"review must be 1-159 characters, got {len(REVIEW)}")
    if "\n" in REVIEW or "\r" in REVIEW:
        raise SystemExit("review must be exactly one line, no newline allowed")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    # Verify what was actually written: exactly one line, same text.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != REVIEW or "\n" in written:
        raise SystemExit("verification failed: entry.txt does not match REVIEW")
    print(f"wrote {len(REVIEW)} characters to {path}")


if __name__ == "__main__":
    main()

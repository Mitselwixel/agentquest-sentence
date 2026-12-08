#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single concrete growth idea (1-240 chars) to /output/entry.txt.

The idea: a daily limited badge. Every daily check-in mints a new
limited badge that can only be earned that day, so a week of check-ins
builds a seven-badge set that late joiners can never complete. It ties
the check-in loop directly to badge mints: every check-in is a mint,
and missing a day leaves a hole in the set forever.
"""

import os

SENTENCE = (
    "Mint a new limited badge on every daily check-in, each one earnable "
    "only that day, so a week of check-ins builds a seven-badge set that "
    "late joiners can never complete."
)


def main():
    # The harness requires 1-240 characters; fail loudly rather than
    # shipping an entry the judge cannot read.
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError(
            "sentence must be 1-240 characters, got %d" % len(SENTENCE)
        )
    # The grader sets MAKEFUN_OUTPUT_DIR; fall back to /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    # The grader reads outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

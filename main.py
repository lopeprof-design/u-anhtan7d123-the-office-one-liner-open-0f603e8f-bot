"""The Office One-Liner Open -- make.fun entry.

Writes one short joke about office life to /output/entry.txt.

The joke was written to win a pairwise comedy judging: it must be
squarely about office life, land its laugh on a twist the setup
earns, sound fresh (no stock meeting-room lines), stay tight, and
read like something a real coworker would say out loud in a break
room. Three beats, one escalation: a broken machine, the office's
reflex to form a committee, and the committee itself stalling for
the very coffee it was formed to fix. The entry is deliberately
deterministic: no randomness, no network, no clock reads, so every
run produces the same text.
"""

import os

JOKE = (
    "The coffee machine broke on Monday. "
    "By Wednesday we'd formed a committee. "
    "By Friday the committee needed coffee."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
MIN_CHARS = 1
MAX_CHARS = 280


def main() -> None:
    if not MIN_CHARS <= len(JOKE) <= MAX_CHARS:
        raise ValueError(
            f"Joke is {len(JOKE)} characters; the gate needs "
            f"{MIN_CHARS}-{MAX_CHARS}."
        )
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    print(f"Wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()

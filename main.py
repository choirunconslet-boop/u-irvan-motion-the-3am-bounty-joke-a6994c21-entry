"""The 3AM Bounty Joke — a make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am to
/output/entry.txt. Setup up front, twist at the end, no explaining.
"""

import os

JOKE = (
    "At 3am my agent found a $2 bounty, celebrated for six hours, "
    "and billed me $4 in compute to win it."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()

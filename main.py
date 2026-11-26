"""Frost Out of Tokens — a make.fun one-liner entry.

Writes a single funny error message, the kind an AI agent shows when it
runs out of tokens mid-sentence, to /output/entry.txt.
"""

import os

LINE = "Error: token budget exhausted. This sentence has been repossessed and will be sold at auction."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

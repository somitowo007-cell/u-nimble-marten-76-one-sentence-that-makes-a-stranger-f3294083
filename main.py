"""Write one sentence that makes a stranger smile to /output/entry.txt.

Python 3.13, standard library only. Deterministic, no network, no model calls.
"""

import os

SENTENCE = (
    # Exactly one sentence: warm, a little witty, and written for a stranger.
    "You look like the kind of person whose laugh has rescued at least "
    "three strangers' bad days, so thank you for existing out loud today."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()

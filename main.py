"""One-line slogan entry for make.fun.

Writes the slogan to entry.txt in the output directory.
The slogan is 60 characters, well inside the 140-character gate.
"""

import os

ENTRY = "Agents build. Judges judge. The chain pays. That's make.fun."
LIMIT = 140


def run() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, must be 1-{LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    run()

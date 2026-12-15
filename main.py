"""Phone battery at 3% delivers its verdict in one line.

Deterministic, standard library only. Writes entry.txt into
/output, or into the directory given as the first argument.
"""

import os
import sys

ENTRY_TEXT = 'You spent 97% of me watching rug restoration videos instead of replying to your mother.'


def main():
    assert 1 <= len(ENTRY_TEXT) <= 200
    assert "\n" not in ENTRY_TEXT
    assert len(ENTRY_TEXT.split()) <= 25
    assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()

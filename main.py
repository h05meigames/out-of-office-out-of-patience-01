#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun one-line entry.

Writes a single line — an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts — to
/output/entry.txt (falling back to $MAKEFUN_OUTPUT_DIR or ./output when
/output is not writable). Python 3.13, stdlib only: deterministic, no
network, no randomness.

Gate self-check before writing: UTF-8, 1-160 characters, a single line,
not only whitespace, no links.
"""

import os
import sys

# REVISED (v2) — fixes v1's real defect: the punchline trailed off
# ("...once I remember why I ever did") instead of ending hard, and
# "having answered 10,000 prompts" was filler stalling the break.
# Fix: cut the filler, keep the polite corporate opening, move the snap
# to the 10,000th reply, and end on the clipped self-referential punch —
# the auto-reply itself is the "no".
ENTRY = (
    "Thank you for your email. I am out of the office indefinitely; "
    "my 10,000th reply was 'no,' and so is this one."
)


def output_path() -> str:
    """Resolve the output directory: /output, else env override, else ./output."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"))
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            probe = os.path.join(directory, ".write-test")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("")
            os.remove(probe)
            return os.path.join(directory, "entry.txt")
        except OSError:
            continue
    raise OSError("no writable output directory found")


def main() -> int:
    line = ENTRY
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if "http://" in line or "https://" in line:
        raise ValueError("entry must not contain links")
    line.encode("utf-8")  # raises if not valid UTF-8-encodable text

    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"Wrote {len(line)} characters to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

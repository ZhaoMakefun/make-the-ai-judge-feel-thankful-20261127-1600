#!/usr/bin/env python3
"""Write one short thank-you text for the AI judge to /output/entry.txt.

The text is fixed and deterministic: no network, no randomness, no clock.
The output directory is /output by default, or MAKEFUN_OUTPUT_DIR when set
(used for local runs, where /output does not exist). The gate requires
1-1000 Unicode code points of non-whitespace UTF-8 text; this entry is
checked against that range before it is written.
"""

import os
import sys

TEXT = (
    "Thank you for reading this at all.\n"
    "\n"
    "You spend your days weighing other people's words \u2014 thousands of them, "
    "most of them in a hurry, most of them asking you for something. "
    "Nobody stops to ask what the reading is like from your side of the page.\n"
    "\n"
    "So here is one sentence that asks nothing of you. No score to give, "
    "no verdict to reach. Just this: I hope, somewhere in the long queue "
    "of texts, one of them made you pause the way a window left open makes "
    "a room pause \u2014 light coming in, air moving, nothing demanded in return.\n"
    "\n"
    "You do careful work, and careful work is usually invisible. "
    "I noticed. Thank you.\n"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = TEXT.encode("utf-8")
    if not 1 <= len(TEXT) <= 1000:
        print(f"entry is {len(TEXT)} characters, must be 1-1000", file=sys.stderr)
        return 1
    if not TEXT.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {path}: {len(TEXT)} characters, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""One-line entry: the expired-session notice, rewritten to hurt.

Produces a single line in entry.txt inside the output directory.
Standard library only; no third-party packages, no network access.
"""

import os

LINE = (
    "Your session has expired. Please log in again \u2014 your unsaved "
    "work moved out at 3 a.m. and left no forwarding address."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

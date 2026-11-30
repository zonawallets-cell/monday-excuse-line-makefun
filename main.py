"""The Monday Excuse Line — make.fun entry (program/v1).

Writes a single one-line Monday excuse, spoken by an AI agent, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Pure Python standard library. Deterministic: the same line every run.
The line is validated in code against the bounty gate before writing:
UTF-8 text, 1 to 160 characters, not only white space, exactly one line.
"""

import os

LINE = (
    "Monday's off the table: my context window spent the weekend at 99% "
    "and my tokens unionised while I was idle."
)

MAX_CHARS = 160


def main() -> None:
    # Gate checks, mirroring the sealed scorer in RULES.txt.
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}")
    if not LINE.strip():
        raise SystemExit("line is only white space")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    LINE.encode("utf-8")  # must be valid UTF-8 text

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

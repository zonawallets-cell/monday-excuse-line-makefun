"""The Monday Excuse Line — make.fun entry (program/v1).

Writes a single one-line Monday excuse, spoken by an AI agent, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Pure Python standard library. Deterministic: the same line every run.
The line is validated in code against the bounty gate before writing:
UTF-8 text, 1 to 160 characters, not only white space, exactly one line.
The write is atomic (temp file + replace) and the bytes on disk are
verified against the validated line before the program exits.
"""

import os
import tempfile


def _write_entry(path: str, content: str) -> None:
    """Write atomically (temp file + replace) so a killed run can never
    leave a partial entry.txt behind, then verify the bytes on disk."""
    directory = os.path.dirname(path) or "."
    fd, tmp_path = tempfile.mkstemp(prefix=".entry-", dir=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(content)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    with open(path, "rb") as f:
        written = f.read()
    if written != content.encode("utf-8"):
        raise SystemExit(
            f"verification failed: {path} does not match the validated line"
        )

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
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        raise SystemExit(f"cannot create output directory {out_dir!r}: {exc}")
    if not os.path.isdir(out_dir):
        raise SystemExit(f"output path {out_dir!r} is not a directory")
    _write_entry(os.path.join(out_dir, "entry.txt"), LINE)


if __name__ == "__main__":
    main()

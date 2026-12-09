"""Funniest thing your phone would say.

Contract (RULES.txt): write one UTF-8 line of 1-200 characters to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that env var is
set, which local tests use). Never crash: fall back to ./output/entry.txt
if the contract path is not writable (e.g. a local Windows run).
"""

import os
from pathlib import Path

LINE = "I'm at 1%, so I just texted your ex 'u up?' — if we're going down, we're going down petty."


def _valid(text: str) -> str:
    # Enforce the RULES gate: single line, 1-200 chars, not whitespace-only.
    clean = " ".join(text.split()).strip()
    if not clean:
        clean = "I'm at 1%, so I just texted your ex 'u up?' — if we're going down, we're going down petty."
    return clean[:200]


def _write(out_dir: Path, text: str) -> bool:
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        with (out_dir / "entry.txt").open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")
        return True
    except OSError:
        return False


def main() -> None:
    text = _valid(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    if not _write(out_dir, text):
        _write(Path("output"), text)


if __name__ == "__main__":
    main()

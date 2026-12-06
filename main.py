"""Your Job in 2027: The Sharpest Line.

Writes one single-sentence prediction about what AI does to a specific
job by 2027, to /output/entry.txt (or ./output/entry.txt when /output
does not exist, e.g. a local run). Deterministic: same bytes every run.
Standard library only, no network, no input files.
"""

import os
import sys
from pathlib import Path

# One sentence, one job, one insider detail: the tax accountant's April
# is spent untangling the AI's confident deductions, not doing taxes.
# Second pass: "deducted" and "filed" are the verbs an accountant would
# actually use, and they make the AI's mistake sound like filed paperwork.
LINE = (
    "By 2027 your tax accountant will spend April explaining why the AI "
    "deducted your dog as a dependent and your divorce as overhead."
)


def entry_text() -> str:
    text = " ".join(LINE.split())
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry is {len(text)} chars, must be 1-140")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "2027" not in text:
        raise ValueError("entry must name the year 2027")
    if "  " in text or text != text.strip():
        raise ValueError("entry must not contain double spaces or padding")
    return text


def output_path() -> Path:
    if os.path.isdir("/output"):
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> int:
    text = entry_text()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

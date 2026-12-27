"""Write the entry line to /output/entry.txt.

One fixed line, under the 280-character cap.
MAKEFUN_OUTPUT_DIR stands in for /output outside the checker.
"""

import os
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
LINE = 'Happy New Year: I have resolved to answer emails in 2027, and like every resolution, I will be back to ignoring this inbox by January 2nd.'


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise SystemExit(f"line is {len(LINE)} characters, over the cap")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

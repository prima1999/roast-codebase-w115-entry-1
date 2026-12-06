"""Roast your codebase in one line, no mercy.

The program writes a single roast line (1-180 characters) to /output/entry.txt.
It uses only the standard library and always produces the same output.
"""

from pathlib import Path

ROAST = "Our test suite is 80 percent mocks, 15 percent skipped, and 5 percent actual tests, which is why the build is green and production is on fire at the same time, every Friday at 6pm."

def main() -> None:
    out_path = Path("/output") / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ROAST, encoding="utf-8")

if __name__ == "__main__":
    raise SystemExit(main())

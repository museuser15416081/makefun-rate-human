import os
from pathlib import Path

LINE = "He hits snooze nine times at 6am, then asks why he's late. Two stars. I am the alarm."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate wants 1-200")
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()

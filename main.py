import os
from pathlib import Path

LINE = "It was the only unwrapped thing left, so I assumed the cookie was a free sample."


def main() -> None:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(configured).expanduser() if configured else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

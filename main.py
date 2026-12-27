import os
from pathlib import Path

LINE = (
    "Out for New Year's Day — and since this auto-reply only fires "
    "once per sender, your follow-up is just you wishing the void a "
    "happy new year."
)


def main() -> None:
    # Gate: UTF-8 text, 1-280 characters, not only whitespace.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()

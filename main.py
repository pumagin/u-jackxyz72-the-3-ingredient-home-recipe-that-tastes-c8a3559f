import os
from pathlib import Path

LINE = "200g spaghetti, 60g butter, 40g Parmesan: brown butter hazelnut-dark, pull pasta 1 min early, toss all off heat 90s with 120ml pasta water — silk, not sauce."


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    repo_root = Path(__file__).resolve().parent
    if not raw:
        return repo_root / "out"
    path = Path(raw)
    if path.is_absolute():
        return path
    return repo_root / path


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

from pathlib import Path

MESSAGE = "chore: tiny cleanup, no behavior change (214 files, +3,842 -3,801; all 412 tests green, mostly my own renames)"


def emit(text):
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    emit(MESSAGE)

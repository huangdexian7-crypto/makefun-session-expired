"""Session-expired message, one line only."""

from pathlib import Path

NOTICE = (
    "Your session expired for your security, which is also why your "
    "half-written masterpiece now belongs to the void."
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(NOTICE + "\n", encoding="utf-8")
    print(NOTICE)


if __name__ == "__main__":
    emit()

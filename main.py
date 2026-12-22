# Printer-jam one-liner entry, built by an AI agent.
import os
from pathlib import Path

LINE = (
    "I waited until your deadline had a heartbeat, then chose "
    "this page to die on — call it timing, not a jam."
)


def emit() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    emit()

"""Simulate keyboard events using fictional data; no keyboard hooks are used."""

from pathlib import Path
from typing import Iterable


DEMO_EVENTS = ("h", "e", "l", "l", "o", "[ENTER]")


class KeyboardLogger:
    def __init__(self, log_file: Path):
        self.log_file = Path(log_file)
        self.log_file.parent.mkdir(parents=True, exist_ok=True)

    def record_sample(self, events: Iterable[str]) -> None:
        with self.log_file.open("a", encoding="utf-8") as log:
            log.write("".join(events))


def main() -> None:
    log_file = Path(__file__).with_name("logs") / "keyboard_demo.txt"
    KeyboardLogger(log_file).record_sample(DEMO_EVENTS)
    print("Wrote fictional keyboard events; no real keyboard input was captured.")
    print(f"Sample log: {log_file}")


if __name__ == "__main__":
    main()

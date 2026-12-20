#!/usr/bin/env python3
"""Alarm clock after fifth snooze: formal report, pity last."""
from pathlib import Path

PARTS = ("Five snoozes. I've told your calendar, your boss, and the ",
         "7:42 train, and the train left anyway, out of pity.")


def build_line():
    line = "".join(PARTS).strip()
    assert "7:42" in line
    assert line.endswith("pity.")
    assert "\n" not in line
    assert len(line) <= 139, len(line)
    return line


def emit():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    emit()

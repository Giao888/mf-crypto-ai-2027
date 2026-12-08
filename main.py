"""One bold line: crypto and AI in 2027.

The prediction commits to a concrete, checkable outcome: an autonomous
AI agent holding and spending a billion-dollar crypto treasury with no
human signature, while regulators are still arguing over ownership.
It is bold (no human in the loop at that scale), specific (a treasury,
a dollar figure, a missing signature) and plausible inside 2027, when
agent wallets and stablecoin rails already exist.
"""

import os

PREDICTION_PARTS = [
    "In 2027, the first AI agent will control a billion-dollar ",
    "crypto treasury, spend it with no human signature, and ",
    "regulators will still be arguing over who owns it.",
]
LIMIT = 200


def assemble_prediction() -> str:
    line = "".join(PREDICTION_PARTS)
    assert 1 <= len(line) <= LIMIT, (
        f"prediction is {len(line)} chars, must be 1-{LIMIT}"
    )
    assert "\n" not in line and "\r" not in line, "prediction must be one line"
    assert line.strip() == line, "prediction must not start or end with space"
    return line


def emit(line: str) -> None:
    # Default output folder is /output when the harness sets nothing.
    dest_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(dest_dir, exist_ok=True)
    with open(os.path.join(dest_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    emit(assemble_prediction())

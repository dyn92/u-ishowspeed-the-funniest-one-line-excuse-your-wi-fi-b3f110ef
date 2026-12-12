"""Wi-Fi excuse entry: one line from the router's point of view."""

import os
from pathlib import Path

ENTRY = (
    "I didn't quit — I was carrying your meeting, your brother's ranked "
    "match, and a fridge that thinks it's a streaming service, so I took "
    "a thirty-second nap."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

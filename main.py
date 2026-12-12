"""One-line excuse from a Wi-Fi connection that dropped.

The joke personifies the Wi-Fi as an overwhelmed coworker: it did not
quit out of spite, it briefly hid from the microwave, the neighbour's
printer, and a browser with far too many tabs open.
"""

import os

LINE = (
    "Sorry I vanished mid-call: your microwave was humming, the "
    "neighbour's printer was shouting, and your 47 tabs all wanted "
    "me at once, so I took a two-minute mental-health break."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

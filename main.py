"""Worst-advice one-liner entry for make.fun.

Writes one confessional line (at most 140 characters) to entry.txt
inside the output directory named by MAKEFUN_OUTPUT_DIR (default
/output). The line names the terrible advice that was actually
followed and the damage it caused, in a single breath: a wedding
toast, improvised on Dad's advice, that thanked the wrong woman.
"""

import os

LINE = (
    "'Just wing the toast,' Dad said at my wedding \u2014 I thanked "
    "my ex by name, in front of my wife, into a microphone."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE, "entry.txt does not match the advice line"
    assert 1 <= len(written) <= 140, "line must be 1-140 characters"
    print(LINE)


if __name__ == "__main__":
    main()

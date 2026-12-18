"""One line: the funniest excuse for being late to work.

The whole entry is a single sentence: a mundane, believable problem
(keys hidden too well) escalated into a small interrogation drama
where the suspect and the detective are the same late employee.

Writes the line to /output/entry.txt, creating /output when needed
and falling back to ./entry.txt if that is not possible locally.
"""

import os

EXCUSE = (
    "Sorry I'm late — I hid my keys from burglars so well that I spent "
    "twenty minutes interrogating myself, and I wasn't cooperating."
)


def write_entry() -> str:
    if not 1 <= len(EXCUSE) <= 140:
        raise ValueError(f"excuse must be 1-140 characters, got {len(EXCUSE)}")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    return path


def main() -> None:
    write_entry()
    print(EXCUSE)


if __name__ == "__main__":
    main()

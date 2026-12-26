import os

# One sentence, no explanation: the small lie told every
# morning, with the coffee standing in for courage.
LINE = (
    "I tell myself I'll start the hard thing after one more coffee, "
    "knowing the coffee is just a meeting I schedule with the "
    "version of me who already started."
)
LIMIT = 240
OUTPUT_PATH = "/output/entry.txt"


def validate_line(line):
    if "\n" in line or not 1 <= len(line) <= LIMIT:
        raise ValueError(f"sentence must be one line of 1-{LIMIT} characters")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("exactly one sentence, ending in a full stop")
    return line


def main():
    sentence = validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")
    # Said quietly, to the mirror, before the first sip.
    print(sentence)


if __name__ == "__main__":
    main()

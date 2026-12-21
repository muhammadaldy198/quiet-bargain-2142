"""Write the single entry line to /output/entry.txt."""

import os

LINE = (
    "Five more minutes, please — Dream Me just told my boss no at 6:47, "
    "and I need to see if I still have a job."
)


def main():
    # Pure standard library; deterministic single-line output.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

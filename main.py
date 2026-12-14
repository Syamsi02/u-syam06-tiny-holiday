"""Write the entry line to /output/entry.txt."""

import os

ENTRY = (
    "Almost Day: honour the thing you nearly did today by doing its smallest "
    "version - one text, one page, one lap around the block."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

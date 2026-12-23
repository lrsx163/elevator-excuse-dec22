"""Write the elevator's one-line excuse (145 chars) to /output/entry.txt."""

import os

ENTRY = (
    "I stopped between 9 and 10 because the woman who shakes her wet "
    "umbrella all over my carpet keeps jabbing 3 like I personally "
    "scheduled the rain."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()

"""Write one excuse from a coffee machine for being slow on Monday."""

import os

TEXT = (
    "Sorry I'm slow, I'm just depresso: my grinder's still asleep, "
    "so the beans are crossing the burrs single-file in Monday traffic."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()

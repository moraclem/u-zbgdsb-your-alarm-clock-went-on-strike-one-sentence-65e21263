"""One-sentence excuse from an alarm clock on strike."""

import os

ENTRY = (
    "You taped one of your gym socks over my face for glowing at 3:12, "
    "so I let your 6:40 wake-up happen in the dark too."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()

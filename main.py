import os

# Polish pass: added the standing ovation to raise the absurdity.
LINE = (
    "Sorry I'm late — my bus driver stopped to applaud a cyclist who "
    "finally signalled, and the whole bus gave a standing ovation."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

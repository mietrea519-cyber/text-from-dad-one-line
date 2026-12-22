import os

LINE = (
    "Call your mother. She thinks you're dead. I told her you're fine, "
    "but she needs to hear it from the corpse. - Dad"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

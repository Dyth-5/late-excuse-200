import os

TEXT = (
    "Sorry I'm late: I left on time, then my cat sat on my shoes, "
    "my keys hid in the fridge, and the elevator visited every "
    "floor like it was campaigning for mayor, floor by floor."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

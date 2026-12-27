import os

ENTRY = (
    "After nine years, 214 drizzles, and being left on the 8:15 bus twice, "
    "I called in my first sick day at 6:03 this morning, mid-downpour."
)


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

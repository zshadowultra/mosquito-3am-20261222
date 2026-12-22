import os

ENTRY = "3:07 a.m., behind your left ear — I bit your ankle so your slap would finish waking you for me."


def main():
    assert 1 <= len(ENTRY) <= 100, f"entry must be 1-100 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

import os

TEXT = "I put 'per my last email' in my out-of-office reply, so even my absence now sounds passive-aggressive."
LIMIT = 199


def main():
    text = TEXT.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert "\n" not in text, "the entry is a single sentence on one line"
    assert text.endswith("."), "the joke lands as one complete sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()

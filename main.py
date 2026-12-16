import os

ENTRY = "Sorry — I saw '9 AM tentative,' made coffee to think about it, and the thinking took until 9:07."


def validate(text):
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert "\n" not in text, "entry must be one line"


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()

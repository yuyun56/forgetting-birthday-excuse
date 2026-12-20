import os

TEXT = "I didn't forget your birthday; I was strategically letting everyone else go first so my gift could make a dramatic late entrance."


def main():
    assert len(TEXT) <= 200, "entry exceeds the 200-character limit"
    assert "\n" not in TEXT, "entry must be exactly one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()

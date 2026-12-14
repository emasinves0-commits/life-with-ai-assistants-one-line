import os

# One line, at most 140 characters, about daily life with an AI assistant.

LINE = (
    "My assistant summarised my wife's 'fine.' into four paragraphs "
    "and an $80 apology budget, then offered to apologise for me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

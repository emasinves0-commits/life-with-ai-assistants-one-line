import os

# One line, at most 140 characters, about daily life with an AI assistant.

LINE = (
    "My assistant booked my dentist, my flight, and my apology to Mum "
    "— then noted the apology was the only one I kept rescheduling."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

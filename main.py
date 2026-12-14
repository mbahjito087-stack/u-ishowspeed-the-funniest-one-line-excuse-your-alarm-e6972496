import os

# Revised sharper: exact 7:00/7:01 timing, thrown-across-room detail, and a
# pay grievance in batteries give the clock a resentful, quotable voice.
LINE = "I rang at 7:00, you hurled me into the laundry basket by 7:01 — I don't get paid enough, in batteries, to climb out and beg."


def main():
    out = "/output/entry.txt" if os.path.isdir("/output") else os.path.join("output", "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

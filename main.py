import os

LINE = '3 a.m., your left ankle by the bed: table for one, and you were delicious.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Why this line:
# Names the time, the place in the room and the bite spot as the brief asks, in a restaurant-review voice: table for one, and you were delicious.

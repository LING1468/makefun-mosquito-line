import os

# The mosquito that found you at 3 a.m.: one line, at most 100
# characters, naming the time, the place in the room and the
# bite spot, in a restaurant-review voice. 74 characters.
LINE = "3 a.m., your left ankle by the bed: table for one, and you were delicious."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

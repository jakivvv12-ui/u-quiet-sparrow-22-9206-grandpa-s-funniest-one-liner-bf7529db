import os

TEXT = (
    "Update: the glasses have been found. They were on my head, supervising "
    "the search. The fridge, however, remains at large."
)


def main():
    line = " ".join(TEXT.split())
    if not 1 <= len(line) <= 200:
        raise ValueError("entry text out of bounds")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

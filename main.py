import os

REVIEW = (
    "★★★★★ After 300 snoozes it stopped beeping and learned my mother's "
    "disappointed sigh for 6:30. Dressed by 6:31. Terrifying upgrade."
)


def main():
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(REVIEW) <= 140 and REVIEW.strip()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()

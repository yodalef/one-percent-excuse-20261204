# Entry for "The One Percent Excuse" — a make.fun one-liner.
import os

TEXT = "I spent my last 1% opening one final tab — I wanted to say goodbye to the other forty."
LIMIT = 200


def entry() -> str:
    text = TEXT.strip()
    assert text, "the excuse must not be empty"
    assert len(text) <= LIMIT, "the excuse is over the 200 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()

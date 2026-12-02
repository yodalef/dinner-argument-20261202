# Entry for "The Dinner Table Argument Line" — a make.fun one-liner.
import os

TEXT = "Ketchup on a steak is fine, and the chef's feelings are not a food group."
LIMIT = 180


def entry() -> str:
    text = TEXT.strip()
    assert text, "food opinion must not be empty"
    assert len(text) <= LIMIT, "food opinion is over the 180 character limit"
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

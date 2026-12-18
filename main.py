import os

ENTRY = (
    "Bug: Babysitter rang me mid-date to ask where Kevin was because my "
    "shared calendar said 'feed Kevin' and Kevin is my sourdough."
)


def write_entry():
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    target = os.path.join(os.environ.get("ENTRY_OUT", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_entry()

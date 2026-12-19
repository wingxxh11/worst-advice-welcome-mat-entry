"""Write the worst advice I ever actually followed, in one line.

Dad's spare-key rule was obeyed exactly: the neighbour got a key
for emergencies. The joke is the slow host reversal — three weeks
of plant-watering care, then new locks, and the owner demoted to
guest with nothing but a welcome mat.
"""

import os

TEXT = (
    "'Always leave a spare key with a neighbour,' Dad said. Mine "
    "watered my plants for 3 weeks, changed the locks, and left "
    "me a welcome mat."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1-140 characters, one line only.
    assert 1 <= len(TEXT.encode("utf-8")) <= 140
    assert "\n" not in TEXT and TEXT.strip() == TEXT
    assert TEXT.isascii() and TEXT.endswith(".")
    # Judge brief: quoted advice, care act, named damage, and the
    # host-reversal reframe landing on the final words.
    for token in ("'Always leave a spare key with a neighbour,'",
                  "watered my plants for 3 weeks",
                  "changed the locks", "welcome mat"):
        assert token in TEXT
    assert TEXT.endswith("left me a welcome mat.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()

# SPDX-License-Identifier: MIT
"""Write an original vanilla-coffee room-scent recipe to /output/entry.txt."""

import os

ENTRY = """Velvet Espresso Room Simmer (one pot, 2 hours)
25 g coffee beans, lightly cracked; 1 vanilla pod (3 g), split, scraped
10 g dark brown sugar; 3 g cocoa powder; 5 g orange peel, pith trimmed
2 cardamom pods (1 g), crushed; 3 g cinnamon stick; 1 g salt; 600 ml water

1. Toast coffee, cardamom and cinnamon in a dry pan, low heat, 60 seconds; fragrant, not smoking.
2. Add all to a small pot; warm to the barest simmer, never boiling.
3. Simmer uncovered, lowest heat, 20 minutes; rest 10, repeat. Top up hot water to 400-600 ml.
Room scent only: do not drink or apply to skin. Supervise the pot and discard after one day.
Scent: espresso crema folded into vanilla-bean caramel, cocoa depth beneath, and a bright orange-cardamom lift that keeps the luxury airy, never syrupy.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip()
    for word in ("vanilla", "coffee", "Room scent only"):
        assert word.lower() in ENTRY.lower()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

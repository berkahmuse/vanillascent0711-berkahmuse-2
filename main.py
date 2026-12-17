#!/usr/bin/env python3
"""Write the vanilla-coffee room scent recipe to /output/entry.txt."""

import os

ENTRY = """Velvet Vanilla-Coffee Simmer Pot (room only)
Need: 750 ml water; 25 g whole roasted coffee beans, lightly cracked; 1 vanilla pod (3 g), split, seeds scraped in; 2 strips orange peel (10 g, no pith); 1 cinnamon stick (3 g); 2 tsp dark brown sugar (10 g); 1 pinch salt (0.5 g).
1. Put all in a small heavy pot; stir once.
2. Bring to a boil, then lowest simmer, lid half off.
3. Simmer 45-60 minutes, topping up 150 ml hot water every 20 minutes so it never boils dry. Never leave unattended.
Refresh: chill leftovers, reuse once next day with 300 ml fresh water and 10 g cracked beans.
Scent: silky vanilla and toasted coffee in equal measure, neither louder, lifted by orange, rounded by cinnamon and caramelised sugar - a quiet hotel lounge, cosy, never cloying. Not for skin.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

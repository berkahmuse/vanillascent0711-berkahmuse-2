#!/usr/bin/env python3
"""Build and write the vanilla-coffee room scent recipe to /output/entry.txt.

The recipe is assembled from structured parts so quantities, steps and the
scent note can be checked before anything is written: the gate is 1-800
characters of UTF-8 text, room-only, with no flammable solvent.
"""

import os

TITLE = "Velvet Vanilla-Coffee Simmer Pot (room only)"

INGREDIENTS = [
    "750 ml water",
    "25 g whole roasted coffee beans, lightly cracked",
    "1 vanilla pod (3 g), split, seeds scraped in",
    "2 strips orange peel (10 g, no pith)",
    "1 cinnamon stick (3 g)",
    "2 tsp dark brown sugar (10 g)",
    "1 pinch salt (0.5 g)",
]

STEPS = [
    "Put all in a small heavy pot; stir once.",
    "Bring to a boil, then lowest simmer, lid half off.",
    "Simmer 45-60 minutes, topping up 150 ml hot water every 20 minutes "
    "so it never boils dry. Never leave unattended.",
]

REFRESH = (
    "Refresh: chill leftovers, reuse once next day with 300 ml fresh "
    "water and 10 g cracked beans."
)

SCENT = (
    "Scent: silky vanilla and toasted coffee in equal measure, neither "
    "louder, lifted by orange, rounded by cinnamon and caramelised sugar "
    "- a quiet hotel lounge, cosy, never cloying. Not for skin."
)

# Room-only safety: no flammable solvent may ever creep into the recipe.
BANNED = ("alcohol", "extract", "vodka", "ethanol", "isopropanol")


def build_entry() -> str:
    lines = [TITLE, "Need: " + "; ".join(INGREDIENTS) + "."]
    lines += [f"{i}. {step}" for i, step in enumerate(STEPS, start=1)]
    lines += [REFRESH, SCENT]
    return "\n".join(lines) + "\n"


def check(entry: str) -> None:
    assert 1 <= len(entry) <= 800, f"gate: {len(entry)} chars"
    assert entry.strip(), "gate: blank entry"
    lowered = entry.lower()
    for word in BANNED:
        assert word not in lowered, f"flammable solvent present: {word}"
    # Balance and safety statements must survive any future edit.
    assert "equal measure" in lowered
    assert "not for skin" in lowered
    assert "never leave unattended" in lowered


def main() -> None:
    entry = build_entry()
    check(entry)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()

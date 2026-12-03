"""make.fun entry: a complete one-pound banana cake recipe.

The program writes exactly one recipe to <output dir>/entry.txt and
nothing else. The recipe is a fixed string: deterministic by design, no
network, no randomness, no input read. The output directory is
$MAKEFUN_OUTPUT_DIR, falling back to /output (the grader's container).

The recipe: one pound each of flour, butter, sugar, eggs and very ripe
bananas, with mixing and baking steps, two variation ideas and three
fail-proof tips, written for a first-time baker.
"""

import os

TEXT = "One Pound Banana Cake: 1 lb (454 g) each of plain flour, soft butter, caster sugar, beaten eggs (about 9) and mashed very ripe bananas. Heat the oven to 170°C (325°F). Grease and line a 23 cm (9 in) round tin. Cream butter and sugar until pale and fluffy, beat in the eggs gradually, then fold in the bananas, flour, 2 tsp baking powder and a pinch of salt. Bake 60-70 minutes until golden, risen and a skewer comes out clean; cool 15 minutes in the tin. The crumb is dense, buttery and moist, the kitchen smells of caramelised banana, and every bite tastes of ripe banana. Variations: fold in 100 g dark chocolate chips and cinnamon for a choc-chip loaf; or swap 100 g flour for desiccated coconut, topped with toasted coconut. Tips: cream the butter and sugar until really pale, since trapped air lifts the cake evenly; use bananas black-spotted and soft, or the flavour stays faint; check at 60 minutes, as 10 more dries the crumb."


def write_entry(text: str, output_dir: str) -> str:
    """Write one entry text to <output_dir>/entry.txt; return the path."""
    if not text.strip():
        raise SystemExit("entry text must not be blank")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(TEXT, output_dir)


if __name__ == "__main__":
    main()

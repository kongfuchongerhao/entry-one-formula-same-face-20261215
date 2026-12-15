#!/usr/bin/env python3
"""Same Face Formula: emit a compact, reusable character-consistency recipe.

The idea is simple: freeze the identity, style, and lighting wording verbatim,
then vary only the scene, wardrobe, pose, and camera slots. Reusing the same
reference images and seed keeps one face recognizable across many pictures.
"""

import os
from pathlib import Path

RECIPE_LINES = (
    "SAME FACE FORMULA: locks verbatim, only slots change.",
    "FACE LOCK: [name, age/ethnicity, face shape, eye spacing/shape/color, brows, nose, mouth, skin+mark, hairline/hair]; identical face.",
    "STYLE+LIGHT LOCK: [medium, 3-color palette, texture, key dir/softness, rim, contrast, warm/cool].",
    "TEMPLATE: locks+[scene=cafe][wardrobe=black coat][pose=seated 3/4][camera=85mm f/2 4:5]; same refs (front+3/4), --cref [master] --cw 100/InstantID, fixed seed.",
    "MINA: 32 East Asian, oval face, wide-set almond brown eyes, straight brows/nose, full lips, smooth skin, mole under left eye, center-part black bob; 35mm film, teal/amber/cream, fine grain, soft key left, amber rim, low contrast, warm.",
    "SCENES (locks same): 1 rainy Tokyo alley, red trench, walking; 2 Lisbon cafe, white shirt, laughing; 3 night studio, black suit, arms crossed.",
    "CHECK (fail=regenerate): eyes/mole side/hairline=ref, no drift? hands 5 fingers? key left, rim amber? palette creep? grain real, no plastic skin? Outputs never become refs.",
)

MAX_CHARS = 1000


def build_recipe() -> str:
    """Join the seven recipe lines into the final entry text."""
    return "\n".join(RECIPE_LINES) + "\n"


def output_path() -> Path:
    """Resolve the entry file location from the environment, with a default."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    return Path(base).expanduser() / "entry.txt"


def main() -> None:
    recipe = build_recipe()
    total = len(recipe)
    if total > MAX_CHARS:
        raise ValueError(f"recipe is {total} characters, over the {MAX_CHARS} limit")

    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(recipe, encoding="utf-8")

    print(recipe, end="")
    print(f"[{total}/{MAX_CHARS} characters -> {destination}]")


if __name__ == "__main__":
    main()

"""One formula, same face: lock face+style+light, change only slots.

Writes the <=1000-char recipe to /output/entry.txt (program/v1 gate)
and echoes it to stdout for local checks.
"""
import os

LINES = [
    "SAME FACE FORMULA: locks verbatim, only slots change.",
    "FACE LOCK: [name, age/ethnicity, face shape, eye spacing/shape/color, "
    "brows, nose, mouth, skin+mark, hairline/hair]; identical face.",
    "STYLE+LIGHT LOCK: [medium, 3-color palette, texture, key dir/softness, "
    "rim, contrast, warm/cool].",
    "TEMPLATE: locks+[scene=cafe][wardrobe=black coat][pose=seated 3/4]"
    "[camera=85mm f/2 4:5]; same refs (front+3/4), --cref [master] "
    "--cw 100/InstantID, fixed seed.",
    "MINA: 32 East Asian, oval face, wide-set almond brown eyes, straight "
    "brows/nose, full lips, smooth skin, mole under left eye, center-part "
    "black bob; 35mm film, teal/amber/cream, fine grain, soft key left, "
    "amber rim, low contrast, warm.",
    "SCENES (locks same): 1 rainy Tokyo alley, red trench, walking; "
    "2 Lisbon cafe, white shirt, laughing; 3 night studio, black suit, "
    "arms crossed.",
    "CHECK (fail=regenerate): eyes/mole side/hairline=ref, no drift? "
    "hands 5 fingers? key left, rim amber? palette creep? grain real, "
    "no plastic skin? Outputs never become refs.",
]


def main() -> None:
    text = "\n".join(LINES)
    assert 1 <= len(text) <= 1000, len(text)
    for key in ("FACE LOCK", "STYLE+LIGHT LOCK", "TEMPLATE", "MINA",
                "SCENES", "CHECK"):
        assert key in text, key
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()

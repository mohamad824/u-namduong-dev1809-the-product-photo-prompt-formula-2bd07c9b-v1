"""Write a reusable studio product-photo prompt formula."""

from pathlib import Path

TEXT = """Swap only the brackets. Template: Studio e-commerce photo of [PRODUCT: colour/material/name] on [BACKGROUND: seamless matte white], [CAMERA ANGLE: 45-degree three-quarter], [LENS: 85mm, f/8], [LIGHTING: large softbox key left, weaker fill right], [SHADOW: soft contact], [STYLE: clean catalogue, true colour, razor-sharp detail, centred, no props, hands or text].
Example: Studio e-commerce photo of an open brass pocket compass, needle visible, on seamless matte warm grey, 45-degree three-quarter, 85mm, f/8, large softbox key left, weaker fill right, soft contact shadow, clean catalogue, true colour, razor-sharp detail, centred, no props, hands or text."""


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()

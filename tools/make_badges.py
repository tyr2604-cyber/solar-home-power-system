"""Write the README badges as local SVG files (no third-party badge service that can time out).

Usage: python tools/make_badges.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "assets" / "badges"

BLUE, GREEN, TEAL, AMBER = "#3776ab", "#1f883d", "#0f7f8f", "#b45309"

# file name -> (label, value, colour)
BADGES = {
    "python": ("python", "3.10 – 3.14", BLUE),
    "tests": ("tests", "41 unit, 11 browser", GREEN),
    "license": ("license", "MIT", TEAL),
    "installed": ("installed", "3 homes", AMBER),
    "tests.de": ("Tests", "41 Unit, 11 Browser", GREEN),
    "license.de": ("Lizenz", "MIT", TEAL),
    "installed.de": ("installiert", "3 Haushalte", AMBER),
}

# advance widths of the badge font (Verdana / DejaVu Sans, 11 px); anything else counts as 7 px
GROUPS = {"iljI": 3.1, "ft. ": 4.1, "r": 4.6, "mwM": 10.4}
WIDTHS = {char: width for chars, width in GROUPS.items() for char in chars}


def text_width(text: str) -> float:
    return sum(WIDTHS.get(char, 7.0) for char in text)


def badge(label: str, value: str, colour: str) -> str:
    label_text, value_text = text_width(label), text_width(value)
    label_box, value_box = round(label_text + 12), round(value_text + 12)
    total = label_box + value_box
    font = 'font-family="Verdana,DejaVu Sans,sans-serif" font-size="11" fill="#fff" text-anchor="middle"'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{total}" height="20" '
        f'role="img" aria-label="{label}: {value}">'
        f"<title>{label}: {value}</title>"
        f'<clipPath id="r"><rect width="{total}" height="20" rx="3"/></clipPath>'
        f'<g clip-path="url(#r)"><rect width="{label_box}" height="20" fill="#30363d"/>'
        f'<rect x="{label_box}" width="{value_box}" height="20" fill="{colour}"/></g>'
        f"<g {font}>"
        f'<text x="{label_box / 2}" y="14" textLength="{label_text:.0f}">{label}</text>'
        f'<text x="{label_box + value_box / 2}" y="14" textLength="{value_text:.0f}">{value}</text>'
        "</g></svg>\n"
    )


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, spec in BADGES.items():
        (OUT / f"{name}.svg").write_text(badge(*spec), encoding="utf-8")
    print(f"Wrote {len(BADGES)} badges to {OUT}")


if __name__ == "__main__":
    main()

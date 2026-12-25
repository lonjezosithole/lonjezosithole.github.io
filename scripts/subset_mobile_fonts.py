"""Rebuild mobile WOFF2 files from the bundled fonts (fonttools[woff])."""
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont


FONTS = Path(__file__).resolve().parents[1] / "static/fonts/source-sans-3"


def build(style):
    font = TTFont(FONTS / f"SourceSans3-{style}.ttf.woff2", recalcTimestamp=False)
    options = subset.Options()
    options.name_IDs = [0, 1, 2, 3, 4, 5, 6, 13, 14]
    selector = subset.Subsetter(options)
    # Latin, accents, Greek, punctuation, currency, arrows and math symbols.
    selector.populate(unicodes=[*range(0x400), *range(0x1E00, 0x2300)])
    selector.subset(font)
    # Derived fonts must not use the original reserved family name.
    names = {1: "Site Sans", 2: style, 3: f"SiteSans-{style}",
             4: f"Site Sans {style}", 6: f"SiteSans-{style}"}
    for record in font["name"].names:
        if record.nameID in names:
            record.string = names[record.nameID].encode(record.getEncoding())
    font.save(FONTS / f"SiteSans-{style}.woff2")


if __name__ == "__main__":
    for weight in ("Regular", "Semibold"):
        build(weight)

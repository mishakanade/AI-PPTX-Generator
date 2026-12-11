"""Developer tool: regenerate the icon masks in generator/render/icons/ from Lucide's SVG files.

The icons come from Lucide (https://lucide.dev, ISC license, see generator/render/icons/LICENSE).
Each chosen SVG is drawn once, here, as a grey-scale "mask": white where the icon's lines are,
black elsewhere. At run time the app colours a mask in the theme's accent colour (icons.py),
so that no SVG library is needed to make presentations and icons look the same in
PowerPoint, LibreOffice and the browser preview.

Needs: pip install cairosvg, and the lucide-static package, for example:
    npm pack lucide-static@0.555.0 && tar xzf lucide-static-0.555.0.tgz
Run:   python tools/build_icons.py path/to/package/icons
"""
import io
import json
import sys
from pathlib import Path

import cairosvg
from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "generator" / "render" / "icons"
SIZE = 192            # pixels; an icon on a slide is at most about 0.8 in, so this is sharp at 240 dpi

# The icons a presentation is likely to need, grouped only to keep this list readable.
ICONS = [
    # numbers, goals, growth
    "trending-up", "trending-down", "chart-line", "chart-column", "chart-pie", "chart-no-axes-combined",
    "target", "percent", "activity", "scale",
    # ideas, people, work
    "lightbulb", "rocket", "brain", "sparkles", "puzzle", "users", "users-round", "user", "handshake",
    "briefcase", "building-2", "factory", "house", "store", "landmark", "accessibility", "baby", "smile",
    # learning, science, health
    "school", "graduation-cap", "book-open", "microscope", "flask-conical", "dna", "telescope",
    "heart", "heart-pulse", "stethoscope", "pill", "hospital",
    # technology
    "cpu", "bot", "code", "database", "server", "cloud", "wifi", "smartphone", "monitor", "satellite",
    "battery-charging", "plug",
    # places and travel
    "globe", "earth", "orbit", "map-pin", "map", "compass", "route", "signpost", "plane", "car", "bus",
    "train-front", "bike", "ship", "truck", "footprints", "fuel",
    # nature and energy
    "leaf", "tree-pine", "sprout", "recycle", "sun", "zap", "droplet", "wind", "flame", "mountain",
    # safety, law, money
    "shield", "shield-check", "lock", "key", "eye", "gavel", "banknote", "coins", "wallet", "piggy-bank",
    "dollar-sign", "shopping-cart", "package", "box", "boxes", "gift",
    # time and results
    "calendar", "clock", "hourglass", "timer", "history", "flag", "trophy", "award", "medal", "star",
    "thumbs-up", "circle-check", "list-checks", "clipboard-list",
    # warnings and questions
    "circle-alert", "triangle-alert", "circle-x", "circle-help", "info", "search", "scan-search",
    # tools and process
    "settings", "wrench", "hammer", "ruler", "layers", "layout-grid", "workflow", "git-branch",
    "refresh-cw", "repeat", "link",
    # communication and media
    "message-circle", "mail", "phone", "megaphone", "newspaper", "bell", "camera", "image", "music",
    "film", "palette", "pen-tool", "file-text",
    # everyday life
    "utensils", "coffee", "shirt", "gamepad-2",
]


def mask(svg_text):
    """The icon as a grey-scale image: 255 on its lines, 0 elsewhere."""
    white = svg_text.replace("currentColor", "#ffffff")
    png = cairosvg.svg2png(bytestring=white.encode(), output_width=SIZE, output_height=SIZE)
    return Image.open(io.BytesIO(png)).getchannel("A")


def main(source):
    source = Path(source)
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.png"):
        old.unlink()
    for name in ICONS:
        mask((source / f"{name}.svg").read_text(encoding="utf-8")).save(OUT / f"{name}.png", optimize=True)
    (OUT / "icons.json").write_text(json.dumps(sorted(ICONS), indent=0), encoding="utf-8")
    size = sum(f.stat().st_size for f in OUT.glob("*.png"))
    print(f"wrote {len(ICONS)} icons to {OUT.relative_to(OUT.parents[2])} ({size // 1024} KB)")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "lucide-static/icons")

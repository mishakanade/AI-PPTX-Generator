"""Icons on slides: a small set of line icons, drawn in the colour of the slide's accent.

The icons are stored as grey-scale masks (made by tools/build_icons.py from Lucide's icons).
A layout asks for an icon by name and colour; it is placed on the slide as an ordinary
picture whose key is "icon:<name>:<colour>", and the builder turns that key into a coloured
PNG for the .pptx file and the preview.
"""
import base64
import json
import re
from functools import lru_cache
from io import BytesIO
from pathlib import Path

from PIL import Image

FOLDER = Path(__file__).parent / "icons"
ICON_NAMES = tuple(json.loads((FOLDER / "icons.json").read_text(encoding="utf-8")))
PREFIX = "icon:"


def icon_key(name, color):
    """The picture key for an icon in a colour: "icon:rocket:3559e0"."""
    return f"{PREFIX}{name}:{''.join(f'{c:02x}' for c in color)}"


def is_icon_key(key):
    return str(key).startswith(PREFIX)


def known_icon(name):
    """The icon's name as stored, or None for a name that is not in the set.

    Models write names in their own way ("Trending Up", "trending_up", "icon-rocket"), so
    the name is tidied before it is looked up.
    """
    if not isinstance(name, str):
        return None
    tidy = re.sub(r"[\s_]+", "-", name.strip().lower()).removeprefix("icon-").removeprefix("lucide-")
    return tidy if tidy in ICON_NAMES else None


@lru_cache(maxsize=512)
def icon_png(key):
    """The PNG file for an icon key: the icon's lines in its colour, everything else transparent."""
    name, hex_color = key.removeprefix(PREFIX).rsplit(":", 1)
    mask = Image.open(FOLDER / f"{name}.png").convert("L")
    color = tuple(int(hex_color[i:i + 2], 16) for i in (0, 2, 4))
    image = Image.new("RGBA", mask.size, color + (0,))
    image.putalpha(mask)
    buffer = BytesIO()
    image.save(buffer, "PNG", optimize=True)
    return buffer.getvalue()


def icon_data_url(key):
    """The same icon as a data: URL, for the browser preview."""
    return "data:image/png;base64," + base64.b64encode(icon_png(key)).decode()


def icon_keys(specs):
    """Every icon key used in these slide descriptions."""
    return {item.key for spec in specs for item in spec.items if is_icon_key(getattr(item, "key", ""))}

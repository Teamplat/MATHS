"""Graphics helpers: fonts, rich text / maths rendering, compositing, easing."""
import re, functools
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont
import matplotlib as mpl
mpl.use("Agg")
mpl.rcParams["mathtext.fontset"] = "cm"
from matplotlib.mathtext import MathTextParser
from matplotlib.font_manager import FontProperties

W, H, FPS = 1280, 720, 30
FONT_DIR = "/usr/share/fonts/opentype/inter/"
FONT_FILES = {"regular": "Inter-Regular.otf", "medium": "Inter-Medium.otf",
              "semi": "Inter-SemiBold.otf", "bold": "Inter-Bold.otf", "black": "Inter-ExtraBold.otf"}

COL = {  # accent colours (RGB)
    "c": (56, 214, 255),   # cyan
    "p": (255, 93, 160),   # pink
    "y": (255, 214, 64),   # yellow
    "g": (82, 232, 140),   # green
    "v": (176, 124, 255),  # purple
    "w": (240, 243, 250),  # white
    "r": (255, 110, 100),  # red
    "o": (255, 160, 70),   # orange
}
ACCENT_NAMES = {"cyan": "c", "pink": "p", "yellow": "y", "green": "g", "purple": "v"}
BG_TOP = (14, 17, 30)
BG_BOT = (7, 8, 15)
CARD = (24, 29, 48)
CARD_EDGE = (46, 54, 84)
TEXT = (236, 240, 250)
DIM = (140, 150, 178)


def rgb(k):
    return COL[k] if isinstance(k, str) and k in COL else k


# ---------------------------------------------------------------- easing
def ease_out(p):
    p = min(1.0, max(0.0, p))
    return 1 - (1 - p) ** 3


def ease_out_back(p, s=1.9):
    p = min(1.0, max(0.0, p))
    q = p - 1
    return 1 + (s + 1) * q ** 3 + s * q ** 2


def ease_io(p):
    p = min(1.0, max(0.0, p))
    return 3 * p * p - 2 * p ** 3


# ---------------------------------------------------------------- fonts
@functools.lru_cache(maxsize=None)
def pil_font(weight, size):
    return ImageFont.truetype(FONT_DIR + FONT_FILES[weight], int(size))


@functools.lru_cache(maxsize=None)
def mpl_prop(weight, size):
    return FontProperties(fname=FONT_DIR + FONT_FILES[weight], size=size)


_parser = MathTextParser("agg")

# ---------------------------------------------------------------- sanitising
def sanitize_math(s):
    s = s.replace(r"\dfrac", r"\frac").replace(r"\tfrac", r"\frac")
    s = re.sub(r"\\text\{([^{}]*)\}", lambda m: r"\mathrm{" + m.group(1).replace(" ", r"\ ") + "}", s)
    s = re.sub(r"\\mathbb\{([^{}]*)\}", r"\\mathrm{\1}", s)
    s = re.sub(r"\\(big|Big|bigg|Bigg)[lr]?(?![a-zA-Z])", "", s)
    s = s.replace(r"\!", "")
    s = s.replace(r"\displaystyle", "")
    return s


def _mask_to_rgba(mask, color, extra_alpha=1.0):
    h, w = mask.shape
    out = np.zeros((h, w, 4), np.uint8)
    out[..., 0], out[..., 1], out[..., 2] = color
    out[..., 3] = (mask.astype(np.float32) * extra_alpha).astype(np.uint8)
    return out


class Img:
    """RGBA image with baseline info."""
    __slots__ = ("a", "base")  # base = distance from top to baseline

    def __init__(self, a, base=None):
        self.a = a
        self.base = base if base is not None else a.shape[0]

    @property
    def w(self):
        return self.a.shape[1]

    @property
    def h(self):
        return self.a.shape[0]


class MathError(Exception):
    pass


@functools.lru_cache(maxsize=8192)
def math_img(s, size, color, weight="regular"):
    """Render a mathtext string (may contain $..$). Returns Img with baseline."""
    s = sanitize_math(s)
    try:
        r = _parser.parse(s, 72, mpl_prop(weight, size))
    except Exception as e:  # noqa
        raise MathError(f"mathtext failed for {s!r}: {str(e).strip().splitlines()[-1]}")
    mask = r.image
    # pad 2px
    pad = 2
    mask = np.pad(mask, ((pad, pad), (pad, pad)))
    asc = int(round(r.height - r.depth))
    return Img(_mask_to_rgba(mask, color), asc + pad)


@functools.lru_cache(maxsize=4096)
def text_img(s, size, color, weight="regular", spacing=0):
    """Plain text via PIL."""
    f = pil_font(weight, size)
    asc, desc = f.getmetrics()
    w = int(f.getlength(s) + spacing * len(s)) + 6
    h = asc + desc + 6
    mask = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(mask)
    if spacing:
        x = 3
        for ch in s:
            d.text((x, 3), ch, font=f, fill=255)
            x += f.getlength(ch) + spacing
    else:
        d.text((3, 3), s, font=f, fill=255)
    return Img(_mask_to_rgba(np.array(mask), color), asc + 3)


def rich_img(s, size, color, weight="regular"):
    """Text that may contain $maths$."""
    if "$" in s:
        return math_img(s, size, color, weight)
    return text_img(s, size, color, weight)


def measure_rich(s, size, weight="regular"):
    return rich_img(s, size, (255, 255, 255), weight).w


def wrap_rich(s, size, maxw, weight="regular"):
    """Greedy wrap, keeping $..$ spans atomic. Returns list of lines."""
    parts = []
    for i, seg in enumerate(re.split(r"(\$[^$]*\$)", s)):
        if i % 2 == 1:
            parts.append(seg)
        else:
            for w in re.split(r"(\s+)", seg):
                if w:
                    parts.append(w)
    # attach punctuation directly following a math span
    merged = []
    for p in parts:
        if merged and merged[-1].startswith("$") and p and not p.isspace() and p[0] in ",.;:)?!":
            merged[-1] += p
        elif merged and merged[-1].endswith("$") and p and not p.isspace() and p[0] in ",.;:)?!":
            merged[-1] += p
        else:
            merged.append(p)
    lines, cur = [], ""
    for p in merged:
        trial = cur + p
        if cur and measure_rich(trial.strip(), size, weight) > maxw and not p.isspace():
            lines.append(cur.strip())
            cur = p
        else:
            cur = trial
    if cur.strip():
        lines.append(cur.strip())
    return lines


# ---------------------------------------------------------------- markup lines
MARK = re.compile(r"\[\[(\w*)(?::(\w+))?\|(.*?)\]\]", re.S)
SPECIAL_NAMES = ("col", "mat", "tab", "cases")


def split_top(s, seps):
    """split on any char in seps at brace-depth 0"""
    out, cur, d = [], "", 0
    for ch in s:
        if ch == "{":
            d += 1
        elif ch == "}":
            d -= 1
        if d == 0 and ch in seps:
            out.append(cur); cur = ""
        else:
            cur += ch
    out.append(cur)
    return out


def find_specials(txt):
    """yield (start, end, name, content) for @name{...} with balanced braces"""
    i = 0
    res = []
    while True:
        j = txt.find("@", i)
        if j < 0:
            break
        name = None
        for n in SPECIAL_NAMES:
            if txt.startswith("@" + n + "{", j):
                name = n
                break
        if not name:
            i = j + 1
            continue
        k = j + len(name) + 2
        d = 1
        while k < len(txt) and d:
            if txt[k] == "{":
                d += 1
            elif txt[k] == "}":
                d -= 1
            k += 1
        res.append((j, k, name, txt[j + len(name) + 2:k - 1]))
        i = k
    return res


def parse_markup(s):
    """Split a maths line into tokens."""
    pieces = []
    pos = 0
    for m in MARK.finditer(s):
        if m.start() > pos:
            pieces.append((s[pos:m.start()], None, None))
        pieces.append((m.group(3), m.group(1) or None, m.group(2)))
        pos = m.end()
    if pos < len(s):
        pieces.append((s[pos:], None, None))
    toks = []
    for txt, col, tid in pieces:
        p2 = 0
        for (a, b, name, content) in find_specials(txt):
            if a > p2:
                toks.append(["math", txt[p2:a], col, tid])
            toks.append([name, content, col, tid])
            p2 = b
        if p2 < len(txt):
            toks.append(["math", txt[p2:], col, tid])
    out = []
    for kind, content, col, tid in toks:
        sb = content[:1].isspace() if content else False
        sa = content[-1:].isspace() if content else False
        c = content.strip()
        if kind == "math":
            while c.endswith("\\ "):
                c = c[:-2].rstrip(); sa = True
            while c.startswith("\\ "):
                c = c[2:].lstrip(); sb = True
        if kind == "math" and not c:
            if out:
                out[-1]["sa"] = True
            continue
        out.append(dict(kind=kind, c=c, col=col, id=tid, sb=sb, sa=sa))
    for i in range(len(out) - 1):
        out[i]["gap_after"] = out[i]["sa"] or out[i + 1]["sb"]
    if out:
        out[-1]["gap_after"] = False
    return out


def _paren(h, w, left, color, thick=3):
    """Draw tall bracket as RGBA mask image (h x w)."""
    S = 4
    im = Image.new("L", (w * S, h * S), 0)
    d = ImageDraw.Draw(im)
    if left:
        d.arc([w * S * 0.35, 0, w * S * 2.2, h * S - 1], 90, 270, fill=255, width=thick * S)
    else:
        d.arc([-w * S * 1.2, 0, w * S * 0.65, h * S - 1], 270, 90, fill=255, width=thick * S)
    im = im.resize((w, h), Image.LANCZOS)
    return _mask_to_rgba(np.array(im), color)


def _grid_cells(spec, size, color, kind):
    if kind == "col":
        rows = [[x] for x in split_top(spec, ",")]
    elif kind == "cases":
        rows = [split_top(r, "|") for r in split_top(spec, ";")]
    else:
        rows = [split_top(r, ",") for r in split_top(spec, ";")]
    cells = []
    for r in rows:
        row = []
        for e in r:
            e = e.strip()
            if e.startswith("T:"):
                row.append(rich_img(e[2:].strip(), int(size * 0.8), color))
            else:
                row.append(math_img("$" + e + "$", size, color))
        cells.append(row)
    return cells


def matrix_img(spec, size, color, kind="mat"):
    cells = _grid_cells(spec, size, color, kind)
    ncol = max(len(r) for r in cells)
    colw = [max(r[j].w for r in cells if j < len(r)) for j in range(ncol)]
    rowh = [max(c.h for c in r) for r in cells]
    if kind == "tab":
        px, py = int(size * 0.35), int(size * 0.18)
        tw = sum(colw) + 2 * px * ncol
        th = sum(rowh) + 2 * py * len(cells)
        out = np.zeros((th + 6, tw + 6, 4), np.uint8)
        y = 3
        for ri, (r, rh) in enumerate(zip(cells, rowh)):
            x = 3
            for j, c in enumerate(r):
                cw = colw[j] + 2 * px
                blend(out, c.a, x + (cw - c.w) // 2, y + (rh + 2 * py - c.h) // 2)
                x += cw
            y += rh + 2 * py
        col = tuple(color) + (200,)
        x = 3
        for j in range(ncol + 1):
            cv2.line(out, (x, 3), (x, th + 3), col, 2)
            if j < ncol:
                x += colw[j] + 2 * px
        y = 3
        for i in range(len(cells) + 1):
            cv2.line(out, (3, y), (tw + 3, y), col, 2)
            if i < len(cells):
                y += rowh[i] + 2 * py
        return Img(out, out.shape[0] // 2 + int(size * 0.3))
    gapx = int(size * (0.5 if kind == "cases" else 0.7))
    gapy = int(size * 0.18)
    tw = sum(colw) + gapx * (ncol - 1)
    th = sum(rowh) + gapy * (len(cells) - 1)
    pw = int(size * 0.35)
    out = np.zeros((th + 8, tw + 2 * pw + 8, 4), np.uint8)
    y = 4
    ox0 = 4 + pw
    for r, cr in zip(cells, rowh):
        x = ox0
        for j, c in enumerate(r):
            blend(out, c.a, x + (0 if kind == "cases" else (colw[j] - c.w) // 2), y + (cr - c.h) // 2)
            x += colw[j] + gapx
        y += cr + gapy
    if kind == "cases":
        blend(out, _brace(th + 8, pw + 2, color), 0, 0)
    else:
        blend(out, _paren(th + 8, pw + 2, True, color), 0, 0)
        blend(out, _paren(th + 8, pw + 2, False, color), out.shape[1] - pw - 2, 0)
    return Img(out, out.shape[0] // 2 + int(size * 0.3))


def _brace(h, w, color):
    S = 4
    im = Image.new("L", (w * S, h * S), 0)
    d = ImageDraw.Draw(im)
    t = 3 * S
    mid = h * S // 2
    xr, xl = int(w * S * 0.8), int(w * S * 0.2)
    d.arc([xl, 0, xr, h * S // 2 - 2], 270, 360, fill=255, width=t) if False else None
    # simple brace: top arc, vertical, middle cusp, vertical, bottom arc
    d.line([(xr, 0), (xr - w * S * 0.25, w * S * 0.25), (xr - w * S * 0.25, mid - w * S * 0.25), (xl, mid),
            (xr - w * S * 0.25, mid + w * S * 0.25), (xr - w * S * 0.25, h * S - w * S * 0.25), (xr, h * S)],
           fill=255, width=t, joint="curve")
    im = im.resize((w, h), Image.LANCZOS)
    return _mask_to_rgba(np.array(im), color)


def blend(dst, src, x, y):
    """Alpha-over src RGBA onto dst RGBA at (x,y) with clipping (dst is RGBA)."""
    h, w = src.shape[:2]
    x0, y0 = max(x, 0), max(y, 0)
    x1, y1 = min(x + w, dst.shape[1]), min(y + h, dst.shape[0])
    if x1 <= x0 or y1 <= y0:
        return
    s = src[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32)
    d = dst[y0:y1, x0:x1].astype(np.float32)
    sa = s[..., 3:4] / 255.0
    da = d[..., 3:4] / 255.0
    oa = sa + da * (1 - sa)
    oc = (s[..., :3] * sa + d[..., :3] * da * (1 - sa)) / np.maximum(oa, 1e-6)
    d[..., :3] = oc
    d[..., 3:4] = oa * 255
    dst[y0:y1, x0:x1] = d.astype(np.uint8)


class Line:
    """A laid-out line of maths with named token boxes."""

    def __init__(self, img, boxes):
        self.img = img
        self.boxes = boxes  # id -> (x0, y0, x1, y1) within img


def math_line(s, size=42, color=TEXT, weight="regular"):
    toks = parse_markup(s)
    if not toks:
        return Line(Img(np.zeros((4, 4, 4), np.uint8)), {})
    if any(r"\frac" in t["c"] or r"\dfrac" in t["c"] or "\\sum" in t["c"] or "\\int" in t["c"] for t in toks):
        size = int(size * 1.28)
    imgs = []
    for t in toks:
        col = rgb(t["col"]) if t["col"] else color
        if t["kind"] == "math":
            c = t["c"]
            if c.startswith("T:"):
                im = rich_img(c[2:].strip(), size, col, weight)
            else:
                im = math_img("$" + c + "$", size, col, weight)
        else:
            im = matrix_img(t["c"], size, col, t["kind"])
        imgs.append(im)
    asc = max(i.base for i in imgs)
    desc = max(i.h - i.base for i in imgs)
    gap_sp = int(size * 0.32)
    gap_t = 1
    x = 0
    pos = []
    for t, im in zip(toks, imgs):
        pos.append(x)
        x += im.w - 4
        x += gap_sp if t.get("gap_after") else gap_t
    tw = x + 6
    out = np.zeros((asc + desc, tw, 4), np.uint8)
    boxes = {}
    for t, im, px in zip(toks, imgs, pos):
        py = asc - im.base
        blend(out, im.a, px, py)
        if t["id"]:
            b = (px + 2, py + 2, px + im.w - 2, py + im.h - 2)
            if t["id"] in boxes:
                o = boxes[t["id"]]
                b = (min(o[0], b[0]), min(o[1], b[1]), max(o[2], b[2]), max(o[3], b[3]))
            boxes[t["id"]] = b
    return Line(Img(out, asc), boxes)


# ---------------------------------------------------------------- frame ops
def paste(frame, rgba, x, y, alpha=1.0):
    """Alpha composite RGBA (uint8) onto RGB frame in place, with clipping."""
    h, w = rgba.shape[:2]
    x, y = int(x), int(y)
    x0, y0 = max(x, 0), max(y, 0)
    x1, y1 = min(x + w, frame.shape[1]), min(y + h, frame.shape[0])
    if x1 <= x0 or y1 <= y0 or alpha <= 0:
        return
    s = rgba[y0 - y:y1 - y, x0 - x:x1 - x]
    a = s[..., 3:4].astype(np.uint16) * int(alpha * 256) >> 8
    d = frame[y0:y1, x0:x1].astype(np.uint16)
    frame[y0:y1, x0:x1] = ((s[..., :3].astype(np.uint16) * a + d * (255 - a)) // 255).astype(np.uint8)


def scale_rgba(rgba, s):
    if abs(s - 1) < 1e-3:
        return rgba
    h, w = rgba.shape[:2]
    nw, nh = max(1, int(w * s)), max(1, int(h * s))
    pm = rgba.astype(np.float32)
    pm[..., :3] *= pm[..., 3:4] / 255.0
    r = cv2.resize(pm, (nw, nh), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
    a = r[..., 3:4]
    r[..., :3] = np.where(a > 0, r[..., :3] * 255.0 / np.maximum(a, 1e-6), 0)
    return np.clip(r, 0, 255).astype(np.uint8)


def rounded_card(w, h, fill=CARD, edge=CARD_EDGE, radius=18, edge_w=2, fill_alpha=235, glow=None):
    """RGBA card drawn on its own layer (avoids the solid white alpha bug)."""
    S = 2
    pad = 14 if glow else 0
    lay = Image.new("RGBA", ((w + 2 * pad) * S, (h + 2 * pad) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if glow:
        g = Image.new("RGBA", lay.size, (0, 0, 0, 0))
        gd = ImageDraw.Draw(g)
        gd.rounded_rectangle([pad * S - 2, pad * S - 2, (pad + w) * S + 2, (pad + h) * S + 2],
                             radius * S, outline=glow + (150,), width=8 * S)
        g = g.filter(__import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(7 * S))
        lay = Image.alpha_composite(lay, g)
        d = ImageDraw.Draw(lay)
    card = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([pad * S, pad * S, (pad + w) * S - 1, (pad + h) * S - 1], radius * S,
                         fill=fill + (fill_alpha,), outline=edge + (255,), width=edge_w * S)
    lay = Image.alpha_composite(lay, card)
    lay = lay.resize((lay.size[0] // S, lay.size[1] // S), Image.LANCZOS)
    return np.array(lay), pad


def make_background(seed=1):
    ys = np.linspace(0, 1, H)[:, None, None]
    top, bot = np.array(BG_TOP, np.float32), np.array(BG_BOT, np.float32)
    g = top * (1 - ys) + bot * ys
    g = np.repeat(g, W, axis=1)
    xs = np.linspace(-1, 1, W)[None, :, None]
    ysx = np.linspace(-1, 1, H)[:, None, None]
    vig = 1 - 0.18 * (xs ** 2 + ysx ** 2)
    g = g * vig
    rng = np.random.default_rng(seed)
    g += rng.normal(0, 0.9, (H, W, 1))  # grain
    return np.clip(g, 0, 255).astype(np.uint8)


def draw_chip(text, fg, bg, size=20, padx=14, pady=7, weight="bold", spacing=1):
    t = text_img(text, size, fg, weight, spacing)
    w, h = t.w + padx * 2 - 6, t.h + pady * 2 - 6
    lay = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([0, 0, w * 2 - 1, h * 2 - 1], h, fill=bg + (255,))
    lay = lay.resize((w, h), Image.LANCZOS)
    a = np.array(lay)
    blend(a, t.a, padx - 3, pady - 3)
    return a

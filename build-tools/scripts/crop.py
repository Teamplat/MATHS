"""Render question / markscheme regions to trimmed, stitched PNG images."""
import fitz, numpy as np, io, warnings
from PIL import Image
warnings.filterwarnings('ignore')
REPO = '/home/user/MATHS/'
_docs = {}


def doc(path):
    if path not in _docs:
        _docs[path] = fitz.open(path if path.startswith('/') else REPO + path)
    return _docs[path]


def render_region(path, page, x0, y0, x1, y1, dpi=220):
    p = doc(path)[page]
    clip = fitz.Rect(x0, y0, x1, y1) & p.rect
    pix = p.get_pixmap(dpi=dpi, clip=clip, alpha=False)
    return Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGB')


def trim(img, pad=12, thresh=245):
    a = np.asarray(img.convert('L'))
    mask = a < thresh
    rows = np.where(mask.any(1))[0]
    cols = np.where(mask.any(0))[0]
    if len(rows) == 0:
        return None
    r0, r1 = max(0, rows[0] - pad), min(a.shape[0], rows[-1] + pad)
    return img.crop((0, r0, img.width, r1))


def stitch(imgs, gap=18):
    imgs = [i for i in imgs if i is not None]
    if not imgs:
        return None
    W = max(i.width for i in imgs)
    H = sum(i.height for i in imgs) + gap * (len(imgs) - 1)
    out = Image.new('RGB', (W, H), 'white')
    y = 0
    for i in imgs:
        out.paste(i, (0, y)); y += i.height + gap
    return out


def question_image(path, q, dpi=220):
    parts = [trim(render_region(path, pg, q['xl'], y0, q['xr'], y1, dpi)) for pg, y0, y1 in q['segs']]
    return stitch(parts)


RVCACHE = '/tmp/claude-0/-home-user-MATHS/c74cec73-a361-5bf9-b107-03993ef57cb9/scratchpad/rvcache'


_BCACHE = {}


def _borders(name, pg, im):
    k = (name, pg)
    if k not in _BCACHE:
        g = np.asarray(im.convert('L')) < 140
        W = g.shape[1]
        frac = g.mean(0)
        l = int(np.argmax(frac[:int(0.12 * W)]))
        r0 = int(0.80 * W); r = r0 + int(np.argmax(frac[r0:]))
        if frac[r] < 0.15: r = W + 30
        if frac[l] < 0.15: l = int(0.057 * W)
        _BCACHE[k] = (l, r)
    return _BCACHE[k]


def rv_question_image(q, scale=1.0):
    parts = []
    for k, (pg, y0, y1) in enumerate(q['segs']):
        im = Image.open(f"{RVCACHE}/{q['file']}_{pg:03d}.png").convert('RGB')
        W = im.width
        lb, rb = _borders(q['file'], pg, im)
        full = np.array(im)
        full[y0:y1, :lb + 16] = 255          # left border + rounded-corner remnants
        full[y0:y1, rb - 22:] = 255          # right border + rounded-corner remnants
        im = Image.fromarray(full).crop((int(0.062 * W), y0, int(0.995 * W), y1))
        a = np.array(im)
        g = a.mean(2)
        # remove box border verticals: columns dark over most of the height
        if a.shape[0] > 40:
            col_dark = (g < 140).mean(0)
            for c in np.where(col_dark > 0.85)[0]:
                a[:, max(0, c - 2):c + 3] = 255
        if k == 0:  # header band: Markscheme button + difficulty bar on the right, after a wide blank gap
            band = (a[:160].mean(2) < 200).any(0)
            x = int(0.55 * W) - int(0.062 * W); run = 0
            while x < band.shape[0]:
                run = run + 1 if not band[x] else 0
                if run >= 45:
                    a[:160, x - 44:] = 255
                    break
                x += 1
        im = Image.fromarray(a)
        t = trim(im)
        if t is None:
            continue
        gg = np.asarray(t.convert('L'))
        cols = np.where((gg < 245).any(0))[0]
        t = t.crop((0, 0, min(t.width, cols[-1] + 14), t.height)) if len(cols) else t
        parts.append(t)
    out = stitch(parts)
    if out is not None and scale != 1.0:
        out = out.resize((int(out.width * scale), int(out.height * scale)), Image.LANCZOS)
    return out

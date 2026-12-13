"""Frame renderer: turns a segment's beats into video frames (piped to ffmpeg)."""
import os, subprocess, math
import numpy as np
import cv2
from PIL import Image, ImageDraw
from .gfx import *  # noqa
from .diagram import stage_dur

LX, LW = 40, 700          # left column
RX, RW = 768, 480         # right column
QX, QY, QW = 32, 62, 1216
BOTTOM = H - 24
KIND = {  # why box styles
    "why": ("WHY", "y"), "trap": ("TRAP", "r"), "gdc": ("GDC", "c"), "tip": ("TIP", "g"),
}


class Anim:
    def __init__(self, t0, dur, fn, persist=True):
        self.t0, self.dur, self.fn, self.persist = t0, dur, fn, persist


def lerp_rect(frame, a, b, p, rect):
    x0, y0, x1, y1 = rect
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(W, x1), min(H, y1)
    if p <= 0:
        frame[y0:y1, x0:x1] = a[y0:y1, x0:x1]
    elif p >= 1:
        frame[y0:y1, x0:x1] = b[y0:y1, x0:x1]
    else:
        frame[y0:y1, x0:x1] = (a[y0:y1, x0:x1].astype(np.float32) * (1 - p) + b[y0:y1, x0:x1].astype(np.float32) * p).astype(np.uint8)


def wrap_lines(text, size, maxw, weight="regular", color=TEXT):
    return [rich_img(l, size, color, weight) for l in wrap_rich(text, size, maxw, weight)]


def stack(imgs, gap=6):
    if not imgs:
        return np.zeros((2, 2, 4), np.uint8)
    w = max(i.w for i in imgs)
    h = sum(i.h for i in imgs) + gap * (len(imgs) - 1)
    out = np.zeros((h, w, 4), np.uint8)
    y = 0
    for i in imgs:
        blend(out, i.a, 0, y)
        y += i.h + gap
    return out


class Segment:
    def __init__(self, seg, bg, total_frames, frame0, warn, sim=False):
        self.seg, self.bg, self.total, self.f0, self.warn, self.sim = seg, bg, total_frames, frame0, warn, sim
        self.S = dict(mode="blank", accent="c")
        self.gf = frame0
        self.proc = None
        self.diag_cache = {}
        self.contact = []

    # ------------------------------------------------------------ small drawing helpers
    def w(self, msg):
        self.warn.append(f"[{self.seg['name']}] {msg}")

    def acc(self):
        return rgb(self.S["accent"])

    def header_chip(self, q):
        label = f"Q{q['num']}  ·  {'CALC' if q['calc'] else 'NO CALC'}"
        return draw_chip(label, (10, 12, 20), rgb(q["accent"]), size=19)

    # ------------------------------------------------------------ question card
    def make_qcard(self, q):
        acc = rgb(q["accent"])
        maxw = QW - 60
        for fs in (30, 27, 25, 23):
            rows, y = [], 14
            for item in q["q_lines"]:
                if isinstance(item, str):
                    imgs = wrap_lines(item, fs, maxw)
                    for im in imgs:
                        rows.append((None, im.a, 24, y)); y += im.h + 3
                    y += 5
                else:
                    part, text = item[0], item[1]
                    marks = item[2] if len(item) > 2 else None
                    badge = text_img(f"({part})", fs, acc, "bold")
                    imgs = wrap_lines(text, fs, maxw - 130)
                    y0 = y
                    rows.append((part, badge.a, 24, y))
                    for im in imgs:
                        rows.append((part, im.a, 92, y)); y += im.h + 3
                    if marks:
                        m = text_img(f"[{marks}]", fs - 4, DIM, "medium")
                        rows.append((part, m.a, QW - 24 - m.w, y0))
                    y += 5
            h = y + 8
            if h <= 236:
                break
        if h > 262:
            self.w(f"question card tall ({h}px): shorten the question text or merge lines")
        bg, pad = rounded_card(QW, h, edge=CARD_EDGE)
        return dict(bg=bg, rows=rows, h=h, focus=None)

    def draw_qcard(self, frame, qc, y=QY, row_alpha=None, alpha=1.0, bg_alpha=None):
        paste(frame, qc["bg"], QX, y, alpha if bg_alpha is None else bg_alpha)
        acc = rgb(self.S["accent"])
        foc = qc["focus"]
        for i, (part, rgba, rx, ry) in enumerate(qc["rows"]):
            a = alpha
            if foc is not None and part is not None and part != foc:
                a *= 0.38
            if row_alpha is not None:
                a *= row_alpha[i]
            paste(frame, rgba, QX + rx, y + ry, a)
        if foc is not None:
            for (part, rgba, rx, ry) in qc["rows"]:
                if part == foc and rx == 24:
                    cv2.rectangle(frame, (QX + 8, y + ry + 2), (QX + 12, y + ry + rgba.shape[0] - 4), acc, -1)

    def work_top(self):
        return QY + self.S["qc"]["h"] + 14

    # ------------------------------------------------------------ steps
    def make_step(self, lines, kind="step", accent=None):
        accent = rgb(accent or self.S["accent"])
        imgs, boxes = [], {}
        maxw = LW - 54
        y = 0
        for ln in lines:
            if ln.startswith("T:"):
                im = rich_img(ln[2:].strip(), 28, (205, 214, 236), "regular")
                if im.w > maxw:
                    lines2 = wrap_lines(ln[2:].strip(), 28, maxw, color=(205, 214, 236))
                    im = Img(stack(lines2, 2))
                imgs.append((im.a, {}))
            else:
                L = math_line(ln, 46)
                a, bx = L.img.a, L.boxes
                if a.shape[1] > maxw:
                    s = maxw / a.shape[1]
                    if s < 0.72:
                        self.w(f"step line too wide ({a.shape[1]}px): {ln[:50]}")
                    a = scale_rgba(a, s)
                    bx = {k: tuple(int(v * s) for v in b) for k, b in bx.items()}
                imgs.append((a, bx))
        pad, gap = 12, 8
        h = sum(a.shape[0] for a, _ in imgs) + gap * (len(imgs) - 1) + 2 * pad
        card, cp = rounded_card(LW, h, fill=CARD, edge=CARD_EDGE, radius=14, fill_alpha=215)
        y = pad
        for a, bx in imgs:
            blend(card, a, 28, y)
            for k, b in bx.items():
                boxes[k] = (b[0] + 28, b[1] + y, b[2] + 28, b[3] + y)
            y += a.shape[0] + gap
        cv2.rectangle(card, (0, 10), (4, h - 10), accent, -1)
        return dict(rgba=card, w=LW, h=h, boxes=boxes, fx=[], kind=kind, x=LX, y=0, accent=accent)

    def make_plan_strip(self, text):
        acc = rgb(self.S["accent"])
        lines = wrap_lines(text, 28, LW - 60, "medium", (240, 243, 250))
        body = stack(lines, 3)
        chip = draw_chip("GAME PLAN", (10, 12, 20), acc, size=15, padx=10, pady=5)
        h = body.shape[0] + chip.shape[0] + 30
        card, _ = rounded_card(LW, h, fill=(20, 26, 44), edge=acc, radius=14, fill_alpha=235, edge_w=2)
        blend(card, chip, 16, 10)
        blend(card, body, 20, chip.shape[0] + 16)
        return dict(rgba=card, w=LW, h=h, boxes={}, fx=[], kind="plan", x=LX, y=0, accent=acc)

    def make_answer(self, part, lines):
        g = rgb("g")
        ls, y = [], 0
        for ln in lines:
            if ln.startswith("T:"):
                ls.append(rich_img(ln[2:].strip(), 32, (230, 255, 240), "semi").a)
            else:
                L = math_line(ln, 46, (235, 255, 242))
                a = L.img.a
                if a.shape[1] > LW - 200:
                    a = scale_rgba(a, (LW - 200) / a.shape[1])
                ls.append(a)
        body_h = sum(a.shape[0] for a in ls) + 8 * (len(ls) - 1)
        h = body_h + 26
        h = max(h, 74)
        card, _ = rounded_card(LW, h, fill=(14, 52, 34), edge=g, radius=16, edge_w=3, fill_alpha=240, glow=g)
        pad = 14
        chip = draw_chip("ANSWER" + (f"  ({part})" if part else ""), (8, 24, 14), g, size=16, padx=10, pady=5)
        # chip left, body right of it
        inner = np.zeros((h, LW, 4), np.uint8)
        blend(inner, chip, 18, (h - chip.shape[0]) // 2)
        y = (h - body_h) // 2
        for a in ls:
            blend(inner, a, 170, y)
            y += a.shape[0] + 8
        full = np.zeros((h + 2 * pad, LW + 2 * pad, 4), np.uint8)
        blend(full, card, 0, 0)
        blend(full, inner, pad, pad)
        return dict(rgba=full, w=LW, h=h, boxes={}, fx=[], kind="ans", x=LX - pad, y=0, accent=g, pad=pad, hh=h)

    def place_step(self, st):
        y = self.S["col_y"]
        st["y"] = y
        adv = (st["hh"] if st["kind"] == "ans" else st["h"]) + 12
        if st["kind"] == "ans":
            st["y"] = y - st["pad"]
        self.S["col_y"] = y + adv

    def fits(self, st):
        h = st["hh"] if st["kind"] == "ans" else st["h"]
        return self.S["col_y"] + h <= BOTTOM

    def draw_step(self, frame, st, dx=0, alpha=1.0, scale=1.0):
        rg = st["rgba"]
        x, y = st["x"] + dx, st["y"]
        if scale != 1.0:
            sc = scale_rgba(rg, scale)
            x += (rg.shape[1] - sc.shape[1]) // 2
            y += (rg.shape[0] - sc.shape[0]) // 2
            rg = sc
        paste(frame, rg, x, y, alpha)

    def fx_layer(self, st, fxs):
        """fxs: list of (kind, id, p). returns RGBA overlay same size as st rgba"""
        h, w = st["rgba"].shape[:2]
        S2 = 2
        lay = Image.new("RGBA", (w * S2, h * S2), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        off = st.get("pad", 0)
        for kind, tid, p in fxs:
            if tid not in st["boxes"]:
                continue
            x0, y0, x1, y1 = [(v + (off if i % 2 == 0 else off)) * S2 for i, v in enumerate(st["boxes"][tid])]
            pe = ease_out(p)
            if kind == "hl":
                col = rgb("y")
                d.rounded_rectangle([x0 - 8 * S2, y0 - 4 * S2, x1 + 8 * S2, y1 + 4 * S2], 8 * S2,
                                    fill=col + (int(46 * pe),), outline=col + (int(120 * pe),), width=S2)
                d.rectangle([x0 - 6 * S2, y1 + 2 * S2, x0 - 6 * S2 + (x1 - x0 + 12 * S2) * pe, y1 + 6 * S2], fill=col + (255,))
            else:
                col = rgb("r")
                ym = (y0 + y1) // 2
                d.line([x0 - 6 * S2, ym + 6 * S2, x0 - 6 * S2 + (x1 - x0 + 12 * S2) * pe, ym - 6 * S2 - (0 if pe < 1 else 0)],
                       fill=col + (255,), width=5 * S2)
        lay = lay.resize((w, h), Image.LANCZOS)
        return np.array(lay)

    # ------------------------------------------------------------ why box
    def make_why(self, text, kind):
        title, ck = KIND[kind]
        col = rgb(ck)
        chip = draw_chip(title, (12, 12, 18), col, size=16, padx=11, pady=5)
        for fs in (27, 24, 22):
            lines = wrap_lines(text, fs, RW - 50, "regular", (245, 245, 235))
            body = stack(lines, 4)
            h = body.shape[0] + chip.shape[0] + 34
            if h <= 205:
                break
        if h > 215:
            self.w(f"why box tall ({h}px): {text[:40]}")
        card, pad = rounded_card(RW, h, fill=(30, 28, 22) if kind != "trap" else (40, 24, 24), edge=col, radius=16,
                                 edge_w=2, fill_alpha=242, glow=col)
        blend(card, chip, pad + 16, pad + 10)
        blend(card, body, pad + 18, pad + chip.shape[0] + 18)
        return dict(rgba=card, w=RW, h=h, pad=pad, col=col, kind=kind)

    def diag_rect(self):
        top = self.work_top()
        why_reserve = 190
        h = min(300, BOTTOM - top - why_reserve - 12)
        return RX, top, RW, max(h, 160)

    def why_pos(self, why):
        top = self.work_top()
        if self.S.get("diag_def") is not None:
            y = BOTTOM - why["h"]
        else:
            y = top + 4
        return RX - why["pad"], y - why["pad"]

    def draw_arrow(self, frame, ar, p=1.0, alpha=0.8):
        if not ar or p <= 0:
            return
        (x0, y0), (x1, y1), col = ar
        xe, ye = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
        ov = frame.copy()
        cv2.line(ov, (int(x0), int(y0)), (int(xe), int(ye)), col, 3, cv2.LINE_AA)
        if p > 0.95:
            ang = math.atan2(y1 - y0, x1 - x0)
            for s in (+0.5, -0.5):
                cv2.line(ov, (int(x1), int(y1)), (int(x1 - 14 * math.cos(ang + s)), int(y1 - 14 * math.sin(ang + s))), col, 3, cv2.LINE_AA)
        cv2.addWeighted(ov, alpha, frame, 1 - alpha, 0, frame)

    # ------------------------------------------------------------ scene drawing
    def draw_hook(self, frame, hk, p_t=1.0, p_l=1.0, p_s=1.0):
        acc = rgb(hk["accent"])
        # big faint number
        num = hk.get("num")
        if num:
            im = text_img(num, 340, tuple(int(a * 0.22) + 8 for a in acc), "black")
            paste(frame, im.a, W - im.w - 20, 120, 0.55 * ease_out(p_t))
        chip = draw_chip("IB MATHS AA HL  ·  " + hk["chip"], (10, 12, 20), acc, size=18)
        paste(frame, chip, 60, 56, ease_out(p_t))
        lines = wrap_lines(hk["title"], 80, 1000, "black", TEXT)
        body = stack(lines, 6)
        y = 190 + int((1 - ease_out(p_t)) * 40)
        paste(frame, body, 60, y, ease_out(p_t))
        by = 190 + body.shape[0] + 18
        cv2.rectangle(frame, (62, by), (62 + int(360 * ease_out(p_l)), by + 7), acc, -1)
        sub = stack(wrap_lines(hk["sub"], 34, 980, "regular", (200, 208, 230)), 6)
        paste(frame, sub, 60, by + 32 + int((1 - ease_out(p_s)) * 18), ease_out(p_s))

    def card_layout(self, card):
        plan = card["style"] == "plan"
        ys, y = [], (240 if plan else 262)
        for r in card["rows"]:
            ys.append(y)
            y += r["h"] + (12 if plan else 22)
        if y > BOTTOM + 14:
            self.w(f"card '{card['title'][:25]}' overflows ({y}px)")
        return ys

    def make_row(self, text, accent, idx, style):
        acc = rgb(accent)
        if text.startswith("M:"):
            L = math_line(text[2:].strip(), 54)
            a = L.img.a
            if a.shape[1] > 1040:
                a = scale_rgba(a, 1040 / a.shape[1])
            bg, pad = rounded_card(a.shape[1] + 48, a.shape[0] + 26, fill=(26, 32, 54), edge=acc, radius=16, glow=acc)
            blend(bg, a, pad + 24, pad + 13)
            return dict(img=bg, h=bg.shape[0] - 2 * pad, x=170 - pad, kind="m", idx=idx, pad=pad)
        im = stack(wrap_lines(text, 36 if style == "plan" else 40, 980, "regular", TEXT), 4)
        h = max(im.shape[0], 50)
        return dict(img=im, h=h, x=170, kind="t", idx=idx, pad=0)

    def draw_row(self, frame, card, i, ys, p=1.0):
        r = card["rows"][i]
        acc = rgb(card["accent"])
        pe = ease_out(p)
        dx = int((1 - pe) * -70)
        y = ys[i]
        cx, cy = 118 + dx, y + 25
        if card["style"] == "core" and r["kind"] == "t" and False:
            pass
        ov = frame
        # badge
        badge = draw_chip(str(i + 1), (10, 12, 20), acc, size=24, padx=15, pady=7) if card["style"] == "plan" else None
        if badge is not None:
            paste(frame, badge, 70 + dx, y + 2, pe)
        else:
            cv2.circle(frame, (92 + dx, y + 26), 7, acc, -1, cv2.LINE_AA) if pe > 0.99 else paste(
                frame, self._dot(acc), 80 + dx, y + 14, pe)
        paste(frame, r["img"], r["x"] + dx - r["pad"] * 0 , y - r["pad"] + (0), pe)

    def _dot(self, acc):
        a = np.zeros((26, 26, 4), np.uint8)
        cv2.circle(a, (13, 13), 7, tuple(acc) + (255,), -1, cv2.LINE_AA)
        return a

    def draw_card(self, frame, card, title_p=1.0, row_ps=None, upto=None):
        acc = rgb(card["accent"])
        if card.get("big"):
            im = text_img(card["big"], 300, tuple(int(a * 0.20) + 8 for a in acc), "black")
            paste(frame, im.a, W - im.w - 30, 330, 0.55 * ease_out(title_p))
        chip = draw_chip(card["label"], (10, 12, 20), acc, size=18)
        paste(frame, chip, 60, 56, ease_out(title_p))
        t = stack(wrap_lines(card["title"], 54, 1120, "black", TEXT), 4)
        paste(frame, t, 60, 112 + int((1 - ease_out(title_p)) * 30), ease_out(title_p))
        cv2.rectangle(frame, (62, 112 + t.shape[0] + 16), (62 + int(280 * ease_out(title_p)), 112 + t.shape[0] + 21), acc, -1)
        ys = self.card_layout(card)
        for i in range(len(card["rows"])):
            p = 1.0 if row_ps is None else row_ps.get(i, 1.0)
            if p > 0:
                self.draw_row(frame, card, i, ys, p)

    def draw_chrome(self, frame):
        pass

    # ------------------------------------------------------------ compose
    def compose(self, hide_diag=False, hide_steps=False, hide_why=False, qc_focus="__keep__"):
        S = self.S
        f = self.bg.copy()
        m = S["mode"]
        if m == "hook":
            self.draw_hook(f, S["hook"])
        elif m == "card":
            self.draw_card(f, S["card"])
        elif m == "final":
            self.draw_final(f, S["final"])
        elif m == "qtitle":
            self.draw_qtitle(f, S["qt"])
        elif m == "q":
            paste(f, S["chip"], 32, 18)
            qc = S["qc"]
            if qc_focus != "__keep__":
                old = qc["focus"]; qc["focus"] = qc_focus
            self.draw_qcard(f, qc)
            if qc_focus != "__keep__":
                qc["focus"] = old
            if not hide_steps:
                for st in S["steps"]:
                    self.draw_step(f, st)
                    if st["fx"]:
                        self.draw_fx_static(f, st)
            if S.get("diag") and S["diag"]["visible"] and not hide_diag:
                self.draw_diag_panel(f)
            if S.get("why") and not hide_why:
                w = S["why"]
                self.draw_arrow(f, w.get("arrow"), 1.0)
                paste(f, w["rgba"], *self.why_pos(w))
        return f

    def draw_fx_static(self, f, st):
        fxs = [(k, i, 1.0) for (k, i) in st["fx"]]
        paste(f, self.fx_layer(st, fxs), st["x"], st["y"])

    def draw_diag_panel(self, f, state=None):
        d = self.S["diag"]
        x, y, w, h = d["rect"]
        panel, pad = rounded_card(w, h, fill=(18, 22, 38), edge=CARD_EDGE, radius=16, fill_alpha=225)
        paste(f, panel, x - pad, y - pad)
        if state is None:
            state = (d["n_done"], 0.0, 1.0)
        n_done, p, axp = state
        img = d["obj"].render(n_done, p, w, h, axp) if d["axes_shown"] or state[2] > 0 else None
        if img is not None:
            paste(f, img, x, y)

    # ------------------------------------------------------------ qtitle / final
    def make_qt(self, q):
        acc = rgb(q["accent"])
        return dict(q=q, acc=acc)

    def draw_qtitle(self, frame, qt, p=1.0):
        q, acc = qt["q"], qt["acc"]
        pe = ease_out(p)
        cx = 80
        lab = text_img(f"QUESTION {q['num']}", 34, acc, "bold", 6)
        paste(frame, lab.a, cx, 200 + int((1 - pe) * 30), pe)
        t = stack(wrap_lines(q["kind"], 76, 1100, "black", TEXT), 6)
        paste(frame, t, cx, 252 + int((1 - pe) * 40), pe)
        by = 252 + t.shape[0] + 24
        cv2.rectangle(frame, (cx + 2, by), (cx + 2 + int(320 * pe), by + 7), acc, -1)
        chips = [draw_chip("CALCULATOR" if q["calc"] else "NO CALCULATOR", (10, 12, 20), acc, size=22, padx=16, pady=9)]
        if q.get("rv"):
            chips.append(draw_chip(q["rv"], (230, 235, 250), (52, 60, 92), size=22, padx=16, pady=9))
        x = cx
        for c in chips:
            paste(frame, c, x, by + 40 + int((1 - pe) * 20), pe)
            x += c.shape[1] + 14

    def draw_final(self, frame, fn, p=1.0):
        pe = ease_out(p)
        t = stack(wrap_lines(fn["title"], 70, 1100, "black", TEXT), 6)
        paste(frame, t, (W - t.shape[1]) // 2, 270 + int((1 - pe) * 30), pe)
        s = text_img(fn["sub"], 32, (170, 180, 210), "medium")
        paste(frame, s.a, (W - s.w) // 2, 270 + t.shape[0] + 20, pe)
        acc = rgb("c")
        cv2.rectangle(frame, (W // 2 - int(160 * pe), 270 + t.shape[0] + 16 + 56), (W // 2 + int(160 * pe), 270 + t.shape[0] + 16 + 62), acc, -1)

    # ------------------------------------------------------------ wipes
    def wipe(self, frame, p, direction, accent):
        """direction 'out': panel covers from left; 'in': panel uncovers from left."""
        edge = int(ease_io(p) * (W + 80)) - 40
        band = 36
        col = np.array(accent, np.float32)
        if direction == "out":
            x1 = max(0, min(W, edge))
            frame[:, :x1] = self.bg[:, :x1]
            b0, b1 = max(0, edge), min(W, edge + band)
        else:
            x0 = max(0, min(W, edge))
            frame[:, x0:] = self.bg[:, x0:]
            b0, b1 = max(0, edge - band), min(W, edge)
        if b1 > b0:
            n = b1 - b0
            ramp = np.linspace(0.0, 1.0, n)[None, :, None] if direction == "out" else np.linspace(1.0, 0.0, n)[None, :, None]
            seg = frame[:, b0:b1].astype(np.float32)
            frame[:, b0:b1] = (seg * (1 - ramp * 0.0) * (1 - ramp) + col * ramp).astype(np.uint8)

    # ------------------------------------------------------------ beat planning
    def plan(self, b):
        """Mutate scene state, return (base0, anims, extra_info)."""
        t = b["t"]
        S = self.S
        anims = []
        vs = b["vstart"]
        vd = b["vdur"]
        base0 = self.compose() if S["mode"] != "blank" else self.bg.copy()
        getattr(self, "p_" + t)(b, base0, anims, vs, vd)
        return base0, anims

    # focus handling for question beats ------------
    def maybe_focus(self, b, base0, anims):
        f = b.get("focus")
        if self.S["mode"] == "q" and f is not None and f != self.S["qc"]["focus"] and self.S["qc"]["focus"] != f:
            old = base0
            self.S["qc"]["focus"] = f
            new = self.compose()
            rect = (QX - 4, QY - 4, QX + QW + 4, QY + self.S["qc"]["h"] + 6)
            anims.insert(0, Anim(0.0, 0.3, lambda fr, p, t, a=old, c=new, r=rect: lerp_rect(fr, a, c, ease_out(p), r)))
            return new
        return base0

    # --- hook
    def p_hook(self, b, base0, anims, vs, vd):
        S = self.S
        num = self.video_id
        S.update(mode="hook", accent="c", hook=dict(title=b["title"], sub=b["sub"], accent="c", chip=b["chip"], num=num))
        hk = S["hook"]
        if b.get("head_wipe"):
            anims.append(Anim(0, 0.45, lambda fr, p, t: None))
        anims.append(Anim(0.15, 0.55, lambda fr, p, t: self.draw_hook(fr, hk, p, 0, 0), persist=False))
        anims.append(Anim(0.15, 0.55, lambda fr, p, t: None))
        anims.append(Anim(0.55, 0.5, lambda fr, p, t: self.draw_hook(fr, hk, 1, p, 0), persist=False))
        anims.append(Anim(0.9, 0.55, lambda fr, p, t: self.draw_hook(fr, hk, 1, 1, p), persist=False))
        return base0

    # --- cards
    def p_card_open(self, b, base0, anims, vs, vd):
        S = self.S
        S.update(mode="card", accent=b["accent"], card=dict(label=b["label"], title=b["title"], accent=b["accent"],
                                                          rows=[], style=b["style"], row_ys=[], big=b.get("big")))
        card = S["card"]
        blank = self.bg.copy()
        if b.get("head_wipe") or base0 is None:
            base0[:] = blank
        anims.append(Anim(0, 0.3, lambda fr, p, t, a=base0.copy(), c=blank: lerp_rect(fr, a, c, ease_out(p), (0, 0, W, H))))
        anims.append(Anim(0.15, 0.5, lambda fr, p, t: self.draw_card(fr, card, title_p=p, row_ps={}), persist=False))

    def p_card_line(self, b, base0, anims, vs, vd):
        card = self.S["card"]
        card["rows"].append(self.make_row(b["text"], card["accent"], len(card["rows"]), card["style"]))
        i = len(card["rows"]) - 1
        ys = self.card_layout(card)
        base_wo = self.bg.copy()
        self.draw_card(base_wo, card, 1.0, {i: 0.0})
        anims.append(Anim(0, 0.01, lambda fr, p, t: fr.__setitem__(slice(None), base_wo)))
        anims.append(Anim(0.0, 0.4, lambda fr, p, t: self.draw_row(fr, card, i, self.card_layout(card), p)))

    def p_final(self, b, base0, anims, vs, vd):
        S = self.S
        S.update(mode="final", accent="c", final=dict(title=b["title"], sub=b["sub"]))
        fn = S["final"]
        blank = self.bg.copy()
        anims.append(Anim(0, 0.3, lambda fr, p, t, a=base0.copy(), c=blank: lerp_rect(fr, a, c, ease_out(p), (0, 0, W, H))))
        anims.append(Anim(0.3, 0.7, lambda fr, p, t: self.draw_final(fr, fn, p), persist=False))

    # --- question scene
    def p_qtitle(self, b, base0, anims, vs, vd):
        S = self.S
        q = b["q"]
        S.update(mode="qtitle", accent=q["accent"], qt=self.make_qt(q))
        qt = S["qt"]
        self.S["steps"] = []
        blank = self.bg.copy()
        anims.append(Anim(0, 0.01, lambda fr, p, t: fr.__setitem__(slice(None), blank)))
        anims.append(Anim(0.0, 0.6, lambda fr, p, t: self.draw_qtitle(fr, qt, p), persist=False))

    def p_question(self, b, base0, anims, vs, vd):
        S = self.S
        q = b["q"]
        qc = self.make_qcard(q)
        S.update(mode="q", accent=q["accent"], chip=self.header_chip(q), qc=qc, steps=[], col_y=0, why=None,
                 diag=None, diag_def=b.get("diagram"))
        S["col_y"] = self.work_top()
        if b.get("diagram") is not None:
            x, y, w, h = self.diag_rect()
            S["diag"] = dict(obj=b["diagram"], n_done=0, axes_shown=False, visible=False, rect=(x, y, w, h))
        empty = self.bg.copy()
        paste(empty, S["chip"], 32, 18)
        n = len(qc["rows"])
        t_end = vs + max(vd * 0.9, 1.0)
        anims.append(Anim(0, 0.3, lambda fr, p, t, a=base0.copy(), c=empty: lerp_rect(fr, a, c, ease_out(p), (0, 0, W, H))))

        def card_bg(fr, p, t):
            y = QY - int((1 - ease_out(p)) * 50)
            paste(fr, qc["bg"], QX, y, ease_out(p))
        anims.append(Anim(0.2, 0.4, card_bg))
        # reveal rows progressively with the voice
        for i, (part, rgba, rx, ry) in enumerate(qc["rows"]):
            frac = i / max(1, n)
            t0 = max(0.5, vs + frac * (t_end - vs))
            anims.append(Anim(t0, 0.3, lambda fr, p, t, rg=rgba, rx=rx, ry=ry: paste(fr, rg, QX + rx, QY + ry + int((1 - ease_out(p)) * 10), ease_out(p))))

    def p_countdown(self, b, base0, anims, vs, vd):
        acc = self.acc()
        r0 = vs + vd + 0.12
        ring_dur = 5.0
        dim = np.zeros((H, W, 3), np.uint8)

        def overlay(fr, p, t):
            a = min(1.0, t / 0.25) * 0.955
            cv2.addWeighted(dim, a, fr, 1 - a, 0, fr)
            pe = ease_out(min(1, t / 0.4))
            lab = text_img("YOUR TURN", 62, acc, "black", 5)
            paste(fr, lab.a, (W - lab.w) // 2, 120 - int((1 - pe) * 24), pe)
            sub = text_img("Pause the video and try it", 28, (200, 208, 230), "medium")
            paste(fr, sub.a, (W - sub.w) // 2, 205, pe)
            cx, cy, R = W // 2, 440, 118
            cv2.circle(fr, (cx, cy), R, (46, 54, 84), 12, cv2.LINE_AA)
            tr = t - r0
            if tr >= 0:
                frac = max(0.0, 1 - tr / ring_dur)
                sweep = 360 * frac
                if sweep > 0.5:
                    cv2.ellipse(fr, (cx, cy), (R, R), -90, 0, -sweep if False else sweep, acc, 12, cv2.LINE_AA)
                k = min(5, int(math.ceil(ring_dur - tr))) if tr < ring_dur else 0
                ph = (tr % 1.0) if tr < ring_dur else 1.0
                pulse = 1 + 0.28 * max(0.0, 1 - ph * 5) if tr < ring_dur else 1.0
                txt = str(k) if k > 0 else "GO"
            else:
                txt = "5"; pulse = 1.0
            nim = text_img(txt, 120, (240, 243, 250), "black")
            a = scale_rgba(nim.a, pulse)
            paste(fr, a, cx - a.shape[1] // 2, cy - a.shape[0] // 2 + 6)
        dur = r0 + ring_dur + 0.35
        anims.append(Anim(0.0, dur, lambda fr, p, t: overlay(fr, p, p * dur), persist=False))
        b["_r0"] = r0

    def p_plan(self, b, base0, anims, vs, vd):
        st = self.make_plan_strip(b["text"])
        self._add_step(st, base0, anims, b, kind="plan")

    def _add_step(self, st, base0, anims, b, kind="step", clear=False):
        S = self.S
        # clear old highlights
        had_hl = any(k == "hl" for s in S["steps"] for (k, _) in s["fx"])
        t_start = 0.0
        if clear or not self.fits(st) or had_hl:
            pre = base0
            if clear or not self.fits(st):
                S["steps"] = []
                S["col_y"] = self.work_top()
                if clear:
                    S["why"] = None
                if S.get("why") and S["why"].get("arrow"):
                    S["why"]["arrow"] = None
            else:
                for s in S["steps"]:
                    s["fx"] = [(k, i) for (k, i) in s["fx"] if k != "hl"]
            cleared = self.compose()
            rect = (0, self.work_top() - 4, (W if clear else RX - 8), H)
            anims.append(Anim(0, 0.25, lambda fr, p, t, a=pre, c=cleared, r=rect: lerp_rect(fr, a, c, ease_out(p), r)))
            t_start = 0.12
            base_for = cleared
        else:
            base_for = base0
        if not self.fits(st):
            self.w(f"step too tall to fit even in empty column: {b.get('lines', b.get('text', ''))}")
        self.place_step(st)
        S["steps"].append(st)
        sfx_t = t_start
        b["_sfx"] = [(sfx_t, "pop")]
        anims.append(Anim(t_start, 0.4, lambda fr, p, t, s=st: self.draw_step(fr, s, dx=int((1 - ease_out(p)) * -90), alpha=ease_out(p))))
        # effects
        tt = t_start + 0.5
        for k, ids in (("hl", b.get("hl", [])), ("strike", b.get("strike", []))):
            for tid in ids:
                if tid not in st["boxes"]:
                    self.w(f"effect id '{tid}' not in step")
                    continue
                st["fx"].append((k, tid))
                anims.append(Anim(tt, 0.45, lambda fr, p, t, s=st, kk=k, ii=tid: paste(fr, self.fx_layer(s, [(kk, ii, p)]), s["x"], s["y"])))
                tt += 0.45

    def p_step(self, b, base0, anims, vs, vd):
        base0 = self.maybe_focus(b, base0, anims)
        st = self.make_step(b["lines"])
        self._add_step(st, base0, anims, b, clear=b.get("clear", False))

    def p_fx(self, b, base0, anims, vs, vd):
        base0 = self.maybe_focus(b, base0, anims)
        S = self.S
        if not S["steps"]:
            self.w("fx with no step")
            return
        st = S["steps"][b.get("step", -1)]
        tt = 0.1
        for k, ids in (("hl", b.get("hl", [])), ("strike", b.get("strike", []))):
            for tid in ids:
                if tid not in st["boxes"]:
                    self.w(f"fx id '{tid}' not in step")
                    continue
                st["fx"].append((k, tid))
                anims.append(Anim(tt, 0.45, lambda fr, p, t, s=st, kk=k, ii=tid: paste(fr, self.fx_layer(s, [(kk, ii, p)]), s["x"], s["y"])))
                tt += 0.45
        b["_sfx"] = []

    def p_why(self, b, base0, anims, vs, vd):
        base0 = self.maybe_focus(b, base0, anims)
        S = self.S
        w = self.make_why(b["text"], b["kind"])
        old = S.get("why")
        pos = self.why_pos(w)
        # arrow from last step
        ar = None
        if S["steps"]:
            st = S["steps"][-1]
            hh = st["hh"] if st["kind"] == "ans" else st["h"]
            ar = ((st["x"] + st["w"] + 6, st["y"] + hh // 2), (pos[0] + w["pad"] - 4, pos[1] + w["pad"] + min(40, w["h"] // 2)), w["col"])
        w["arrow"] = ar
        if old:
            S["why"] = None
            nowhy = self.compose()
            anims.append(Anim(0, 0.18, lambda fr, p, t, a=base0, c=nowhy: lerp_rect(fr, a, c, ease_out(p), (RX - 20, 0, W, H))))
            t0 = 0.12
            baseX = nowhy
        else:
            t0 = 0.0
        S["why"] = w
        anims.append(Anim(t0 + 0.1, 0.45, lambda fr, p, t: self.draw_arrow(fr, ar, ease_out(p))))

        def slide(fr, p, t):
            pe = ease_out_back(p, 1.5)
            paste(fr, w["rgba"], pos[0] + int((1 - pe) * 380), pos[1], min(1.0, p * 2.5))
        anims.append(Anim(t0, 0.5, slide))
        b["_sfx"] = [(t0, "pop")]

    def p_diag(self, b, base0, anims, vs, vd):
        base0 = self.maybe_focus(b, base0, anims)
        S = self.S
        d = S.get("diag")
        if d is None:
            self.w("Diag beat but question has no diagram")
            return
        obj = d["obj"]
        n = b.get("n", 1)
        layers = obj.layers
        start_n = d["n_done"]
        axes_new = not d["axes_shown"]
        d["visible"] = True
        base_nd = self.compose(hide_diag=True) if False else None
        # background without the diagram panel
        d_vis = d["visible"]; d["visible"] = False
        nod = self.compose()
        d["visible"] = d_vis
        x, y, w, h = d["rect"]
        stages = []
        if axes_new:
            stages.append(("axes", 0.5))
        for k in range(start_n, min(len(layers), start_n + n)):
            stages.append((k, stage_dur(layers[k])))
        total = sum(s[1] for s in stages) + 0.05
        sfx = []
        tcur = 0.0
        sched = []
        for s, dur in stages:
            sched.append((s, tcur, dur))
            if s != "axes" and type(layers[s]).__name__ in ("Pts", "Label"):
                sfx.append((tcur + 0.15, "pop"))
            tcur += dur
        n_final = start_n + len([s for s in stages if s[0] != "axes"])
        base_start = start_n

        def fn(fr, p, t):
            fr[:] = nod
            panel, pad = rounded_card(w, h, fill=(18, 22, 38), edge=CARD_EDGE, radius=16, fill_alpha=225)
            paste(fr, panel, x - pad, y - pad)
            cur_n, cur_p, axp = base_start, 0.0, (1.0 if not axes_new else 0.0)
            for s, t0, dur in sched:
                if t >= t0 + dur:
                    if s == "axes":
                        axp = 1.0
                    else:
                        cur_n = s + 1; cur_p = 0.0
                elif t >= t0:
                    pp = (t - t0) / dur
                    if s == "axes":
                        axp = pp
                    else:
                        cur_p = pp
                    break
            img = obj.render(cur_n, cur_p, w, h, axp) if (axp > 0) else None
            if img is not None:
                paste(fr, img, x, y)
        d["n_done"] = n_final
        d["axes_shown"] = True
        anims.append(Anim(0, total, lambda fr, p, t: fn(fr, p, p * total)))
        b["_sfx"] = sfx
        b["_mindur"] = total + 0.1

    def p_ans(self, b, base0, anims, vs, vd):
        base0 = self.maybe_focus(b, base0, anims)
        S = self.S
        st = self.make_answer(b["part"], b["lines"])
        t_start = 0.0
        if not self.fits(st):
            S["steps"] = []
            S["col_y"] = self.work_top()
            if S.get("why") and S["why"].get("arrow"):
                S["why"]["arrow"] = None
            cleared = self.compose()
            rect = (0, self.work_top() - 4, RX - 8, H)
            anims.append(Anim(0, 0.25, lambda fr, p, t, a=base0, c=cleared, r=rect: lerp_rect(fr, a, c, ease_out(p), r)))
            t_start = 0.15
        self.place_step(st)
        S["steps"].append(st)

        def pop(fr, p, t, s=st):
            if p < 0.55:
                sc = 0.9 + 0.15 * ease_out(p / 0.55)
            else:
                sc = 1.05 - 0.05 * ease_io((p - 0.55) / 0.45)
            self.draw_step(fr, s, alpha=min(1.0, p * 3), scale=sc)
        anims.append(Anim(t_start, 0.45, pop))
        b["_sfx"] = [(t_start, "ding")]

    def p_clear(self, b, base0, anims, vs, vd):
        S = self.S
        S["steps"] = []
        S["col_y"] = self.work_top()
        S["why"] = None
        cleared = self.compose()
        rect = (0, self.work_top() - 4, W, H)
        anims.append(Anim(0, 0.3, lambda fr, p, t, a=base0, c=cleared, r=rect: lerp_rect(fr, a, c, ease_out(p), r)))

    def p_note(self, b, base0, anims, vs, vd):
        self.maybe_focus(b, base0, anims)

    def p_rule(self, b, base0, anims, vs, vd):
        acc = self.acc()
        lines = wrap_lines(b["text"], 40, 940, "semi", (245, 247, 255))
        body = stack(lines, 8)
        chip = draw_chip("PATTERN", (12, 12, 18), rgb("y"), size=20, padx=14, pady=7)
        h = body.shape[0] + chip.shape[0] + 70
        w = min(1100, body.shape[1] + 90)
        card, pad = rounded_card(w, h, fill=(26, 30, 50), edge=rgb("y"), radius=22, edge_w=3, fill_alpha=250, glow=rgb("y"))
        blend(card, chip, pad + 36, pad + 22)
        blend(card, body, pad + 40, pad + chip.shape[0] + 42)
        dim = np.zeros((H, W, 3), np.uint8)
        cx, cy = (W - card.shape[1]) // 2, (H - card.shape[0]) // 2

        def fn(fr, p, t):
            a = ease_out(min(1, p * 2)) * 0.8
            cv2.addWeighted(dim, a, fr, 1 - a, 0, fr)
            if p < 0.6:
                sc = 0.9 + 0.15 * ease_out(p / 0.6)
            else:
                sc = 1.05 - 0.05 * ease_io((p - 0.6) / 0.4)
            c = scale_rgba(card, sc)
            paste(fr, c, cx + (card.shape[1] - c.shape[1]) // 2, cy + (card.shape[0] - c.shape[0]) // 2, min(1.0, p * 3))
        anims.append(Anim(0.0, 0.5, fn))
        b["_sfx"] = [(0.0, "ding")]

    # ------------------------------------------------------------ emit frames
    def run(self, out_path, total_frames_global, pbar_color_fn=None):
        beats = self.seg["beats"]
        writer = None
        if not self.sim:
            tmp = out_path + ".tmp.mp4"
            writer = subprocess.Popen(
                ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                 "-i", "-", "-c:v", "libx264", "-crf", "26", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-g", "240",
                 "-tune", "stillimage", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
        gf = self.f0
        nbeats = len(beats)
        for bi, b in enumerate(beats):
            base0, anims = self.plan(b)
            base1 = self.compose() if self.S["mode"] != "blank" else base0
            nf = b["nf"]
            if b.get("tail_wipe"):
                tail_start = nf - int(round(0.4 * FPS))
            else:
                tail_start = None
            head = b.get("head_wipe")
            acc = rgb(self.S["accent"])
            done_t = max([a.t0 + a.dur for a in anims] + [0.0])
            cache_key, cache_bytes = None, None
            # sim: only final frame
            if self.sim:
                score = len(self.S.get("steps", [])) + (2 if self.S.get("why") else 0) + (2 if (self.S.get("diag") and self.S["diag"]["visible"]) else 0)
                self.contact.append((bi, score, base1.copy(), b["t"]))
                gf += nf
                continue
            for fi in range(nf):
                t = fi / FPS
                dynamic = (head and t < 0.45) or (tail_start is not None and fi >= tail_start)
                key = ("hold",) if (t >= done_t and not dynamic) else None
                if key and key == cache_key:
                    raw = cache_bytes
                else:
                    if t >= done_t:
                        fr = base1.copy()
                    else:
                        fr = base0.copy()
                    for a in anims:
                        if t >= a.t0:
                            p = min(1.0, (t - a.t0) / a.dur) if a.dur > 0 else 1.0
                            if p >= 1.0 and not a.persist and t >= done_t:
                                pass
                            if p >= 1.0 and not a.persist:
                                if t >= a.t0 + a.dur and a.dur > 0:
                                    continue
                            a.fn(fr, p, t - a.t0)
                    # persistent overlay anims still need drawing in hold on base1 (e.g. rule/countdown)
                    if t >= done_t:
                        for a in anims:
                            if a.persist and getattr(a.fn, "__name__", "") == "fn" and b["t"] == "rule":
                                a.fn(fr, 1.0, 1.0)
                    if head and t < 0.45:
                        self.wipe(fr, t / 0.45, "in", acc)
                    if tail_start is not None and fi >= tail_start:
                        self.wipe(fr, (fi - tail_start) / (nf - tail_start), "out", acc)
                    raw = fr
                    if key:
                        cache_key, cache_bytes = key, fr
                out = raw.copy()
                frac = (gf + fi) / max(1, total_frames_global)
                bx = int(W * frac)
                out[H - 7:H - 3, :] = (36, 42, 66)
                out[H - 7:H - 3, :bx] = acc
                writer.stdin.write(out.tobytes())
            gf += nf
        if writer:
            writer.stdin.close()
            writer.wait()
            os.replace(out_path + ".tmp.mp4", out_path)
        return gf

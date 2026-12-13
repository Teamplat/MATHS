"""Animated diagrams drawn with matplotlib on a transparent canvas, layer by layer."""
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
mpl.rcParams["mathtext.fontset"] = "cm"
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from .gfx import COL, DIM, FONT_DIR, ease_out, ease_out_back

for f in ("Inter-Regular.otf", "Inter-Medium.otf"):
    try:
        fm.fontManager.addfont(FONT_DIR + f)
    except Exception:
        pass
mpl.rcParams["font.family"] = "Inter"

NS = {k: getattr(np, k) for k in ("sin", "cos", "tan", "exp", "log", "sqrt", "abs", "arctan", "arcsin", "arccos",
                                 "sinh", "cosh", "tanh", "floor", "maximum", "minimum", "where")}
NS.update(pi=np.pi, e=np.e, np=np, ln=np.log)


def _c(k):
    c = COL.get(k, k) if isinstance(k, str) else k
    if isinstance(c, str):
        return c
    return tuple(v / 255 for v in c)


def _fn(f):
    if callable(f):
        return f
    return lambda x: eval(f, {"__builtins__": {}}, dict(NS, x=x))


# ---------- layers ----------
class Layer:
    def draw(self, ax, p):  # p in (0,1]
        raise NotImplementedError


class Curve(Layer):
    def __init__(self, f, x0=None, x1=None, color="c", lw=3.0, dashed=False, label=None, label_at=None, n=500,
                 ymax=None, ymin=None):
        self.f, self.x0, self.x1, self.color, self.lw, self.dashed = _fn(f), x0, x1, color, lw, dashed
        self.label, self.label_at, self.n, self.ymax, self.ymin = label, label_at, n, ymax, ymin

    def draw(self, ax, p):
        x0 = self.x0 if self.x0 is not None else ax.get_xlim()[0]
        x1 = self.x1 if self.x1 is not None else ax.get_xlim()[1]
        xs = np.linspace(x0, x0 + (x1 - x0) * p, max(2, int(self.n * max(p, 0.02))))
        with np.errstate(all="ignore"):
            ys = np.asarray(self.f(xs), float) * np.ones_like(xs)
        lo, hi = ax.get_ylim()
        ys = np.where((ys > hi * 3) | (ys < lo * 3 - 0), np.nan, ys)
        if self.ymax is not None:
            ys = np.where(ys > self.ymax, np.nan, ys)
        if self.ymin is not None:
            ys = np.where(ys < self.ymin, np.nan, ys)
        # break lines at big jumps (asymptotes)
        dy = np.abs(np.diff(ys))
        thr = (hi - lo) * 1.5
        ys = ys.copy()
        jump = np.where(dy > thr)[0]
        ys[jump + 1] = np.nan
        ax.plot(xs, ys, color=_c(self.color), lw=self.lw, ls="--" if self.dashed else "-", solid_capstyle="round",
                clip_on=True, zorder=4)
        if self.label and p >= 0.999:
            at = self.label_at or (x1 - (x1 - x0) * 0.12)
            with np.errstate(all="ignore"):
                yy = float(self.f(np.array([at]))[0])
            ax.annotate(self.label, (at, yy), color=_c(self.color), fontsize=13, xytext=(4, 8),
                        textcoords="offset points", zorder=6)


class Pts(Layer):
    def __init__(self, pts, color="y", size=9, label_dx=6, label_dy=8, fs=12.5):
        self.pts, self.color, self.size, self.dx, self.dy, self.fs = pts, color, size, label_dx, label_dy, fs

    def draw(self, ax, p):
        s = ease_out_back(p, 2.6)
        for pt in self.pts:
            x, y = pt[0], pt[1]
            lab = pt[2] if len(pt) > 2 else None
            ax.plot([x], [y], "o", color=_c(self.color), ms=self.size * max(s, 0.01), mec="white", mew=1.2,
                    zorder=7, clip_on=False)
            if lab and p > 0.5:
                ax.annotate(lab, (x, y), color=_c(self.color), fontsize=self.fs, xytext=(self.dx, self.dy),
                            textcoords="offset points", alpha=min(1, (p - 0.5) * 2), zorder=8)


class VLine(Layer):
    def __init__(self, x, y0=None, y1=None, color="w", dashed=True, lw=2, label=None):
        self.x, self.y0, self.y1, self.color, self.dashed, self.lw, self.label = x, y0, y1, color, dashed, lw, label

    def draw(self, ax, p):
        lo, hi = ax.get_ylim()
        y0 = lo if self.y0 is None else self.y0
        y1 = hi if self.y1 is None else self.y1
        ax.plot([self.x, self.x], [y0, y0 + (y1 - y0) * p], color=_c(self.color), lw=self.lw,
                ls="--" if self.dashed else "-", zorder=3)
        if self.label and p > .9:
            ax.annotate(self.label, (self.x, y1), color=_c(self.color), fontsize=12.5, xytext=(5, -16),
                        textcoords="offset points")


class HLine(Layer):
    def __init__(self, y, x0=None, x1=None, color="w", dashed=True, lw=2, label=None):
        self.y, self.x0, self.x1, self.color, self.dashed, self.lw, self.label = y, x0, x1, color, dashed, lw, label

    def draw(self, ax, p):
        lo, hi = ax.get_xlim()
        x0 = lo if self.x0 is None else self.x0
        x1 = hi if self.x1 is None else self.x1
        ax.plot([x0, x0 + (x1 - x0) * p], [self.y, self.y], color=_c(self.color), lw=self.lw,
                ls="--" if self.dashed else "-", zorder=3)
        if self.label and p > .9:
            ax.annotate(self.label, (x1, self.y), color=_c(self.color), fontsize=12.5, xytext=(-30, 6),
                        textcoords="offset points")


class Shade(Layer):
    """Shade between curves f1 and f2 (f2 default 0) from a to b."""

    def __init__(self, f1, a, b, f2=0, color="c", alpha=0.35, n=300):
        self.f1, self.f2, self.a, self.b, self.color, self.alpha, self.n = _fn(f1), (_fn(f2) if not isinstance(f2, (int, float)) else (lambda x, v=f2: x * 0 + v)), a, b, color, alpha, n

    def draw(self, ax, p):
        xs = np.linspace(self.a, self.b, self.n)
        ax.fill_between(xs, self.f2(xs), self.f1(xs), color=_c(self.color), alpha=self.alpha * ease_out(p), lw=0, zorder=2)


class Arrow(Layer):
    def __init__(self, p0, p1, color="y", lw=3, label=None, head=18, label_off=(6, 6)):
        self.p0, self.p1, self.color, self.lw, self.label, self.head, self.lo = p0, p1, color, lw, label, head, label_off

    def draw(self, ax, p):
        x = self.p0[0] + (self.p1[0] - self.p0[0]) * p
        y = self.p0[1] + (self.p1[1] - self.p0[1]) * p
        if p < 0.03:
            return
        ax.annotate("", xy=(x, y), xytext=self.p0, arrowprops=dict(arrowstyle="-|>", color=_c(self.color), lw=self.lw,
                    mutation_scale=self.head, shrinkA=0, shrinkB=0), zorder=6)
        if self.label and p > .85:
            mx, my = (self.p0[0] + self.p1[0]) / 2, (self.p0[1] + self.p1[1]) / 2
            ax.annotate(self.label, (mx, my), color=_c(self.color), fontsize=13, xytext=self.lo, textcoords="offset points")


class Label(Layer):
    def __init__(self, x, y, text, color="w", fs=14, ha="left"):
        self.x, self.y, self.text, self.color, self.fs, self.ha = x, y, text, color, fs, ha

    def draw(self, ax, p):
        ax.text(self.x, self.y, self.text, color=_c(self.color), fontsize=self.fs, alpha=ease_out(p), ha=self.ha, zorder=9)


class Bars(Layer):
    def __init__(self, xs, hs, width=0.8, color="c", edge=True):
        self.xs, self.hs, self.width, self.color, self.edge = xs, hs, width, color, edge

    def draw(self, ax, p):
        ax.bar(self.xs, np.array(self.hs) * ease_out(p), width=self.width, color=_c(self.color), alpha=0.8,
               edgecolor="white" if self.edge else None, lw=1, zorder=3)


class Poly(Layer):
    """Closed polygon / polyline through points (triangles, regions)."""

    def __init__(self, pts, color="c", closed=True, fill=0.15, lw=3, label_pts=None):
        self.pts, self.color, self.closed, self.fill, self.lw, self.label_pts = pts, color, closed, fill, lw, label_pts

    def draw(self, ax, p):
        pts = list(self.pts) + ([self.pts[0]] if self.closed else [])
        n = len(pts) - 1
        t = p * n
        xs, ys = [pts[0][0]], [pts[0][1]]
        for i in range(n):
            if t >= i + 1:
                xs.append(pts[i + 1][0]); ys.append(pts[i + 1][1])
            elif t > i:
                f = t - i
                xs.append(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f)
                ys.append(pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)
        if self.closed and self.fill and p > .95:
            ax.fill([q[0] for q in self.pts], [q[1] for q in self.pts], color=_c(self.color), alpha=self.fill, lw=0)
        ax.plot(xs, ys, color=_c(self.color), lw=self.lw, solid_joinstyle="round", zorder=4)
        if self.label_pts and p > .9:
            for (x, y, s, dx, dy) in self.label_pts:
                ax.annotate(s, (x, y), color="white", fontsize=14, xytext=(dx, dy), textcoords="offset points")


class Circle(Layer):
    def __init__(self, cx, cy, r, color="c", lw=3, fill=0.1, a0=0, a1=360):
        self.cx, self.cy, self.r, self.color, self.lw, self.fill, self.a0, self.a1 = cx, cy, r, color, lw, fill, a0, a1

    def draw(self, ax, p):
        t = np.radians(np.linspace(self.a0, self.a0 + (self.a1 - self.a0) * p, 200))
        ax.plot(self.cx + self.r * np.cos(t), self.cy + self.r * np.sin(t), color=_c(self.color), lw=self.lw, zorder=4)
        if self.fill and p > .98 and self.a1 - self.a0 >= 360:
            ax.fill(self.cx + self.r * np.cos(t), self.cy + self.r * np.sin(t), color=_c(self.color), alpha=self.fill, lw=0)


class Custom(Layer):
    """fn(ax, p) draws anything with matplotlib."""

    def __init__(self, fn):
        self.fn = fn

    def draw(self, ax, p):
        self.fn(ax, p)


class Tree(Layer):
    """Probability / branching tree. spec = list of (label, prob_label, subtree_or_None).
    e.g. Tree([("R","3/10",[("R","2/9",None),("B","7/9",None)]),("B","7/10",[("R","3/9",None),("B","6/9",None)])])
    Use Diagram(xlim=(0,1), ylim=(0,1), axes=False). Reveals level by level. Labels: plain text or mathtext."""

    def __init__(self, spec, color="c", fs=14, root_label=None):
        self.spec, self.color, self.fs, self.root = spec, color, fs, root_label

    def _leaves(self, spec):
        return sum(self._leaves(k[2]) if k[2] else 1 for k in spec)

    def _depth(self, spec):
        return 1 + max((self._depth(k[2]) for k in spec if k[2]), default=0)

    @staticmethod
    def _m(s):
        return s if "$" in s or "\\" not in s else "$" + s + "$"

    def draw(self, ax, p):
        depth = self._depth(self.spec)
        cx = lambda lvl: 0.07 + 0.62 * lvl / depth
        lvlp = p * depth
        ax.plot([cx(0)], [0.5], "o", color=_c(self.color), ms=6)
        if self.root:
            ax.annotate(self._m(self.root), (cx(0), 0.5), color="white", fontsize=self.fs, xytext=(-6, 0), textcoords="offset points", ha="right", va="center")

        def place(spec, lvl, xp, yp, lo, hi):
            total = self._leaves(spec)
            top = hi
            for (lab, pr, kids) in spec:
                n = self._leaves([(lab, pr, kids)])
                h = (hi - lo) * n / total
                yc = top - h / 2
                f = min(1, max(0, lvlp - lvl))
                x1 = cx(lvl + 1)
                if f > 0:
                    ax.plot([xp, xp + (x1 - xp) * f], [yp, yp + (yc - yp) * f], color=_c(self.color), lw=2.2, zorder=3)
                    if f > 0.98:
                        ax.annotate(self._m(pr), ((xp + x1) / 2, (yp + yc) / 2), color=_c("y"), fontsize=self.fs + (3 if "frac" in pr else -1),
                                    xytext=(-2, 7 if yc >= yp else -(15 + (8 if "frac" in pr else 0))), textcoords="offset points", ha="center")
                        ax.annotate(self._m(lab), (x1, yc), color="white", fontsize=self.fs + 1, xytext=(8, 0),
                                    textcoords="offset points", va="center")
                        ax.plot([x1], [yc], "o", color=_c(self.color), ms=5)
                if kids:
                    place(kids, lvl + 1, x1, yc, top - h, top)
                top -= h

        place(self.spec, 0, cx(0), 0.5, 0.03, 0.97)


class Venn(Layer):
    """Two- or three-set Venn. labels=("A","B"), regions: dict with keys 'A','B','AB','out' (and for 3 sets
    'C','AC','BC','ABC'). Values are strings (mathtext ok). Draw with Diagram(xlim=(0,10), ylim=(0,7), axes=False, equal=True)."""

    def __init__(self, labels=("A", "B"), regions=None, color="c", box=True):
        self.labels, self.regions, self.color, self.box = labels, regions or {}, color, box

    def draw(self, ax, p):
        three = len(self.labels) == 3
        cs = {"A": (3.6, 3.6 if not three else 4.3), "B": (6.4, 3.6 if not three else 4.3)}
        r = 2.1 if not three else 1.9
        if three:
            cs["C"] = (5.0, 2.5)
        cols = {"A": "c", "B": "p", "C": "y"}
        if self.box:
            ax.plot([0.3, 9.7, 9.7, 0.3, 0.3], [0.3, 0.3, 6.7, 6.7, 0.3], color=_c("w"), lw=1.6, alpha=0.7 * ease_out(p))
        t = np.linspace(0, 2 * np.pi, 120)
        for i, k in enumerate(self.labels if True else []):
            key = "ABC"[i]
            x, y = cs[key]
            f = min(1, max(0, p * 3 - i * 0.6))
            tt = np.linspace(0, 2 * np.pi * f, 120)
            ax.plot(x + r * np.cos(tt), y + r * np.sin(tt), color=_c(cols[key]), lw=3)
            ax.fill(x + r * np.cos(t), y + r * np.sin(t), color=_c(cols[key]), alpha=0.12 * f)
            ax.annotate(k, (x, y + r + 0.12), color=_c(cols[key]), fontsize=16, ha="center", alpha=f, annotation_clip=False)
        pos = {"A": (2.7, 4.3 if three else 3.6), "B": (7.3, 4.3 if three else 3.6), "AB": (5.0, 4.6 if three else 3.6),
               "C": (5.0, 1.5), "AC": (3.8, 3.0), "BC": (6.2, 3.0), "ABC": (5.0, 3.5), "out": (0.9, 0.9)}
        if three:
            pos.update({"A": (2.8, 5.0), "B": (7.2, 5.0), "AB": (5.0, 5.2), "ABC": (5.0, 3.7)})
        for k, v in self.regions.items():
            if k in pos and p > 0.6:
                ax.text(pos[k][0], pos[k][1], v, color="white", fontsize=16, ha="center", va="center", alpha=min(1, (p - 0.6) * 2.5))


def _proj(pt, ax_dir=(-0.42, -0.42)):
    x, y, z = pt
    return (y + ax_dir[0] * x, z + ax_dir[1] * x)


class Axes3(Layer):
    """Oblique 3D axes: x towards viewer (down-left), y right, z up. Use Diagram(xlim, ylim, axes=False, equal=True)."""

    def __init__(self, lim=3, color="w"):
        self.lim, self.color = lim, color

    def draw(self, ax, p):
        L = self.lim * ease_out(p)
        for lab, d in (("x", (1, 0, 0)), ("y", (0, 1, 0)), ("z", (0, 0, 1))):
            e = tuple(v * L for v in d)
            a, b = _proj((0, 0, 0)), _proj(e)
            ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", color=_c(self.color), lw=1.6, alpha=0.8))
            if p > 0.8:
                ax.annotate(lab, b, color=_c(self.color), fontsize=14, xytext=(6, 4), textcoords="offset points")


class Vec3(Layer):
    def __init__(self, p0, p1, color="y", label=None, lw=3, dashed=False):
        self.p0, self.p1, self.color, self.label, self.lw, self.dashed = p0, p1, color, label, lw, dashed

    def draw(self, ax, p):
        q = tuple(a + (b - a) * p for a, b in zip(self.p0, self.p1))
        a, b = _proj(self.p0), _proj(q)
        if p < 0.03:
            return
        ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>" if not self.dashed else "-", color=_c(self.color), lw=self.lw,
                    ls="--" if self.dashed else "-", mutation_scale=18, shrinkA=0, shrinkB=0))
        if self.label and p > 0.85:
            m = _proj(tuple((u + v) / 2 for u, v in zip(self.p0, self.p1)))
            ax.annotate(self.label, m, color=_c(self.color), fontsize=14, xytext=(6, 6), textcoords="offset points")


class Poly3(Layer):
    """Planar polygon in 3D (e.g. a plane patch). pts = list of (x,y,z)."""

    def __init__(self, pts, color="c", fill=0.18, label=None):
        self.pts, self.color, self.fill, self.label = pts, color, fill, label

    def draw(self, ax, p):
        P = [_proj(q) for q in self.pts]
        ax.fill([a for a, _ in P], [b for _, b in P], color=_c(self.color), alpha=self.fill * ease_out(p), lw=0)
        ax.plot([a for a, _ in P] + [P[0][0]], [b for _, b in P] + [P[0][1]], color=_c(self.color), lw=2, alpha=ease_out(p))
        if self.label and p > 0.8:
            cx = sum(a for a, _ in P) / len(P); cy = sum(b for _, b in P) / len(P)
            ax.text(cx, cy, self.label, color=_c(self.color), fontsize=14, ha="center")


class Pts3(Layer):
    def __init__(self, pts, color="y", fs=13):
        self.pts, self.color, self.fs = pts, color, fs

    def draw(self, ax, p):
        s = ease_out_back(p, 2.6)
        for pt in self.pts:
            x, y = _proj(pt[:3])
            ax.plot([x], [y], "o", color=_c(self.color), ms=9 * max(s, 0.01), mec="white", mew=1.2, zorder=7)
            if len(pt) > 3 and p > 0.5:
                ax.annotate(pt[3], (x, y), color=_c(self.color), fontsize=self.fs, xytext=(6, 7), textcoords="offset points")


class Diagram:
    def __init__(self, xlim, ylim, layers, xticks=None, yticks=None, xlabel="x", ylabel="y", grid=True,
                 axes=True, size=None, equal=False, tick_labels=True, xtick_labels=None, ytick_labels=None):
        self.xlim, self.ylim, self.layers = xlim, ylim, layers
        self.xticks, self.yticks, self.xlabel, self.ylabel = xticks, yticks, xlabel, ylabel
        self.grid, self.axes, self.size, self.equal, self.tick_labels = grid, axes, size, equal, tick_labels
        self.xtl, self.ytl = xtick_labels, ytick_labels
        self._cache = {}

    def _setup(self, w, h, show_axes_p):
        dpi = 100
        fig = plt.figure(figsize=(w / dpi, h / dpi), dpi=dpi)
        fig.patch.set_alpha(0)
        ax = fig.add_axes([0.10, 0.12, 0.86, 0.80] if not self.equal else [0.04, 0.04, 0.92, 0.92])
        ax.patch.set_alpha(0)
        ax.set_xlim(*self.xlim)
        ax.set_ylim(*self.ylim)
        if self.equal:
            ax.set_aspect("equal", adjustable="box")
        return fig, ax

    def _axes(self, ax, p):
        a = ease_out(p)
        dim = tuple(v / 255 for v in DIM)
        if not self.axes:
            ax.axis("off")
            return
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        for s in ("left", "bottom"):
            ax.spines[s].set_color(dim + (a,))
            ax.spines[s].set_linewidth(1.6)
        # cartesian: move axes through zero if inside
        x0, x1 = self.xlim
        y0, y1 = self.ylim
        if x0 < 0 < x1:
            ax.spines["left"].set_position(("data", 0))
        if y0 < 0 < y1:
            ax.spines["bottom"].set_position(("data", 0))
        ax.tick_params(colors=dim + (a,), labelsize=11, length=4)
        if self.xticks is not None:
            ax.set_xticks(self.xticks)
        if self.yticks is not None:
            ax.set_yticks(self.yticks)
        if self.xtl is not None:
            ax.set_xticklabels(self.xtl)
        if self.ytl is not None:
            ax.set_yticklabels(self.ytl)
        if not self.tick_labels:
            ax.set_xticklabels([]); ax.set_yticklabels([])
        for lab in ax.get_xticklabels() + ax.get_yticklabels():
            lab.set_alpha(a)
        if self.grid:
            ax.grid(True, color=dim + (0.16 * a,), lw=0.8)
        ax.set_axisbelow(True)
        if self.xlabel:
            ax.annotate(self.xlabel, (x1, 0 if y0 < 0 < y1 else y0), xytext=(2, -16), textcoords="offset points",
                        color=dim + (a,), fontsize=13, annotation_clip=False)
        if self.ylabel:
            ax.annotate(self.ylabel, (0 if x0 < 0 < x1 else x0, y1), xytext=(6, -2), textcoords="offset points",
                        color=dim + (a,), fontsize=13, annotation_clip=False)

    def render(self, n_done, p, w, h, axes_p=1.0):
        """Render with layers[:n_done] complete and layers[n_done] at progress p (if p>0)."""
        key = (n_done, round(p, 3), round(axes_p, 3), w, h)
        if key in self._cache:
            return self._cache[key]
        fig, ax = self._setup(w, h, axes_p)
        self._axes(ax, axes_p)
        for i in range(min(n_done, len(self.layers))):
            self.layers[i].draw(ax, 1.0)
        if n_done < len(self.layers) and p > 0:
            self.layers[n_done].draw(ax, p)
        fig.canvas.draw()
        arr = np.asarray(fig.canvas.buffer_rgba()).copy()
        plt.close(fig)
        if p >= 0.999 or p <= 0:
            self._cache[key] = arr
        return arr


def stage_dur(layer):
    return 0.5 if type(layer).__name__ in ("Pts", "Label") else 0.75

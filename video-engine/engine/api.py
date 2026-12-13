"""Spec-writing API. A video spec is a python file defining VIDEO = Video(...)."""
from dataclasses import dataclass, field
from typing import Any
from .diagram import (Diagram, Curve, Pts, VLine, HLine, Shade, Arrow, Label, Bars, Poly, Circle, Custom,  # noqa
                      Tree, Venn, Axes3, Vec3, Poly3, Pts3)

ACCENTS = ["c", "p", "y", "g", "v"]


def Step(lines, say, hl=(), strike=(), clear=False, focus=None, plan=False):
    """A working step. lines: list of maths-markup strings (or one string). 'T:' prefix = plain text line.
    Markup: [[c|text]] colours maths, [[c:id|text]] colours + names it, [[:id|text]] names only.
    hl / strike: ids to underline-sweep / strike through once the step is in."""
    if isinstance(lines, str):
        lines = [lines]
    return dict(t="step", lines=list(lines), say=say, hl=list(hl), strike=list(strike), clear=clear, focus=focus)


def Fx(say, hl=(), strike=(), step=-1, focus=None):
    """Highlight / strike inside a step already on screen (step = index from end, default last)."""
    return dict(t="fx", say=say, hl=list(hl), strike=list(strike), step=step, focus=focus)


def Why(text, say, kind="why", focus=None):
    """Right-hand box. kind: why | trap | gdc | tip. text may contain $maths$."""
    return dict(t="why", text=text, say=say, kind=kind, focus=focus)


def Diag(say, n=1, focus=None):
    """Reveal the next n layers of the question diagram (axes appear with the first)."""
    return dict(t="diag", say=say, n=n, focus=focus)


def Ans(part, lines, say, focus=None):
    """Green ANSWER card. part like 'a' or '' for single-part questions."""
    if isinstance(lines, str):
        lines = [lines]
    return dict(t="ans", part=part, lines=list(lines), say=say, focus=focus)


def Clear(say=None):
    return dict(t="clear", say=say)


def Note(say, focus=None):
    return dict(t="note", say=say, focus=focus)


@dataclass
class Hook:
    title: str
    sub: str
    say: str


@dataclass
class Plan:
    title: str
    say: str
    items: list  # [(text, say)]


@dataclass
class Core:
    title: str
    say: str
    lines: list  # [(text_or_"M:math", say)]


@dataclass
class Question:
    num: int
    kind: str
    calc: bool
    q_lines: list          # str | (part, text) | (part, text, marks)
    say_q: str
    plan: str
    say_plan: str
    beats: list
    rule: str
    say_rule: str
    rv: str = None         # e.g. "RV 156"
    diagram: Any = None
    say_title: str = None
    accent: str = None


@dataclass
class Outro:
    recap: list            # [(text, say)]
    say_recap: str
    stuck: list            # [(text, say)]
    say_stuck: str
    say_final: str


@dataclass
class Video:
    id: str
    title: str
    chip: str
    hook: Hook
    plan: Plan
    core: list
    questions: list
    outro: Outro

    def flatten(self):
        """-> list of segments; each segment = dict(name, beats=[...])."""
        segs = []
        intro = []
        intro.append(dict(t="hook", title=self.hook.title, sub=self.hook.sub, say=self.hook.say, accent="c",
                          chip=self.chip))
        p = self.plan
        intro.append(dict(t="card_open", label="PLAN", title=p.title, say=p.say, accent="y", chip=self.chip, style="plan", big=self.id))
        for txt, say in p.items:
            intro.append(dict(t="card_line", text=txt, say=say, accent="y"))
        for i, c in enumerate(self.core):
            acc = ACCENTS[(i + 1) % 5]
            intro.append(dict(t="card_open", label=f"CORE IDEA {i + 1}", title=c.title, say=c.say, accent=acc,
                              chip=self.chip, style="core", big=f"0{i + 1}"))
            for txt, say in c.lines:
                intro.append(dict(t="card_line", text=txt, say=say, accent=acc))
        segs.append(dict(name="intro", beats=intro))
        for qi, q in enumerate(self.questions):
            acc = q.accent or ACCENTS[qi % 5]
            qd = dict(num=q.num, kind=q.kind, calc=q.calc, rv=q.rv, accent=acc, q_lines=q.q_lines)
            b = []
            title_say = q.say_title or f"Question {q.num}. {q.kind}. {'Calculator allowed.' if q.calc else 'No calculator.'}"
            b.append(dict(t="qtitle", q=qd, say=title_say))
            b.append(dict(t="question", q=qd, say=q.say_q))
            b.append(dict(t="countdown", q=qd, say="Your turn. Pause the video and try it."))
            b.append(dict(t="plan", q=qd, text=q.plan, say=q.say_plan))
            for bt in q.beats:
                d = dict(bt)
                d["q"] = qd
                b.append(d)
            b.append(dict(t="rule", q=qd, text=q.rule, say=q.say_rule))
            for x in b:
                x["diagram"] = q.diagram
            segs.append(dict(name=f"q{q.num}", beats=b, diagram=q.diagram))
        o = self.outro
        ob = [dict(t="card_open", label="RECAP", title="What we covered", say=o.say_recap, accent="g", chip=self.chip, style="plan", big=self.id)]
        for txt, say in o.recap:
            ob.append(dict(t="card_line", text=txt, say=say, accent="g"))
        ob.append(dict(t="card_open", label="WHEN YOU'RE STUCK", title="Ask yourself", say=o.say_stuck, accent="v", chip=self.chip, style="plan", big="?"))
        for txt, say in o.stuck:
            ob.append(dict(t="card_line", text=txt, say=say, accent="v"))
        ob.append(dict(t="final", say=o.say_final, accent="c", title="Now go do the past papers.", sub=self.title))
        segs.append(dict(name="outro", beats=ob))
        return segs

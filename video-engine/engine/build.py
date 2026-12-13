"""Build a video from a spec file.  usage: python -m engine.build spec.py [--contact] [--check] [--no-beat] """
import os, sys, math, json, importlib.util, subprocess, time, fcntl, shutil
import numpy as np
from multiprocessing import Pool
from .gfx import W, H, FPS, make_background
from . import audio
from .render import Segment
from .diagram import stage_dur

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "cache", "tts")

GAP = dict(step=0.5, fx=0.4, why=0.55, ans=1.1, rule=1.3, qtitle=0.5, question=0.55, plan=0.55, card_line=0.5,
           card_open=0.5, hook=0.9, final=2.2, note=0.35, clear=0.2, diag=0.45, countdown=0.0)
MIN = dict(step=0.9, fx=1.0, why=1.0, ans=1.4, rule=2.0, qtitle=2.0, question=1.0, plan=1.0, card_line=1.0,
           card_open=1.2, hook=2.5, final=3.0, note=0.4, clear=0.5, diag=1.0, countdown=0.0)


def load_spec(path):
    spec = importlib.util.spec_from_file_location("spec_" + os.path.basename(path).replace(".", "_"), path)
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, ROOT)
    spec.loader.exec_module(m)
    return m.VIDEO


def q30(t):
    return math.ceil(t * FPS - 1e-6) / FPS


def make_timeline(video, durs):
    """durs: dict say-> duration. returns segs with timing filled in."""
    segs = video.flatten()
    t = 0.0
    dstate = {}
    for si, seg in enumerate(segs):
        last_seg = si == len(segs) - 1
        for bi, b in enumerate(seg["beats"]):
            say = b.get("say")
            vd = durs.get(say, 0.0) if say else 0.0
            b["vdur"] = vd
            tp = b["t"]
            head = (bi == 0 and si > 0)
            b["head_wipe"] = head
            vs = 0.08
            if tp == "qtitle":
                vs = 0.45
            if tp == "hook":
                vs = 0.35
            b["vstart"] = vs
            if tp == "countdown":
                dur = vs + vd + 0.12 + 5.0 + 0.45
            else:
                dur = vs + vd + GAP.get(tp, 0.45)
                dur = max(dur, MIN.get(tp, 1.0))
            if tp == "diag":
                d = b["diagram"]
                st = dstate.setdefault(si, dict(n=0, axes=False))
                tot = 0.05 + (0 if st["axes"] else 0.5)
                k1 = min(len(d.layers), st["n"] + b.get("n", 1))
                tot += sum(stage_dur(d.layers[k]) for k in range(st["n"], k1))
                st["n"], st["axes"] = k1, True
                dur = max(dur, tot + 0.1)
            b["tail_wipe"] = (bi == len(seg["beats"]) - 1) and not last_seg
            if b["tail_wipe"]:
                dur += 0.45
            b["dur"] = q30(dur)
            b["nf"] = int(round(b["dur"] * FPS))
            b["t0"] = t
            t += b["dur"]
    return segs, t


def sfx_for(b):
    tp, t0 = b["t"], b["t0"]
    ev = []
    if b.get("head_wipe"):
        ev.append((max(0, t0 - 0.35), "whoosh"))
    if tp == "countdown":
        r0 = b["vstart"] + b["vdur"] + 0.12
        for k in range(5):
            ev.append((t0 + r0 + k, "tickhi" if k == 0 else "tick"))
        ev.append((t0 + r0 + 5.0, "go"))
    elif tp in ("step", "plan", "why", "ans", "rule", "diag", "fx"):
        pass
    elif tp in ("card_line", "card_open"):
        ev.append((t0, "pop"))
    elif tp == "qtitle":
        pass
    return ev


def run_segment(args):
    video_path, si, bg_seed, total_frames, f0, out_path, sim, vid = args
    video = load_spec(video_path)
    segs = args_durs = None
    durs = json.load(open(os.path.join(os.path.dirname(out_path), "durs.json")))
    segs, _ = make_timeline(video, durs)
    seg = segs[si]
    bg = make_background(bg_seed)
    warn = []
    sg = Segment(seg, bg, total_frames, f0, warn, sim=sim)
    sg.video_id = video.id
    # attach diagram objects (flatten stored them)
    t0 = time.time()
    sg.run(out_path, total_frames)
    return si, warn, time.time() - t0, [(bi, sc, im, tp) for (bi, sc, im, tp) in sg.contact]


def tts_all(video, workdir, say_only=False):
    segs = video.flatten()
    says = []
    for seg in segs:
        for b in seg["beats"]:
            if b.get("say"):
                says.append(b["say"])
    durs = {}
    uniq = list(dict.fromkeys(says))
    for i, s in enumerate(uniq):
        sp = audio.spoken(s)
        p = audio.synth_text(sp, CACHE)
        durs[s] = audio.wav_duration(p)
        durs["__path__" + s] = p
    return durs


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out", default=None)
    ap.add_argument("--contact", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--only", default=None, help="comma list of segment names to render (test)")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    video = load_spec(a.spec)
    vid = video.id
    work = os.path.join(ROOT, "work", vid)
    os.makedirs(work, exist_ok=True)
    outdir = a.out or "/home/user/MATHS/videos"
    os.makedirs(outdir, exist_ok=True)
    lock = open(os.path.join(ROOT, "work", ".render.lock"), "w")
    t_start = time.time()
    print(f"[{vid}] TTS ...", flush=True)
    full = not (a.contact or a.check)
    try:
        durs = tts_all(video, work)
        if full:
            print(f"[{vid}] waiting for render slot ...", flush=True)
            fcntl.flock(lock, fcntl.LOCK_EX)
        json.dump({k: v for k, v in durs.items() if not k.startswith("__path__")}, open(os.path.join(work, "durs.json"), "w"))
        segs, total = make_timeline(video, {k: v for k, v in durs.items() if not k.startswith("__path__")})
        total_frames = int(round(total * FPS))
        nbeats = sum(len(s["beats"]) for s in segs)
        print(f"[{vid}] {nbeats} beats, {total/60:.1f} min, TTS {time.time()-t_start:.0f}s", flush=True)
        # frame offsets per segment
        f0s, f = [], 0
        for s in segs:
            f0s.append(f)
            f += sum(b["nf"] for b in s["beats"])
        names = [s["name"] for s in segs]
        sel = [i for i, n in enumerate(names) if (a.only is None or n in a.only.split(","))]
        sim = a.contact or a.check
        jobs = [(os.path.abspath(a.spec), i, 11 + i, total_frames, f0s[i], os.path.join(work, f"seg_{i:02d}.mp4"), sim, vid) for i in sel]
        with Pool(a.workers) as pool:
            res = pool.map(run_segment, jobs, chunksize=1)
        warns = [w for r in res for w in r[1]]
        for w in warns:
            print("WARN", w)
        print(f"[{vid}] render {time.time()-t_start:.0f}s total so far")
        if a.only and not (a.contact or a.check):
            print("segments rendered to", work, "(preview only; no mix)")
            return
        if a.contact:
            import cv2
            tiles = []
            for si, wr, dt, cont in sorted(res, key=lambda r: r[0]):
                if not cont:
                    continue
                best = max(cont, key=lambda c: (c[1], c[0]))
                tiles.append((names[si], best[2]))
            cols = 3
            rows = math.ceil(len(tiles) / cols)
            sheet = np.zeros((rows * 360, cols * 640, 3), np.uint8)
            for i, (n, im) in enumerate(tiles):
                small = cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA)
                cv2.putText(small, n, (10, 345), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1, cv2.LINE_AA)
                r, c = divmod(i, cols)
                sheet[r * 360:(r + 1) * 360, c * 640:(c + 1) * 640] = small
            cp = os.path.join(work, "contact.png")
            cv2.imwrite(cp, sheet[:, :, ::-1])
            print("contact sheet:", cp)
            return
        if a.check:
            print(f"[{vid}] check done: {len(warns)} warnings, {total/60:.1f} min")
            return
        # concat video
        lst = os.path.join(work, "concat.txt")
        with open(lst, "w") as fh:
            for i in range(len(segs)):
                fh.write(f"file 'seg_{i:02d}.mp4'\n")
        vid_only = os.path.join(work, "video.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid_only], check=True)
        # audio
        voice_ev, sfx_ev = [], []
        for s in segs:
            for b in s["beats"]:
                if b.get("say"):
                    voice_ev.append((b["t0"] + b["vstart"], durs["__path__" + b["say"]]))
                sfx_ev += sfx_for(b)
                sfx_ev += [(b["t0"] + t, n) for (t, n) in b.get("_sfx", [])]
        # sfx collected inside worker processes are not visible here; recompute by replaying planning cheaply
        sfx_ev += collect_sfx(a.spec, segs)
        for tag, beat in (("", False), (" with beat", True)):
            wav = os.path.join(work, f"mix{'_beat' if beat else ''}.wav")
            audio.mix_audio(total, voice_ev, sfx_ev, beat, wav)
            norm = wav.replace(".wav", "_n.wav")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", norm], check=True)
            title = f"{video.id} {video.title}"
            outp = os.path.join(outdir, f"{title} all question types{tag}.mp4")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid_only, "-i", norm, "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                            "-shortest", "-movflags", "+faststart", outp + ".tmp.mp4"], check=True)
            os.replace(outp + ".tmp.mp4", outp)
            print("wrote", outp, f"{os.path.getsize(outp)/1e6:.1f} MB")
        print(f"[{vid}] done in {time.time()-t_start:.0f}s, length {total/60:.1f} min")
    finally:
        fcntl.flock(lock, fcntl.LOCK_UN)


def collect_sfx(spec_path, segs):
    """Planning pass (sim) in-process to gather per-beat _sfx offsets."""
    video = load_spec(spec_path)
    from .render import Segment
    bg = np.zeros((H, W, 3), np.uint8)
    out = []
    for si, seg in enumerate(segs):
        sg = Segment(seg, bg, 1, 0, [], sim=True)
        sg.video_id = video.id
        sg.run("/dev/null", 1)
        for b in seg["beats"]:
            out += [(b["t0"] + t, n) for (t, n) in b.get("_sfx", [])]
    return out


if __name__ == "__main__":
    main()

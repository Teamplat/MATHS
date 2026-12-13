"""Audio: spoken-text fixes, Kokoro TTS, synthesized SFX, lo-fi beat, mixing."""
import os, re, hashlib, subprocess, json
import numpy as np
import soundfile as sf
from scipy import signal

SR = 48000
MODELS = os.path.join(os.path.dirname(__file__), "..", "models")

# ------------------------------------------------------------ pronunciation
_WORDS = {
    "sin": "sine", "cos": "cosine", "tan": "tan", "sec": "secant", "cosec": "cosecant", "cot": "cotangent",
    "arcsin": "arc sine", "arccos": "arc cosine", "arctan": "arc tan", "ln": "natural log", "GDC": "G D C",
    "IB": "I B", "RV": "R V", "PDF": "P D F", "sinh": "sinch", "dy/dx": "d y by d x", "mod": "mod",
}


def spoken(t):
    t = t.replace("$", "")
    t = re.sub(r"\bpart\s*\(?a\)?(?![a-z])", "part eigh", t, flags=re.I)
    t = re.sub(r"\(a\)", "eigh", t)
    t = re.sub(r"\b[zZ]\b", "zed", t)
    for k, v in _WORDS.items():
        t = re.sub(r"(?<![\w/])" + re.escape(k) + r"(?![\w/])", v, t)
    t = t.replace("—", ",").replace("–", " to ").replace("…", ".")
    t = re.sub(r"\s+", " ", t).strip()
    return t


# ------------------------------------------------------------ TTS
_kokoro = None


def _get_kokoro():
    global _kokoro
    if _kokoro is None:
        from kokoro_onnx import Kokoro
        _kokoro = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"), os.path.join(MODELS, "voices-v1.0.bin"))
    return _kokoro


def tts_cache_path(text, cache_dir):
    h = hashlib.sha1(("af_heart|1.08|" + text).encode()).hexdigest()[:16]
    return os.path.join(cache_dir, h + ".wav")


def synth_text(text, cache_dir):
    os.makedirs(cache_dir, exist_ok=True)
    p = tts_cache_path(text, cache_dir)
    if os.path.exists(p):
        return p
    k = _get_kokoro()
    s, sr = k.create(text, voice="af_heart", speed=1.08, lang="en-us")
    s = np.asarray(s, np.float32)
    sil = np.zeros(int(0.04 * sr), np.float32)
    s = np.concatenate([sil, s, sil])
    tmp = p + ".tmp.wav"
    sf.write(tmp, s, sr)
    os.replace(tmp, p)
    return p


def wav_duration(p):
    i = sf.info(p)
    return i.frames / i.samplerate


def load_wav48(p):
    s, sr = sf.read(p, dtype="float32")
    if s.ndim > 1:
        s = s.mean(1)
    if sr != SR:
        s = signal.resample_poly(s, SR, sr).astype(np.float32)
    return s


# ------------------------------------------------------------ SFX
def _env(n, a=0.005, d=0.1, sr=SR):
    t = np.arange(n) / sr
    return np.minimum(t / a, 1) * np.exp(-t / d)


def _bp(x, lo, hi, order=2):
    sos = signal.butter(order, [lo, hi], "band", fs=SR, output="sos")
    return signal.sosfilt(sos, x)


def sfx_whoosh(dur=0.55, seed=3):
    n = int(dur * SR)
    rng = np.random.default_rng(seed)
    noise = rng.normal(0, 1, n)
    out = np.zeros(n)
    t = np.linspace(0, 1, n)
    centers = [300, 600, 1200, 2400, 4800]
    for i, c in enumerate(centers):
        band = _bp(noise, c * 0.6, c * 1.5)
        peak = 0.25 + 0.12 * i
        g = np.exp(-((t - peak) ** 2) / (2 * 0.12 ** 2))
        out += band * g
    out *= np.sin(np.pi * np.clip(t, 0, 1)) ** 0.7
    out /= np.abs(out).max() + 1e-9
    return (out * 0.55).astype(np.float32)


def sfx_pop():
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    f = 700 * np.exp(-t * 14) + 260
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * _env(n, 0.002, 0.03)
    return (x * 0.35).astype(np.float32)


def sfx_ding():
    n = int(1.1 * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 1318.5 * t) * 0.6 + np.sin(2 * np.pi * 1975.5 * t) * 0.35
         + np.sin(2 * np.pi * 2637 * t) * 0.15) * _env(n, 0.003, 0.28)
    return (x * 0.42).astype(np.float32)


def sfx_tick(high=False):
    n = int(0.07 * SR)
    t = np.arange(n) / SR
    f = 1500 if high else 1000
    x = np.sin(2 * np.pi * f * t) * _env(n, 0.001, 0.012)
    return (x * 0.5).astype(np.float32)


def sfx_go():
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f, s in ((660, 0.0), (990, 0.12)):
        i = int(s * SR)
        m = n - i
        tt = np.arange(m) / SR
        x[i:] += np.sin(2 * np.pi * f * tt) * _env(m, 0.004, 0.15)
    return (x * 0.4).astype(np.float32)


SFX = {"whoosh": sfx_whoosh, "pop": sfx_pop, "ding": sfx_ding, "tick": sfx_tick,
       "tickhi": lambda: sfx_tick(True), "go": sfx_go}
_sfx_cache = {}


def get_sfx(name):
    if name not in _sfx_cache:
        _sfx_cache[name] = SFX[name]()
    return _sfx_cache[name]


# ------------------------------------------------------------ lo-fi beat
def lofi_loop(bpm=84, bars=8, seed=7):
    rng = np.random.default_rng(seed)
    beat = 60 / bpm
    bar = beat * 4
    total = int(bar * bars * SR)
    out = np.zeros(total)

    def midi(m):
        return 440 * 2 ** ((m - 69) / 12)

    def place(x, at):
        i = max(0, int(at * SR))
        j = min(total, i + len(x))
        if i < total:
            out[i:j] += x[:j - i]

    # chord progression (8 bars): Dm9 G13 Cmaj9 Am9 | Fmaj9 Em7 Dm9 G13
    chords = [[50, 57, 60, 64, 67], [43, 53, 59, 64, 69], [48, 55, 59, 62, 67], [45, 55, 60, 64, 67],
              [41, 55, 60, 64, 67], [40, 55, 59, 62, 67], [50, 57, 60, 64, 67], [43, 53, 59, 64, 69]]
    bass_roots = [38, 31, 36, 33, 29, 28, 38, 31]

    def epiano(m, dur):
        n = int(dur * SR)
        t = np.arange(n) / SR
        f = midi(m)
        x = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2 * f * t * 1.002) * np.exp(-t * 3) \
            + 0.15 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 6)
        x += 0.5 * np.sin(2 * np.pi * f * 1.004 * t)  # detune warmth
        x *= _env(n, 0.008, 0.9)
        x *= 1 + 0.08 * np.sin(2 * np.pi * 4.5 * t)  # tremolo
        return x

    for b in range(bars):
        t0 = b * bar
        ch = chords[b]
        # comp: two hits per bar, slight swing + humanisation
        for hit, off in enumerate((0.0, 1.5 * beat + 0.04)):
            for k, m in enumerate(ch):
                place(epiano(m, 2.2) * (0.05 if hit == 0 else 0.035), t0 + off + k * 0.012 + rng.normal(0, 0.004))
        # bass
        r = bass_roots[b]
        for off, dur in ((0, 1.4 * beat), (2.5 * beat, 1.0 * beat), (3.25 * beat, 0.6 * beat)):
            n = int(dur * SR)
            t = np.arange(n) / SR
            x = np.sin(2 * np.pi * midi(r) * t) * _env(n, 0.01, dur * 0.7) * 0.2
            place(x, t0 + off)
        # drums
        for beat_i in range(4):
            tb = t0 + beat_i * beat
            if beat_i in (0,) or (beat_i == 2 and b % 2 == 1):
                n = int(0.3 * SR)
                t = np.arange(n) / SR
                f = 50 + 90 * np.exp(-t * 30)
                kick = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.001, 0.12) * 0.55
                place(kick, tb + rng.normal(0, 0.004))
            if beat_i in (1, 3):
                n = int(0.25 * SR)
                t = np.arange(n) / SR
                nz = _bp(rng.normal(0, 1, n), 1500, 7000) * _env(n, 0.001, 0.07)
                tone = np.sin(2 * np.pi * 190 * t) * _env(n, 0.001, 0.05)
                place((nz * 0.28 + tone * 0.2), tb + 0.012 + rng.normal(0, 0.005))
        for s16 in range(8):  # swung 8ths hats
            tb = t0 + s16 * beat / 2 + (0.18 * beat / 2 if s16 % 2 else 0)
            n = int(0.06 * SR)
            hat = _bp(rng.normal(0, 1, n), 6000, 12000) * _env(n, 0.001, 0.018)
            place(hat * (0.07 + 0.05 * rng.random()), tb + rng.normal(0, 0.003))
    # vinyl crackle + hiss
    crack = np.zeros(total)
    idx = rng.integers(0, total, int(total / SR * 11))
    crack[idx] = rng.normal(0, 1, len(idx)) * rng.uniform(0.2, 1, len(idx))
    crack = signal.sosfilt(signal.butter(2, 3000, "high", fs=SR, output="sos"), crack)
    hiss = signal.sosfilt(signal.butter(2, [2000, 9000], "band", fs=SR, output="sos"), rng.normal(0, 1, total))
    out = out + crack * 0.03 + hiss * 0.0035
    # warm lowpass + soft saturation
    out = signal.sosfilt(signal.butter(2, 5200, "low", fs=SR, output="sos"), out)
    out = np.tanh(out * 1.6) / 1.6
    # loop-safe fade at seam
    f = int(0.02 * SR)
    out[:f] *= np.linspace(0, 1, f)
    out[-f:] *= np.linspace(1, 0, f)
    return (out / (np.abs(out).max() + 1e-9) * 0.9).astype(np.float32)


def moving_avg(x, n):
    c = np.cumsum(np.insert(x, 0, 0.0))
    return (c[n:] - c[:-n]) / n


def duck_envelope(voice, depth=0.62, win=0.18, attack=0.05, release=0.45):
    env = np.abs(voice)
    n = int(win * SR)
    pad = np.concatenate([np.zeros(n // 2), env, np.zeros(n - n // 2)])
    sm = moving_avg(pad, n)[:len(voice)]
    on = np.clip(sm / 0.012, 0, 1)
    # asymmetric smoothing via cumulative approach: attack/release by running max w/ decay (vectorised via lfilter)
    a = np.exp(-1 / (attack * SR))
    r = np.exp(-1 / (release * SR))
    # release smoothing using lfilter on max-hold: approximate with one-pole lowpass of different taus
    fast = signal.lfilter([1 - a], [1, -a], on)
    slow = signal.lfilter([1 - r], [1, -r], on)
    e = np.maximum(fast, slow)
    return 1 - depth * np.clip(e, 0, 1)


def mix_audio(timeline_total, voice_events, sfx_events, with_beat, out_wav):
    """voice_events: [(t, wavpath)], sfx_events: [(t, name)]"""
    n = int((timeline_total + 1.0) * SR)
    voice = np.zeros(n, np.float32)
    for t, p in voice_events:
        s = load_wav48(p)
        i = int(t * SR)
        j = min(n, i + len(s))
        voice[i:j] += s[:j - i]
    sfx = np.zeros(n, np.float32)
    for t, name in sfx_events:
        s = get_sfx(name)
        i = int(t * SR)
        j = min(n, i + len(s))
        if i < n:
            sfx[i:j] += s[:j - i]
    mix = voice * 1.0 + sfx * 0.8
    if with_beat:
        loop = lofi_loop()
        reps = int(np.ceil(n / len(loop)))
        beat = np.tile(loop, reps)[:n].copy()
        beat *= duck_envelope(voice)
        fi, fo = int(2.0 * SR), int(3.0 * SR)
        beat[:fi] *= np.linspace(0, 1, fi)
        end = int((timeline_total) * SR)
        beat[max(0, end - fo):end] *= np.linspace(1, 0, min(fo, end))
        beat[end:] = 0
        mix = mix + beat * 0.16
    mix = np.clip(mix, -1.5, 1.5)
    st = np.stack([mix, mix], 1)
    sf.write(out_wav, st, SR)
    return out_wav

"""Mix audio (dialogue + original music bed + SFX), build word-highlight captions, encode MP4.

Usage: python finish.py <frames_dir> <fps_of_frames> <out.mp4>
"""
import re, json, os, subprocess, sys
import numpy as np, soundfile as sf, skia

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "build")
frames, ffps, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
T = json.load(open(os.path.join(B, "timing.json")))
SH = json.load(open(os.path.join(B, "shots.json")))
SR = 48000
DUR = T["duration"]
N = int(DUR * SR)
rng = np.random.default_rng(3)

# ---------------------------------------------------------------- dialogue
d, sr = sf.read(os.path.join(B, "dialogue.wav"))
d = np.interp(np.arange(N) / SR, np.arange(d.size) / sr, d)

# ---------------------------------------------------------------- original music bed: a different track per episode (music.py)
from music import make_music
t = np.arange(N) / SR
_ep = os.environ.get("EPISODE")
SEED = json.load(open(_ep, encoding="utf-8"))["id"] if _ep and os.path.exists(_ep) else T["lines"][0]["text"]
music = make_music(DUR, SEED, SR)[:N]
music = np.pad(music, (0, N - music.size))
# fade in/out and duck under speech
fade = np.minimum(1, t / 1.0) * np.minimum(1, (DUR - t) / 1.2)
duck = np.ones(N)
for ln in T["lines"]:
    a, b = int((ln["start"] - 0.15) * SR), int((ln["end"] + 0.15) * SR)
    duck[max(0, a):min(N, b)] = 0.35
k = int(0.12 * SR); duck = np.convolve(duck, np.ones(k) / k, mode="same")
music *= fade * duck * 0.55

# ---------------------------------------------------------------- SFX: pops on holo elements, whoosh on cuts
sfx = np.zeros(N)
for p in SH["pops"]:
    s0 = int(p * SR); L = int(0.12 * SR); tt = np.arange(L) / SR
    blip = np.sin(2 * np.pi * (500 + 900 * tt / 0.12) * tt) * np.exp(-tt * 35) * 0.16
    sfx[s0:s0 + L] += blip[: max(0, min(L, N - s0))]
for tc, _ in SH["shots"][1:]:
    s0 = int((tc - 0.12) * SR); L = int(0.3 * SR)
    w = rng.standard_normal(L); w = np.convolve(w, np.ones(40) / 40, mode="same")
    env = np.sin(np.linspace(0, np.pi, L)) ** 2 * 0.05
    sfx[s0:s0 + L] += (w * env)[: max(0, min(L, N - s0))]

mix = d * 0.95 + music + sfx
mix = mix / max(1.0, np.abs(mix).max() / 0.95)
wav = os.path.join(B, "mix.wav"); sf.write(wav, np.stack([mix, mix], 1), SR)

# ---------------------------------------------------------------- captions (ASS, word highlight)
def ts(x):
    x = max(0, x); h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"

LONG = os.environ.get("FORMAT") == "long"
OUTW, OUTH = (1920, 1080) if LONG else (1080, 1920)
WORD_SEP = " \\h"  # a normal + a hard space: keeps a clear gap between outlined words
ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {OUTW}", f"PlayResY: {OUTH}", "WrapStyle: 2", "",
       "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       "Style: Cap,Lilita One,82,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,5,2,2,60,60,330,1",
       "Style: Who,Lilita One,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,2,0,1,5,0,2,60,60,450,1",
       "Style: Hook,Lilita One,84,&H0037D6FF,&H0037D6FF,&H00402D1F,&H96000000,1,0,0,0,100,100,0,0,1,9,4,8,70,70,215,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
if LONG:  # widescreen: smaller captions, centred under the board on the left
    ass = [l.replace("Style: Cap,Lilita One,82,", "Style: Cap,Lilita One,74,").replace(",1,5,2,2,60,60,330,1", ",1,4,2,2,40,800,24,1") for l in ass]
HL = {"DAD": "&H00FFC04F&", "TEEN": "&H0000D6FF&", "MIA": "&H0097DC3D&", "LEO": "&H0000D6FF&"}  # BGR
for ln in T["lines"]:
    words = []
    for w in ln["words"]:
        if words and words[-1][0] == "Curio" and w[0].lower().startswith("kids"):
            words[-1] = ["CurioKids", words[-1][1], w[2]]
        else:
            words.append(list(w))
    from caption_layout import caption_chunks
    doodle_caps = os.environ.get("DOODLE") == "1"
    cap_size = 96 if doodle_caps else (74 if LONG else 82)
    cap_font_name = "PatrickHand-Regular.ttf" if doodle_caps else "LilitaOne-Regular.ttf"
    cap_font_path = os.path.join(os.path.dirname(HERE), "fonts", cap_font_name)
    cap_typeface = skia.Typeface.MakeFromFile(cap_font_path)
    cap_font = skia.Font(cap_typeface, cap_size) if cap_typeface else None
    def _measure_caption(text):
        return cap_font.measureText(text) if cap_font else len(text) * cap_size * 0.58
    horizontal_margins = 840 if LONG else 120
    max_caption_width = OUTW - horizontal_margins - 48
    chunks = caption_chunks(words, _measure_caption, max_caption_width, max_words=3)
    for ci, ch in enumerate(chunks):
        c_end = chunks[ci + 1][0][1] if ci + 1 < len(chunks) else ln["end"] + 0.25
        for wi, w in enumerate(ch):
            a = w[1] if wi else (ch[0][1] if ci else ch[0][1] - 0.05)
            b = ch[wi + 1][1] if wi + 1 < len(ch) else c_end
            parts = []
            for wj, w2 in enumerate(ch):
                txt = w2[0] if w2[0] == "CurioKids" else w2[0].upper()
                if wj == wi:
                    parts.append(f"{{\\c{HL.get(ln['speaker'], '&H0000D6FF&')}\\fscx108\\fscy108}}{txt}{{\\c&H00FFFFFF&\\fscx100\\fscy100}}")
                else:
                    parts.append(txt)
            pop = "{\\fad(40,0)}" if wi == 0 else ""
            ass.append(f"Dialogue: 0,{ts(a)},{ts(b)},Cap,,0,0,0,,{pop}{WORD_SEP.join(parts)}")
# --- opening hook: the episode's question in big bold letters for the first ~2.3 s (stops viewers scrolling past)
def _hook_text():
    try:
        ep_ = json.load(open(_ep, encoding="utf-8")) if _ep and os.path.exists(_ep) else {}
    except Exception:
        ep_ = {}
    h = ep_.get("hook")
    if T.get("lang") == "es":  # Spanish version: hook from es.json, else the first Spanish question
        try:
            h = json.load(open(os.path.join(os.path.dirname(_ep), "es.json"), encoding="utf-8")).get("hook")
        except Exception:
            h = None
    if not h:
        first = (T["lines"][0]["text"] if T["lines"] else "").strip()
        q = [s_ for s_ in re.split(r"(?<=[?!.])\s+", first) if s_.endswith("?")]
        h = q[-1] if q else (ep_.get("cover_text") or "")
        h = re.sub(r"^(m[ií]a|le[oó]|dad|pap[aá]|teen|hey|oye)[, ]+", "", h, flags=re.I).strip()
        if "¿" in h: h = h[h.index("¿"):]  # Spanish: the question starts at its opening mark
    h = h.strip()
    if not h or len(h) > 60: return None
    k = 1 if h[0] in "¿¡" and len(h) > 1 else 0
    return h[:k] + h[k].upper() + h[k + 1:]
_hk = _hook_text()
if _hk:
    try:  # kids glass card: the card is empty for the first 2.3 s, so the hook sits in its middle (not over the board)
        _in_card = json.load(open(os.path.join(B, "shots.json"))).get("hook_in_card")
    except Exception:
        _in_card = False
    _pos = "{\\an8\\pos(%d,%d)}" % (OUTW // 2, 60 if LONG else (440 if _in_card else 215))
    _hu = _hk.upper()
    if len(_hu) > 20:  # two balanced lines, so long questions never run off the screen
        _w = _hu.split(); _best = min(range(1, len(_w)), key=lambda k: abs(len(" ".join(_w[:k])) - len(" ".join(_w[k:]))))
        _hu = " ".join(_w[:_best]) + "\\N" + " ".join(_w[_best:])
    _fs = 84 if len(_hk) <= 34 else 70
    ass.append(f"Dialogue: 1,{ts(0.0)},{ts(2.3)},Hook,,0,0,0,,{_pos}{{\\fs{_fs}\\fad(0,300)\\t(0,180,\\fscx112\\fscy112)\\t(180,360,\\fscx100\\fscy100)}}{_hu}")
if doodle_caps:
    ass = [l.replace("Style: Cap,Lilita One,82,", "Style: Cap,Patrick Hand,96,").replace("Style: Cap,Lilita One,74,", "Style: Cap,Patrick Hand,96,") for l in ass]
assf = os.path.join(B, "captions.ass"); open(assf, "w").write("\n".join(ass) + "\n")

# ---------------------------------------------------------------- encode
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(ffps), "-pattern_type", "glob", "-i", os.path.join(frames, "f*.png"),
       "-i", wav, "-vf", f"scale={OUTW}:{OUTH}:flags=lanczos,fps=24,ass={assf}:fontsdir={os.path.join(os.path.dirname(HERE), 'fonts')}",
       "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p", "-profile:v", "high",
       "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out]
subprocess.run(cmd, check=True)
print("OK", out)

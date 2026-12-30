"""Turn a simple text script (scripts/*.txt) into an episode (custom/<id>/episode.json, + hi.json for Hindi).

    python pipeline/script2episode.py scripts/bees.txt            # check + convert (prints problems, exit 1 if any)
    python pipeline/script2episode.py scripts/bees.txt --check    # check only

The format is explained in scripts/README.md (and docs/SCRIPT_GUIDE.md). Shared by both channels: the channel is
detected from the repo (kids: MIA/LEO/DAD, AInation: DAD/TEEN).
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIDS = os.path.exists(os.path.join(ROOT, "library")) or "curio" in ROOT.lower()
CH = {
    True: dict(cast={"MIA", "LEO", "DAD"}, host="MIA",
               cta="Ask a grown-up to subscribe to The Curio Kids Club for more fun, and share this with a friend!",
               cta_hi="और मज़ेदार बातों के लिए किसी बड़े से द क्यूरियो किड्स क्लब को सब्सक्राइब करने और दोस्तों के साथ शेयर करने को कहो!",
               tagline="The CurioKids Club: short, curious answers to kids' big questions. Subscribe: https://www.youtube.com/@CurioKidsClub",
               hashtags=["#KidsLearning", "#FunFacts", "#Shorts"]),
    False: dict(cast={"DAD", "TEEN"}, host="TEEN",
                cta="Subscribe to AI Nation Studio, and share this with a friend!",
                cta_hi=None,
                tagline="AInation Studio — AI, explained simply. Subscribe: https://www.youtube.com/@AI.nationstudio",
                hashtags=["#AI", "#AIExplained", "#Shorts"]),
}[KIDS]
TAGS_OK = ("laugh", "chuckle", "gasp", "sigh", "cough")
EMOJI = {  # keyword -> picture, for boards the script didn't specify
    "grass": "🌾", "lawn": "🌾", "hay": "🌾", "nest": "🪺", "bed": "🛏️", "pillow": "🛏️", "milk": "🥛", "kitten": "🐱", "puppy": "🐶",
    "paw": "🐾", "paws": "🐾", "biscuit": "🍪", "cookie": "🍪", "hug": "🤗", "love": "❤️", "sleep": "😴", "nap": "😴",
    "cat": "🐱", "dog": "🐶", "bee": "🐝", "honey": "🍯", "flower": "🌸", "tree": "🌳", "leaf": "🍃", "seed": "🌱", "plant": "🌱",
    "sun": "☀️", "moon": "🌙", "star": "⭐", "planet": "🪐", "earth": "🌍", "rain": "🌧️", "cloud": "☁️", "snow": "❄️",
    "rainbow": "🌈", "water": "💧", "ocean": "🌊", "sea": "🌊", "fish": "🐟", "whale": "🐋", "shark": "🦈", "bird": "🐦",
    "owl": "🦉", "penguin": "🐧", "elephant": "🐘", "lion": "🦁", "tiger": "🐯", "giraffe": "🦒", "zebra": "🦓", "monkey": "🐒",
    "frog": "🐸", "snake": "🐍", "turtle": "🐢", "dinosaur": "🦕", "butterfly": "🦋", "spider": "🕷️", "ant": "🐜",
    "heart": "❤️", "brain": "🧠", "eye": "👀", "eyes": "👀", "ear": "👂", "ears": "👂", "nose": "👃", "mouth": "👄",
    "tooth": "🦷", "teeth": "🦷", "bone": "🦴", "bones": "🦴", "muscle": "💪", "muscles": "💪", "hand": "✋", "sleep": "😴",
    "food": "🍎", "apple": "🍎", "banana": "🍌", "milk": "🥛", "pizza": "🍕", "cookie": "🍪", "ice": "🧊", "fire": "🔥",
    "volcano": "🌋", "mountain": "⛰️", "rocket": "🚀", "space": "🚀", "astronaut": "🚀", "car": "🚗", "train": "🚂",
    "plane": "✈️", "airplane": "✈️", "boat": "⛵", "ship": "🚢", "bike": "🚲", "music": "🎵", "book": "📚", "school": "🏫",
    "clock": "⏰", "time": "⏰", "light": "💡", "idea": "💡", "magnet": "🧲", "science": "🔬", "germ": "🦠", "germs": "🦠",
    "soap": "🧼", "robot": "🤖", "ai": "🤖", "computer": "💻", "phone": "📱", "chat": "💬", "chatbot": "💬", "email": "📧",
    "money": "💰", "lock": "🔒", "password": "🔑", "data": "📊", "picture": "🖼️", "image": "🖼️", "video": "🎬",
    "game": "🎮", "ball": "⚽", "gift": "🎁", "party": "🎉", "smile": "😊", "happy": "😊", "sad": "😢", "laugh": "😂",
    "joke": "😂", "question": "❓", "search": "🔍", "map": "🗺️", "world": "🌍", "home": "🏠", "family": "🏠",
}


HEAD_KEYS = ("SCENE", "PHOTO", "TITLE_BOARD", "TITLE_HI", "TITLE_ES", "TITLE", "COVER", "COVER_ES", "DESCRIPTION_HI", "DESCRIPTION_ES", "DESCRIPTION", "HASHTAGS", "TAGS", "BOARD", "BACKDROP")


def from_pasted(text):
    """A script pasted into the Run-workflow 'script' box arrives as ONE line (GitHub drops the line breaks).
    Put each 'KEY:' / 'NAME:' and the '---' back on its own line."""
    keys = sorted(set(HEAD_KEYS) | set(CH["cast"]) | {"HI", "ES"}, key=len, reverse=True)
    t = text.replace("\r", "")
    t = re.sub(r"\s*-{3,}\s*", "\n---\n", t, count=1)
    alt = "|".join(keys)
    t = re.sub(r"(" + alt + r")\s*:", lambda m: "\n" + m.group(1) + ":", t)  # CAPITAL names, even glued to the previous word
    t = re.sub(r"(?i)(?<![A-Za-z0-9_])(" + alt + r")\s*:", lambda m: "\n" + m.group(1).upper() + ":", t)  # 'Teen:' / 'dad:' 
    return "\n".join(l.strip() for l in t.split("\n") if l.strip()) + "\n"


def parse(text):
    """-> (headers dict, lines list of dict(who, text, hint, hi, ln)), problems list"""
    head, lines, probs, body = {}, [], [], False
    for n, raw in enumerate(text.splitlines(), 1):
        s = raw.strip()
        if not s or s.startswith("#"): continue
        if s.startswith("---"): body = True; continue
        m = re.match(r"^([A-Za-z_ ]+?)\s*:\s*(.*)$", s)
        if not m:
            probs.append(f"line {n}: not understood - expected 'NAME: text' (e.g. 'MIA: Hello!'): {s[:60]}"); continue
        key, val = m.group(1).strip().upper().replace(" ", "_"), m.group(2).strip()
        if not body and key in ("TITLE", "COVER", "DESCRIPTION", "HASHTAGS", "TAGS", "TITLE_BOARD", "TITLE_HI", "DESCRIPTION_HI", "TITLE_ES", "DESCRIPTION_ES", "COVER_ES", "BACKDROP"):
            head[key] = val; continue
        body = True
        if key in ("PHOTO", "SCENE"):
            if not lines:
                probs.append(f"line {n}: {key}: must follow the dialogue line it belongs to"); continue
            target_key = "photo" if key == "PHOTO" else "scene"
            if lines[-1].get(target_key):
                probs.append(f"line {n}: only one {key}: directive is allowed per dialogue line"); continue
            try:
                board = json.loads(val)
                if not isinstance(board, dict):
                    raise ValueError("expected a JSON object")
                if key == "PHOTO":
                    if board.get("type") != "photo" or not board.get("query") or not isinstance(board.get("pin"), dict) or not board["pin"].get("url"):
                        raise ValueError("expected a photo board with query and pinned image URL")
                    cue = board.get("cue", "")
                    if cue and cue.lower() not in lines[-1]["text"].lower():
                        raise ValueError(f"cue '{cue}' is not present in the preceding dialogue line")
                else:
                    if board.get("type") not in ("flow", "transform", "lifecycle", "water_cycle", "plant_growth"):
                        raise ValueError("unsupported scene type")
                    items = board.get("items", [])
                    if board.get("type") == "flow" and not 2 <= len(items) <= 4:
                        raise ValueError("flow scenes need 2 to 4 items")
                    for item in items:
                        cue = str(item.get("cue", ""))
                        if not item.get("label") or not item.get("icon") or not cue:
                            raise ValueError("every scene item needs icon, label and cue")
                        if cue.lower() not in lines[-1]["text"].lower():
                            raise ValueError(f"scene cue '{cue}' is not present in the preceding dialogue line")
                lines[-1][target_key] = board
            except (ValueError, json.JSONDecodeError) as exc:
                probs.append(f"line {n}: invalid {key}: {exc}")
            continue
        if key in ("HI", "ES"):
            lang = key.lower()
            if not lines: probs.append(f"line {n}: 'HI:' must come right after the English line it translates"); continue
            if lines[-1][lang]: probs.append(f"line {n}: two {key}: lines for one dialogue line"); continue
            lines[-1][lang] = val; continue
        if key not in CH["cast"]:
            probs.append(f"line {n}: speaker '{key}' is not a character of this channel (use {', '.join(sorted(CH['cast']))})"); continue
        txt, hint = (val.split("|", 1) + [""])[:2]
        lines.append(dict(who=key, text=txt.strip(), hint=hint.strip(), hi="", es="", photo=None, scene=None, ln=n))
    return head, lines, probs


def _short(s, n=60):
    """Board subtitle: no emoji, cut only between words (never mid-word), '…' when shortened."""
    import unicodedata  # drop emoji/symbols only (keeps Hindi vowel signs)
    s = "".join(ch for ch in s if not (unicodedata.category(ch) in ("So", "Sk") or ch in "\u200d\ufe0f→➜➡")).strip()
    s = re.sub(r"\s{2,}", " ", s)
    if len(s) <= n: return s
    return s[:n].rsplit(" ", 1)[0].rstrip(" ,:;-") + "…"


for _w, _key in (("grass", "w_grass"), ("lawn", "w_grass")):  # our own 3D icon wins once the weekly art run has made it
    if os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "icons_house", _key + ".webp")):
        EMOJI[_w] = "house:" + _key


def plain_emoji(e):
    """Combined emoji can't be drawn (🦸‍♂️ = 🦸 + invisible joiner + ♂️, 👨‍👩‍👧, 👍🏽 skin tones): keep the first, plain part.
    Added 2026-11-22 after a trend Short failed on '🦸\u200d♂️'."""
    if not e or e.startswith(("img:", "house:", "w_")): return e
    e = e.split("\u200d")[0]                                   # zero-width joiner: keep the first picture
    e = "".join(ch for ch in e if not 0x1F3FB <= ord(ch) <= 0x1F3FF)  # skin-tone modifiers
    return e or "💡"


def icon_of(s):
    m = re.match(r"^(img:\S+|[^\w\s\"'(),.!?;:-]+)\s*(.*)$", s.strip())
    return (plain_emoji(m.group(1)), m.group(2).strip()) if m else (None, s.strip())


def auto_icon(text):
    for w in re.findall(r"[a-z]+", text.lower()):
        if w in EMOJI: return EMOJI[w], w
        if w.endswith("s") and w[:-1] in EMOJI: return EMOJI[w[:-1]], w
    return None, None


def cue_for(hint_text, line_text):
    words = [w.lower().strip(".,!?'\"…;:") for w in line_text.split()]
    for h in re.findall(r"[A-Za-z']{3,}", hint_text):
        if any(w.startswith(h.lower()) for w in words): return h.lower()
    return None


def build(path):
    head, lines, probs = parse(open(path, encoding="utf-8").read())
    title = head.get("TITLE", "")
    if not title: probs.append("TITLE: is missing (first line, e.g. 'TITLE: How Do Bees Make Honey? 🐝')")
    elif len(title) > 70: probs.append(f"TITLE is {len(title)} characters - keep it to 70")
    if not lines: probs.append("no dialogue lines found (after '---', lines like 'LEO: ...')")
    if probs: return None, None, None, probs
    cast = list(dict.fromkeys(l["who"] for l in lines))
    if len(cast) > 2: probs.append(f"use 1 or 2 characters per video (found {', '.join(cast)})")
    # call-to-action: added automatically if the last line has none
    if not re.search(r"subscrib|follow", lines[-1]["text"], re.I):
        who = CH["host"] if CH["host"] in cast else cast[-1]
        lines.append(dict(who=who, text=CH["cta"], hint="", hi=CH["cta_hi"] or "", es="Pídele a un adulto que se suscriba a The Curio Kids Club para descubrir más cosas.", ln=0, auto=True))
    if not 9 <= len(lines) <= 16:
        probs.append(f"{len(lines)} dialogue lines (incl. the Subscribe line) - use 9 to 16 (best 11-14)")
    use_hi = any(l["hi"] for l in lines if not l.get("auto"))
    use_es = any(l["es"] for l in lines if not l.get("auto"))
    for l in lines:
        t = l["text"]; where = f"line {l['ln']}" if l["ln"] else "Subscribe line"
        if not t: probs.append(f"{where}: empty text")
        if len(t) > 230: probs.append(f"{where}: {len(t)} characters - split it into two lines (max 230)")
        bad = [x for x in re.findall(r"\[([^\]]*)\]", t) if x.lower() not in TAGS_OK]
        if bad: probs.append(f"{where}: unknown sound tag [{bad[0]}] - use [laugh] [chuckle] [gasp] [sigh] [cough]")
        if l["hint"]:
            ic, ht = icon_of(l["hint"].split(";")[0])
            if not ic: probs.append(f"{where}: picture hint must start with an emoji, e.g. '| 🐝 Busy bees'")
            if len(ht) > 32: probs.append(f"{where}: board text '{ht[:20]}…' is {len(ht)} characters - max 32 (about 5 words)")
        if use_hi and not l["hi"]: probs.append(f"{where}: Hindi line missing - add 'HI: ...' after it (all lines need one, or none)")
        if use_es and not l["es"]: probs.append(f"{where}: Spanish line missing - add 'ES: ...' after it (all lines need one, or none)")
    if use_hi and not KIDS: probs.append("Hindi (HI:) lines are only supported on the kids channel")
    if use_es and not KIDS: probs.append("Spanish (ES:) lines are only supported on the kids channel")
    if use_hi and not head.get("TITLE_HI"): probs.append("TITLE_HI: is missing (needed for the Hindi version)")
    if use_es and not head.get("TITLE_ES"): probs.append("TITLE_ES: is missing (needed for the Spanish version)")
    words = sum(len(re.sub(r"\[[^\]]*\]", "", l["text"]).split()) for l in lines)
    est = words / 2.6 + len(lines) * 0.75 + 1.5
    if est > 170: probs.append(f"too long: about {words} words ≈ {est:.0f} s - keep under ~180 words (Shorts max 180 s)")
    if est < 22: probs.append(f"too short: about {words} words ≈ {est:.0f} s - write at least ~50 words")
    if probs: return None, None, None, probs
    # ---------------------------------------------------------------- episode
    q = re.sub(r"\s*(fun facts for kids|explained simply)\s*$", "", re.sub(r"[^\w\s?!',.:-]", "", title), flags=re.I).strip(" |-")
    if "?" in q: q = q[:q.index("?") + 1]  # the board shows just the question
    q = re.sub(r"\s{2,}", " ", q)
    from visual_planner import plan_board
    plant_topic = KIDS and bool(re.search(r"\b(seed|germin|sprout|plant growth)\w*\b", title + " " + " ".join(x["text"] for x in lines), re.I))
    eps = []; last_board = -9
    for i, l in enumerate(lines):
        e = {"who": l["who"], "text": l["text"]}
        if l.get("scene"):
            e["board"] = dict(l["scene"])
            last_board = i
        elif l.get("photo"):
            e["board"] = dict(l["photo"])
            last_board = i
        elif l["hint"] or i == 0:
            if l["hint"]:
                main, _, sub = l["hint"].partition(";"); ic, ht = icon_of(main)
            else:
                ic, ht, sub = None, q, ""
            if i == 0 and head.get("TITLE_BOARD") and "->" in head["TITLE_BOARD"]:
                a, b = [icon_of(x) for x in head["TITLE_BOARD"].split("->", 1)]
                e["board"] = {"type": "title", "left": {"icon": a[0] or "❓", "label": _short(a[1].upper(), 28)},
                              "right": {"icon": b[0] or "💡", "label": _short(b[1].upper(), 28)}, "subtitle": _short(q), "mid": "→"}
            else:
                planned = None if l["hint"] or (i == 0 and head.get("TITLE_BOARD") and "->" in head["TITLE_BOARD"]) else plan_board(l["text"], title, auto_icon, kids=KIDS)
                if planned:
                    e["board"] = planned
                else:
                    ic = ic or auto_icon(l["text"] + " " + title)[0] or "❓"
                    e["board"] = {"type": "big", "icon": ic, "text": ht or q}
                    c = cue_for(ht, l["text"]) if ht else None
                    if c: e["board"]["cue"] = c
                    if sub.strip():
                        e["board"]["sub"] = sub.strip()[:32]; c2 = cue_for(sub, l["text"])
                        if c2: e["board"]["sub_cue"] = c2
            last_board = i
        elif i - last_board >= 3 and not l.get("auto") and not plant_topic:  # keep lifecycle scenes intact across their full explanation
            ic, w = auto_icon(l["text"])
            if ic:
                e["board"] = {"type": "big", "icon": ic, "text": w.capitalize() + "!", "cue": w}; last_board = i
        eps.append(e)
    if plant_topic:
        # One continuous lifecycle scene spans the whole explanation. Each stage is
        # cued by the dialogue line that actually explains it, not by a fixed timer.
        stage_specs = [
            ("Seed", "🌰", r"\b(seed|seeds)\b"),
            ("Roots", "🌱", r"\b(root|roots)\b"),
            ("Shoot", "🌿", r"\b(shoot|shoots|sprout|sprouts)\b"),
            ("Leaves", "🍃", r"\b(leaf|leaves)\b"),
            ("Plant", "🌳", r"\b(plant|tree|trees)\b"),
        ]
        first_scene = next((x.get("board") for x in eps if x.get("board", {}).get("type") == "plant_growth"), None)
        if first_scene is not None:
            staged = []
            search_from = 0
            for label, icon, pattern in stage_specs:
                hit = next(((j, re.search(pattern, lines[j]["text"], re.I)) for j in range(search_from, len(lines))
                            if re.search(pattern, lines[j]["text"], re.I)), None)
                item = {"label": label, "icon": icon}
                if hit:
                    item["cue"] = hit[1].group(1).lower()
                    item["cue_line"] = hit[0]
                    search_from = hit[0] + 1
                staged.append(item)
            first_scene["items"] = staged
    sid = "s-" + re.sub(r"[^a-z0-9]+", "-", os.path.splitext(os.path.basename(path))[0].lower()).strip("-")[:40]
    first_answer = next((l["text"] for l in lines[1:] if l["who"] != lines[0]["who"]), lines[0]["text"])
    tags = head.get("HASHTAGS", "").split() or [f"#{w.capitalize()}" for w in re.findall(r"[A-Za-z]{4,}", q)[:2]]
    ep = {"id": sid, "slug": sid[2:], "status": "ready", "source": os.path.relpath(path, ROOT), "title": title,
          "cover_text": head.get("COVER") or " ".join(re.findall(r"[A-Za-z']+", q)[-2:]).upper() + "?",
          "description": (head.get("DESCRIPTION") or first_answer) + "\n\n" + CH["tagline"],
          "hashtags": list(dict.fromkeys([h if h.startswith("#") else "#" + h for h in tags] + CH["hashtags"]))[:8],
          "tags": [t.strip() for t in head.get("TAGS", "").split(",") if t.strip()] or [q.lower()],
          "cast": cast, "lines": eps}
    if head.get("BACKDROP"):  # HD background picture (assets/art); without this line it is picked from the title
        bd = head["BACKDROP"].strip().lower().replace(" ", "_")
        names = sorted({f.rsplit("_", 1)[0] for f in os.listdir(os.path.join(ROOT, "assets", "art")) if f.endswith((".jpg", ".png"))}) \
            if os.path.isdir(os.path.join(ROOT, "assets", "art")) else []
        if bd != "none" and bd not in names:
            return None, None, None, [f"BACKDROP: '{head['BACKDROP']}' is not a picture (use one of: {', '.join(names)}, or none)"]
        ep["backdrop"] = bd
    hi = None
    if use_hi:
        hi = {"title_hi": head["TITLE_HI"], "description_hi": head.get("DESCRIPTION_HI") or lines[1]["hi"], "lines": [l["hi"] for l in lines]}
    es = None
    if use_es:
        def localize(board, spoken):
            import copy
            b = copy.deepcopy(board)
            words = re.findall(r"[\wáéíóúüñÁÉÍÓÚÜÑ]+", spoken, re.UNICODE)
            cue = next((w.lower() for w in words if len(w) >= 4), words[0].lower() if words else "")
            def walk(x):
                if isinstance(x, dict):
                    for k, v in list(x.items()):
                        if k in ("cue", "sub_cue"): x[k] = cue
                        elif k in ("text", "title", "label", "subtitle"): x[k] = _short(spoken, 42)
                        else: walk(v)
                elif isinstance(x, list):
                    for v in x: walk(v)
            walk(b); return b
        boards = {str(i): localize(e["board"], lines[i]["es"]) for i, e in enumerate(eps) if e.get("board") and i < len(lines)}
        es = {"title_es": head["TITLE_ES"], "description_es": head.get("DESCRIPTION_ES") or lines[1]["es"], "cover_text_es": head.get("COVER_ES") or "NAVIDAD", "lines": [l["es"] for l in lines], "boards": boards}
    return ep, hi, es, []


def convert(path, out_root=None):
    """Write custom/<id>/episode.json (+ hi.json). Returns (episode file, problems)."""
    ep, hi, es, probs = build(path)
    if probs: return None, probs
    d = os.path.join(out_root or os.path.join(ROOT, "custom"), ep["id"]); os.makedirs(d, exist_ok=True)
    f = os.path.join(d, "episode.json")
    json.dump(ep, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    hp = os.path.join(d, "hi.json")
    if hi: json.dump(hi, open(hp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    elif os.path.exists(hp): os.remove(hp)
    esp = os.path.join(d, "es.json")
    if es: json.dump(es, open(esp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    elif os.path.exists(esp): os.remove(esp)
    sys.path.insert(0, os.path.join(ROOT, "pipeline"))
    from validate_episode import check
    errs = check(f)
    if hi:
        from validate_episode import check_hi
        errs += check_hi(f)
    if es:
        from validate_episode import check_es
        errs += check_es(f)
    return f, ["episode check: " + e for e in errs]


if __name__ == "__main__":
    p = sys.argv[1]
    if "--check" in sys.argv:
        _, _, _, probs = build(p)
    else:
        f, probs = convert(p)
        if not probs: print("OK ->", os.path.relpath(f, ROOT))
    for x in probs: print("PROBLEM:", x)
    sys.exit(1 if probs else 0)

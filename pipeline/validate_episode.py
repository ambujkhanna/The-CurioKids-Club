"""Validate a The CurioKids Club episode JSON: schema, cast, scene types, icons, and that every cue word is in its line.

    python pipeline/validate_episode.py episodes/*/episode.json
"""
import json, os, sys

TYPES = {"letter", "count", "guess", "title", "big", "steps", "compare", "checklist", "summary", "poem", "gallery", "body", "cycle", "journey", "orbit",
         "lifecycle", "flow", "transform", "water_cycle", "plant_growth", "tiles", "timeline", "tokens", "road_scene", "picture", "photo", "clip", "blender"}  # picture = HD art board (pipeline/art.py)  # animated scenes (pipeline/scenes.py)
CAST = {"MIA", "LEO", "DAD"}
LEGACY_ICONS = {"chat", "robot", "check", "sun", "train", "doc", "lock", "target", "search", "calendar", "mail", "suitcase",
                "warn", "x", "user", "bulb", "shield", "coin", "eye", "book", "globe", "brain", "phone"}
LIMITS = {"steps": 5, "compare": 4, "checklist": 4, "summary": 4, "poem": 4, "gallery": 6, "cycle": 6, "journey": 5, "orbit": 4, "tokens": 6, "road_scene": 4}


def cues(sc):
    out = [sc.get("cue"), sc.get("sub_cue"), sc.get("caption_cue")]
    for key in ("items", "rows", "lines", "labels", "clues", "assets"):
        out += [it.get("cue") for it in sc.get(key, []) if isinstance(it, dict)]
    # (the guess answer's cue may be spoken in a later line; checked separately in check())
    for side in ("left", "right"):
        if isinstance(sc.get(side), dict):
            out += [it.get("cue") for it in sc[side].get("items", [])]
    for side in ("from", "to"):  # transform scene
        if isinstance(sc.get(side), dict): out.append(sc[side].get("cue"))
    return [c for c in out if c]


def icons(sc):
    out = [sc.get("icon"), sc.get("center"), sc.get("traveler")] + ([sc["answer"].get("icon")] if isinstance(sc.get("answer"), dict) else [])
    out += [it.get("icon") for it in sc.get("clues", []) if isinstance(it, dict)]
    for key in ("items", "rows", "lines"):
        out += [it.get("icon") for it in sc.get(key, []) if isinstance(it, dict)]
    for side in ("left", "right"):
        if isinstance(sc.get(side), dict):
            out.append(sc[side].get("icon"))
            out += [it.get("icon") for it in sc[side].get("items", [])]
    return [i for i in out if i]


def bad_icon(i):
    if "+" in i and len(i) > 2:  # combined picture "🦕+💤"
        return any(bad_icon(p.strip()) for p in i.split("+", 1))
    if i in LEGACY_ICONS: return False
    if i.startswith("house:"):  # force our house icon for an emoji (falls back to the emoji if the file is missing)
        return bad_icon(i[6:])
    if i.startswith("w_"):  # house-only icon (no emoji): assets/icons_house/<name>.webp
        return not os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "icons_house", i + ".webp"))
    if i.startswith("img:"):  # real illustration: must be in assets/IMAGE_INDEX.txt
        return i not in _INDEX()
    return i.isascii() or "\u200d" in i or len(i.replace("\ufe0f", "")) > 2  # one plain emoji; no joined (ZWJ) sequences


_IDX = None


def _INDEX():
    global _IDX
    if _IDX is None:
        import os
        f = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "IMAGE_INDEX.txt")
        _IDX = {l.split()[0] for l in open(f, encoding="utf-8") if l.strip()} if os.path.exists(f) else set()
    return _IDX


BODY_PARTS = {"brain", "head", "eyes", "ears", "nose", "mouth", "lungs", "heart", "stomach", "arm", "hand", "leg", "foot", "muscles", "skin", "bones"}


def check(path):
    ep = json.load(open(path, encoding="utf-8")); errs = []
    for k in ("id", "title", "description", "hashtags", "lines", "cast"):
        if not ep.get(k): errs.append(f"missing {k}")
    if errs: return errs
    if len(ep["title"]) > 70: errs.append("title > 70 chars")
    cast = ep["cast"]
    if not (1 <= len(cast) <= 2) or any(c not in CAST for c in cast) or len(set(cast)) != len(cast):
        errs.append(f"cast must be 1-2 of {sorted(CAST)}")
    long_ = "/long/" in "/" + path.replace("\\", "/")
    lo, hi = (25, 120) if long_ else (9, 16)
    if not lo <= len(ep["lines"]) <= hi: errs.append(f"{len(ep['lines'])} lines (aim for {'40-80' if long_ else '11-14'})")
    if long_ and sum(1 for l in ep["lines"] if l.get("chapter")) < 3: errs.append("long video needs at least 3 lines with a \"chapter\" title")
    if not ep["lines"][0].get("board"): errs.append("line 0 must start a board scene")
    for i, l in enumerate(ep["lines"]):
        if l.get("who") not in cast: errs.append(f"line {i}: who '{l.get('who')}' is not in cast {cast}")
        if len(l.get("text", "")) > 230: errs.append(f"line {i}: text too long (> 230 chars)")
        import re as _re
        if _re.search(r"\[(?!laugh\]|chuckle\]|gasp\]|sigh\]|cough\])[^\]]*\]", l.get("text", "")):
            errs.append(f"line {i}: unknown [tag] (use [laugh], [chuckle], [gasp], [sigh] or [cough])")
        l = dict(l, text=_re.sub(r"\s{2,}", " ", _re.sub(r"\[[a-z_ ]+\]", "", l.get("text", ""))).strip())
        words = [w.lower().strip(".,!?'\"…;:") for w in l["text"].split()]
        sc = l.get("board")
        if sc:
            if sc.get("type") not in TYPES: errs.append(f"line {i}: unknown board type {sc.get('type')}")
            if sc.get("type") in ("photo", "clip") and not (sc.get("query") or sc.get("art")): errs.append(f"line {i}: {sc['type']} board needs \"art\" (our picture) or \"query\" (what to search for)")
            if sc.get("type") == "picture" and not sc.get("art"): errs.append(f"line {i}: picture board needs \"art\" (a name in assets/art)")
            for key, n in LIMITS.items():
                if sc.get("type") == key:
                    for fld in ("items", "rows", "lines"):
                        if len(sc.get(fld, [])) > n: errs.append(f"line {i}: {key} has more than {n} {fld}")
            if sc.get("type") == "body":
                for part in sc.get("show", []) + [lb.get("at") for lb in sc.get("labels", [])]:
                    if part not in BODY_PARTS: errs.append(f"line {i}: body part '{part}' unknown (use {sorted(BODY_PARTS)})")
                if sc.get("flow") not in (None, "blood", "nerves", "air", "food"): errs.append(f"line {i}: flow must be blood, nerves, air or food")
            for ic in icons(sc):
                if bad_icon(ic): errs.append(f"line {i}: icon '{ic}' is not an emoji or known icon")
        if sc and sc.get("type") == "guess" and isinstance(sc.get("answer"), dict) and sc["answer"].get("cue"):
            nxt = next((j for j in range(i + 1, len(ep["lines"])) if ep["lines"][j].get("board")), len(ep["lines"]))
            span = " ".join(ep["lines"][j]["text"] for j in range(i, nxt)).lower().split()
            if not any(w.strip(".,!?'\"…;:").startswith(sc["answer"]["cue"].lower()) for w in span):
                errs.append(f"line {i}: answer cue '{sc['answer']['cue']}' not spoken before the next board")
        for c in (cues(sc) if sc else []) + ([l["punch"]] if l.get("punch") else []):
            if not any(w.startswith(c.lower()) for w in words): errs.append(f"line {i}: cue '{c}' not in text")
    last = ep["lines"][-1]["text"].lower()
    if "follow" not in last and "subscribe" not in last: errs.append("last line has no Subscribe/Follow call-to-action")
    lc = ep.get("loop_card")
    if lc:
        if lc.get("cue", "next") not in last: errs.append("loop cue not in last line")
        for k in ("left", "right"):
            if lc.get(k) and bad_icon(lc[k]): errs.append(f"loop_card {k} icon is not an emoji")
    return errs


def check_hi(path):
    """Hindi version (hi.json next to episode.json): same number of lines, Devanagari text, Subscribe call-to-action."""
    import os, re
    hp = os.path.join(os.path.dirname(path), "hi.json")
    if not os.path.exists(hp): return ["no hi.json (Hindi version) for this episode"]
    ep = json.load(open(path, encoding="utf-8")); hi = json.load(open(hp, encoding="utf-8")); errs = []
    for k in ("title_hi", "description_hi", "lines"):
        if not hi.get(k): errs.append(f"hi.json: missing {k}")
    if errs: return errs
    if len(hi["lines"]) != len(ep["lines"]): errs.append(f"hi.json: {len(hi['lines'])} lines, episode has {len(ep['lines'])}")
    if len(hi["title_hi"]) + len(ep["title"]) > 97: errs.append("hi.json: 'Hindi | English' title longer than 100 chars")
    for i, t in enumerate(hi["lines"]):
        if not re.search(r"[\u0900-\u097F]", t): errs.append(f"hi.json line {i}: not in Devanagari")
        if re.search(r"[A-Za-z]{3,}", re.sub(r"\b[Zz]{2,}\b", "", re.sub(r"\[[a-z_ ]+\]", "", t))): errs.append(f"hi.json line {i}: write English words in Devanagari (e.g. साइंस)")
        if len(t) > 260: errs.append(f"hi.json line {i}: too long (> 260 chars)")
    if "सब्सक्राइब" not in hi["lines"][-1]: errs.append("hi.json: last line has no सब्सक्राइब call-to-action")
    for k, b in (hi.get("boards") or {}).items():  # optional board replacements for the Hindi version
        if not str(k).isdigit() or int(k) >= len(ep["lines"]): errs.append(f"hi.json boards: line '{k}' does not exist"); continue
        if b.get("type") not in TYPES: errs.append(f"hi.json boards {k}: unknown type {b.get('type')}")
        for ic in icons(b):
            if bad_icon(ic): errs.append(f"hi.json boards {k}: icon '{ic}' is not an emoji or known icon")
    return errs


def _shape(b):
    """Board skeleton for comparing translations: type + item counts + icons (the words may differ)."""
    if isinstance(b, dict):
        return {k: _shape(v) for k, v in b.items() if k in ("type", "left", "right", "items", "steps", "rows", "from", "to", "icon", "art", "stock", "options")}
    if isinstance(b, list):
        return [_shape(x) for x in b]
    return b


def _cues(b):
    out = []
    if isinstance(b, dict):
        for k, v in b.items():
            if k in ("cue", "sub_cue") and isinstance(v, str) and v: out.append(v)
            else: out += _cues(v)
    elif isinstance(b, list):
        for x in b: out += _cues(x)
    return out


def check_es(path):
    """Spanish version (es.json, owner 2026-11-22): same lines, every board translated with the same shape, cues spoken."""
    import os, re
    sp = os.path.join(os.path.dirname(path), "es.json")
    if not os.path.exists(sp): return ["no es.json (Spanish version) for this episode"]
    ep = json.load(open(path, encoding="utf-8")); es = json.load(open(sp, encoding="utf-8")); errs = []
    for k in ("title_es", "description_es", "cover_text_es", "lines"):
        if not es.get(k): errs.append(f"es.json: missing {k}")
    if errs: return errs
    n = len(ep["lines"])
    if len(es["lines"]) != n: return [f"es.json: {len(es['lines'])} lines, episode has {n}"]
    en_title = re.sub(r"\s*Fun Facts for Kids\s*$", "", ep["title"]).strip(" |-")
    if len(es["title_es"]) + len(en_title) > 97: errs.append("es.json: 'Spanish | English' title longer than 100 chars")
    words = [[w.lower().strip(".,!?¿¡'\"():;…") for w in re.sub(r"\[[a-z_ ]+\]", " ", t).split()] for t in es["lines"]]
    for i, t in enumerate(es["lines"]):
        if len(t) > 260: errs.append(f"es.json line {i}: too long (> 260 chars)")
        if not t.strip(): errs.append(f"es.json line {i}: empty")
    if not re.search(r"(?i)suscr", es["lines"][-1]): errs.append("es.json: last line has no 'suscríbete' call-to-action")
    boards = es.get("boards") or {}
    for i, l in enumerate(ep["lines"]):
        if l.get("board") and str(i) not in boards: errs.append(f"es.json boards: line {i} has a board in English but none in Spanish")
    for k, b in boards.items():
        if not str(k).isdigit() or int(k) >= n: errs.append(f"es.json boards: line '{k}' does not exist"); continue
        i = int(k); en_b = ep["lines"][i].get("board")
        if b.get("type") not in TYPES: errs.append(f"es.json boards {k}: unknown type {b.get('type')}")
        if en_b and _shape(b) != _shape(en_b): errs.append(f"es.json boards {k}: different shape from the English board (keep type, items, icons, art)")
        for ic in icons(b):
            if bad_icon(ic): errs.append(f"es.json boards {k}: icon '{ic}' is not an emoji or known icon")
        for c in _cues(b):
            pre = c.lower().strip(".,!?¿¡")
            if not any(w.startswith(pre) for j in range(i, min(n, i + 3)) for w in words[j]):
                errs.append(f"es.json boards {k}: cue '{c}' is not said in Spanish line {i} (or the next two)")
    for k, w in (es.get("punch") or {}).items():
        if not str(k).isdigit() or int(k) >= n or not any(x.startswith(w.lower()) for x in words[int(k)]):
            errs.append(f"es.json punch {k}: '{w}' is not said in that line")
    lc = es.get("loop_card_es")
    if lc and lc.get("cue") and not any(w.startswith(lc["cue"].lower()) for w in words[-1]):
        errs.append(f"es.json loop_card_es: cue '{lc['cue']}' is not said in the last line (the end card waits for it)")
    return errs


if __name__ == "__main__":
    bad = 0
    for p in sys.argv[1:]:
        import os
        e = check(p) + (check_hi(p) if os.path.exists(os.path.join(os.path.dirname(p), "hi.json")) else []) + \
            (check_es(p) if os.path.exists(os.path.join(os.path.dirname(p), "es.json")) else []); bad += bool(e)
        print(("OK   " if not e else "FAIL ") + p + ("" if not e else "\n  - " + "\n  - ".join(e)))
    sys.exit(1 if bad else 0)

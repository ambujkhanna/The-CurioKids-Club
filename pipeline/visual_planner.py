"""Deterministic topic-aware board planner for script-to-episode conversion."""
import re

def plan_board(text, title="", auto_icon=None, kids=False):
    s=(str(title)+" "+str(text)).lower(); line=str(text).lower()
    def cue(word): return word if re.search(r"\b"+re.escape(word)+r"\w*\b",line) else None
    def item(label,icon,word):
        x={"label":label,"icon":icon}; c=cue(word)
        if c: x["cue"]=c
        return x
    road=r"\b(car|cars|vehicle|vehicles|driv|road|traffic|pedestrian|bike|bicycle|lane|roadwork|roadworks|rain|visibility|sensor|sensors|lidar|radar)\w*\b"
    if re.search(road,s) and re.search(r"\b(car|vehicle|road|traffic|driv|lane|pedestrian|bike|roadwork|lidar|radar)\w*\b",s):
        if re.search(r"\b(rain|storm|roadwork|roadworks|hazard|visibility|fog)\w*\b",line):
            entries=[item("Heavy rain","🌧️","rain"),item("Roadworks","🚧","roadwork"),item("Unexpected hazards","⚠️","hazard")]; entries=[x for x in entries if x.get("cue")]
            if entries: return {"type":"road_scene","title":"TRICKY ROAD CONDITIONS","mode":"hazards","items":entries[:4]}
        entries=[item("Cars","🚙","car"),item("People","🚶","people"),item("Bikes","🚲","bike"),item("Road signs","🚦","sign")]; entries=[x for x in entries if x.get("cue")]
        if entries: return {"type":"road_scene","title":"WHAT'S ON THE ROAD","mode":"traffic","items":entries[:4]}
    if re.search(r"\b(water cycle|evaporat|condensat|precipitat)\w*\b",s):
        return {"type":"water_cycle","title":"THE WATER CYCLE","items":[item("Evaporation","☀️","evaporat"),item("Condensation","☁️","condensat"),item("Precipitation","🌧️","precipitat"),item("Collection","🌊","collect")]}
    if re.search(r"\b(seed|germin|sprout|plant growth|grow into a plant)\w*\b",s):
        return {"type":"plant_growth","title":"FROM SEED TO PLANT","items":[item("Seed","🌰","seed"),item("Roots","🌱","root"),item("Shoot","🌿","shoot"),item("Leaves","🍃","leaf"),item("Plant","🌳","plant")]}
    if re.search(r"\b(token|tokenization|tokens|word pieces)\w*\b",s) and re.search(r"\b(ai|language model|model|word|text)\w*\b",s):
        words=re.findall(r"[A-Za-z]+",text)[:4]
        if len(words)>=2: return {"type":"tokens","title":"WORDS BECOME TOKENS","items":[{"label":w} for w in words[:6]]}
    if re.search(r"\b(first|next|then|finally|process|flows through|step by step)\b",line) and re.search(r"\b(input|process|output|data|result|stage|step)\w*\b",s):
        words=[w for w in ("input","process","output") if re.search(r"\b"+w+r"\b",s)]
        if len(words)>=2:
            icons={"input":"📥","process":"⚙️","output":"📤"}; return {"type":"flow","title":"HOW IT WORKS","items":[{"label":w.title(),"icon":icons[w]} for w in words]}
    if auto_icon:
        icon,word=auto_icon(text)
        if icon and word: return {"type":"big","icon":icon,"text":word.capitalize()+"!","cue":cue(word)}
    return None

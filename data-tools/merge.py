import json, csv, sys, re
from collections import Counter
src = json.load(open(sys.argv[1]))
core = {v["base"]: v for v in json.load(open(sys.argv[2]))}
out = sys.argv[3]
FIX = {  # base: (past, pp, note)
 "awake": (["awoke"], ["awoken", "awaked"], "в источнике V3 только awaked (устар.); основной вариант — awoken"),
 "backbite": (["backbit"], ["backbitten"], "в источнике V2 backbitten — опечатка, верно backbit"),
 "bite": (["bit"], ["bitten"], "в источнике V3 также bit — устаревший вариант, оставлен только bitten"),
 "bid": (["bade", "bid"], ["bidden", "bid"], "в источнике опечатка bad → bade"),
 "blow": (["blew"], ["blown"], "blowed из источника — просторечие, убран"),
 "read": (["read"], ["read"], "в источнике red — остаток транскрипции [red], убран"),
 "misspell": (["misspelt", "misspelled"], ["misspelt", "misspelled"], "в источнике опечатка misspeled → misspelled"),
 "thrive": (["throve", "thrived"], ["thriven", "thrived"], "в источнике опечатка trived → thrived"),
 "learn": (["learnt", "learned"], ["learnt", "learned"], "добавлен американский вариант learned для V3"),
 "smell": (["smelt", "smelled"], ["smelt", "smelled"], "добавлен вариант smelled"),
 "spell": (["spelt", "spelled"], ["spelt", "spelled"], "добавлен вариант spelled"),
 "spill": (["spilt", "spilled"], ["spilt", "spilled"], "добавлен вариант spilled"),
 "lean": (["leant", "leaned"], ["leant", "leaned"], "добавлен вариант leaned"),
 "leap": (["leapt", "leaped"], ["leapt", "leaped"], "добавлен вариант leaped"),
 "get": (["got"], ["got", "gotten"], None),
}
EXCLUDE = {"can": "модальный глагол, третьей формы нет", "may": "модальный глагол, третьей формы нет",
           "work": "правильный глагол; wrought — устаревшая форма"}
RARE = set("""abide backbite backslide befall beget begird behold bereave beseech beset bespeak bespit bestride betake bid
browbeat bust chide cleave countersink crow dwell floodlight forbear forsake forswear gainsay gild gird grave hamstring
heave hew inlay inset interweave ken lade misdeal misgive mishit rend rive shoe shrive slay sling slink smite stave strew
stride underlie unsay waylay wed shear spotlight rid plead stave""".split())
def group(b, p, pp):
    if b == p == pp: return "AAA"
    if p == pp: return "ABB"
    if b == pp: return "ABA"
    if b == p: return "AAB"
    return "ABC"
res, notes = [], Counter()
src_bases = set()
for e in src:
    b = e["base"][0]; src_bases.add(b)
    if b in EXCLUDE:
        notes["excluded"] += 1; continue
    past, pp, note = e["past"], e["pp"], None
    if b in FIX:
        past, pp, note = FIX[b]
    ru = re.sub(r"^языка\s+", "", e["ru"]).strip()
    c = core.get(b)
    if c:
        # core entries: keep source forms but make sure core variants are accepted too
        past = list(dict.fromkeys(c["past"] + [x for x in past if x not in c["past"]]))
        pp = list(dict.fromkeys(c["participle"] + [x for x in pp if x not in c["participle"]]))
    v = {"id": b, "base": b, "past": past, "participle": pp,
         "ru": c["ru"] if c else ru, "group": group(b, past[0], pp[0]),
         "tier": "core" if c else ("rare" if b in RARE else "extra"), "sourceNo": e["n"]}
    if c:
        v["example"], v["exampleRu"], v["freqRank"] = c["example"], c["exampleRu"], c["freqRank"]
    n = "; ".join(x for x in (c.get("note") if c else None, note) if x)
    if n: v["note"] = n
    res.append(v)
missing = [b for b in core if b not in src_bases]
for b in missing:  # core verbs absent from the PDF
    c = dict(core[b]); c["participle"] = c["participle"]; c["tier"] = "core"; c["sourceNo"] = None
    res.append(c)
tierorder = {"core": 0, "extra": 1, "rare": 2}
res.sort(key=lambda v: (tierorder[v["tier"]], v.get("freqRank") or 999, v["base"]))
json.dump(res, open(out + "/verbs.json", "w"), ensure_ascii=False, indent=2)
with open(out + "/verbs.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["V1", "V2 (Past Simple)", "V3 (Past Participle)", "Перевод", "Схема", "Набор", "Пример", "Перевод примера", "№ в PDF", "Примечание"])
    names = {"core": "основной", "extra": "дополнительный", "rare": "редкий"}
    for v in res:
        w.writerow([v["base"], " / ".join(v["past"]), " / ".join(v["participle"]), v["ru"], v["group"], names[v["tier"]],
                    v.get("example", ""), v.get("exampleRu", ""), v["sourceNo"] or "", v.get("note", "")])
print("total", len(res), Counter(v["tier"] for v in res), "excluded", notes["excluded"])
print("core missing from pdf:", missing)
for t in ("core", "extra"):
    print(t, Counter(v["group"] for v in res if v["tier"] == t))
print("extra:", " ".join(v["base"] for v in res if v["tier"] == "extra"))

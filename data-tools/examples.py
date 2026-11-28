import json, re, sys
T = {"w":"работа","t":"путешествия","h":"дом","m":"здоровье","s":"покупки","r":"отношения","l":"учёба",
     "c":"город","f":"еда","d":"деньги","p":"спорт и отдых","g":"техника","n":"природа и погода"}
path = sys.argv[1]
verbs = json.load(open(path))
rows = {}
for fn in sys.argv[2:]:
    for line in open(fn, encoding="utf-8"):
        if not line.strip(): continue
        p = line.rstrip("\n").split("|")
        assert len(p) == 8, line
        rows[p[0]] = p
words = lambda s: re.findall(r"[a-z']+", s.lower())
AUX = {"have","has","had","haven't","hasn't","been","was","were","is","are","be","got","get","never","ever","just","already","not"}
def has_form(s, forms): return any(f in words(s) for f in forms)
def detect(v, s):
    ws = words(s)
    for i, w in enumerate(ws):
        if w in v["participle"] and i > 0 and (ws[i-1] in AUX or (i > 1 and ws[i-2] in AUX)):
            if v["base"] == "have" and w == "had" and "have" not in ws: continue
            return "participle"
    return "past"
errs, n = [], 0
for v in verbs:
    if v["tier"] != "core": continue
    r = rows.pop(v["base"], None)
    if not r: errs.append("no examples for " + v["base"]); continue
    b, t0, t1, en1, ru1, t2, en2, ru2 = r
    ex = [{"en": v["example"], "ru": v["exampleRu"], "form": detect(v, v["example"]), "topic": T[t0]},
          {"en": en1, "ru": ru1, "form": "past", "topic": T[t1]},
          {"en": en2, "ru": ru2, "form": "participle", "topic": T[t2]}]
    if not has_form(en1, v["past"]): errs.append(f"{b}: no past form in: {en1}")
    if not has_form(en2, v["participle"]): errs.append(f"{b}: no participle in: {en2}")
    if not has_form(ex[0]["en"], v["past"] + v["participle"]): errs.append(f"{b}: existing example lacks form")
    if len({e["en"] for e in ex}) < 3: errs.append(f"{b}: duplicate example")
    v["examples"] = ex; v.pop("example", None); v.pop("exampleRu", None); n += 1
if rows: errs.append("unknown verbs: " + ", ".join(rows))
if errs: print("\n".join(errs)); sys.exit(1)
json.dump(verbs, open(path, "w"), ensure_ascii=False, indent=2)
from collections import Counter
allex = [e for v in verbs for e in v.get("examples", [])]
print(n, "verbs,", len(allex), "examples")
print(Counter(e["form"] for e in allex)); print(Counter(e["topic"] for e in allex))

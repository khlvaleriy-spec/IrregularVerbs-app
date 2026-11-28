import json, csv, sys
d = sys.argv[1]
v = json.load(open(d + '/verbs.json'))
names = {"core": "основной", "extra": "дополнительный", "rare": "редкий"}
fl = {"past": "V2", "participle": "V3"}
with open(d + '/verbs.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f, delimiter=';')
    hdr = ["V1", "V2 (Past Simple)", "V3 (Past Participle)", "Американский вариант", "Чем отличается от британского", "Пример (США)", "Перевод", "Схема", "Набор"]
    for i in (1, 2, 3): hdr += [f"Пример {i}", f"Перевод {i}", f"Форма и тема {i}"]
    w.writerow(hdr + ["№ в PDF", "Примечание"])
    for x in v:
        us = x.get("us", {})
        usv = "; ".join(f"{k.replace('past','V2').replace('participle','V3')}: {' / '.join(us[k])}" for k in us)
        row = [x["base"], " / ".join(x["past"]), " / ".join(x["participle"]), usv, x.get("usNote") or "", (x.get("usExample") or {}).get("en", ""), x["ru"], x["group"], names[x["tier"]]]
        ex = x.get("examples", [])
        for i in range(3):
            e = ex[i] if i < len(ex) else None
            row += [e["en"], e["ru"], f'{fl[e["form"]]}, {e["topic"]}' + "".join(f'; брит. {u["uk"]} = амер. {u["us"]}' for u in e.get("ukus", []))] if e else ["", "", ""]
        w.writerow(row + [x["sourceNo"] or "", x.get("note") or ""])

# Adds American-English annotations: us forms, usNote, usExample per verb,
# re-adds "fit" (regular in BrE, irregular in AmE), and marks British words in examples.
import json, re, sys
d = sys.argv[1]
v = json.load(open(d + '/verbs.json', encoding='utf-8'))
by = {x['base']: x for x in v}

T = "В Британии встречаются обе формы, {t} и {ed}, в США почти всегда {ed}. В британском тексте {t} звучит естественнее."
VERB = {
 'get': ({'participle': ['gotten']}, "В Британии V3 — got (I've got = у меня есть; I've got lost). В США gotten значит «получил, стал»: I've gotten better, а have got остаётся для «иметь».", ["We have gotten lost again.", "Мы опять заблудились."]),
 'fit': ({'past': ['fit'], 'participle': ['fit']}, "В Британии fit — правильный глагол: fit — fitted — fitted. В США он неправильный: fit — fit — fit (о размере одежды).", ["The jeans fit me last year.", "В прошлом году джинсы мне подходили."]),
 'dive': ({'past': ['dove']}, "В Британии только dived. В США в прошедшем часто dove, V3 и там dived.", ["He dove into the lake.", "Он нырнул в озеро."]),
 'prove': ({'participle': ['proven']}, "В Британии V3 обычно proved, proven чаще как прилагательное (a proven method). В США proven — обычная форма V3.", ["It has proven very useful.", "Это оказалось очень полезным."]),
 'plead': ({'past': ['pled'], 'participle': ['pled']}, "pleaded — британская и общая форма. pled встречается в американской речи, особенно в суде.", ["He pled guilty.", "Он признал вину."]),
 'spit': ({'past': ['spit'], 'participle': ['spit']}, "В Британии spat — spat. В США также spit — spit.", None),
 'wet': ({'past': ['wet'], 'participle': ['wet']}, "В Британии чаще wetted, в США — wet.", None),
 'knit': ({'past': ['knit'], 'participle': ['knit']}, "О вязании в Британии говорят knitted, в США часто knit.", None),
 'saw': ({'participle': ['sawed']}, "В Британии V3 — sawn, в США чаще sawed.", None),
 'quit': ({}, "quitted — устаревшая британская форма. Сегодня и в Британии, и в США говорят quit — quit.", None),
}
EX = {'learn': "I learned a lot on that course.", 'dream': "I dreamed about you last night.", 'burn': "I burned my hand.",
      'spell': "You spelled my name wrong.", 'smell': "The kitchen smelled of coffee.", 'spill': "She spilled her tea.",
      'spoil': "The rain spoiled our picnic.", 'kneel': "He kneeled down.", 'lean': "She leaned on the fence.",
      'leap': "The cat leaped onto the table.", 'dwell': "He dwelled on the past."}
RU = {'learn': "Я многому научился на том курсе.", 'dream': "Ты мне снился прошлой ночью.", 'burn': "Я обжёг руку.",
      'spell': "Вы неправильно написали моё имя.", 'smell': "На кухне пахло кофе.", 'spill': "Она пролила чай.",
      'spoil': "Дождь испортил наш пикник.", 'kneel': "Он встал на колени.", 'lean': "Она облокотилась на забор.",
      'leap': "Кот запрыгнул на стол.", 'dwell': "Он зацикливался на прошлом."}
for b in EX:
    x = by[b]; t = next(f for f in x['past'] if f.endswith('t')); ed = next(f for f in x['past'] + x['participle'] if f.endswith('ed'))
    VERB[b] = ({'past': [ed], 'participle': [ed]}, T.format(t=t, ed=ed), [EX[b], RU[b]])

if 'fit' not in by:
    core = [x for x in v if x['tier'] == 'core']
    fit = {"id": "fit", "base": "fit", "past": ["fitted"], "participle": ["fitted"], "ru": "подходить по размеру, устанавливать",
           "group": "ABB", "tier": "core", "sourceNo": None, "freqRank": max(x.get('freqRank') or 0 for x in core) + 1,
           "note": "в британском английском правильный глагол: fitted", "examples": [
            {"en": "The new jacket fitted perfectly.", "ru": "Новый пиджак сел идеально.", "form": "past", "topic": "покупки"},
            {"en": "They fitted a new kitchen last month.", "ru": "В прошлом месяце им поставили новую кухню.", "form": "past", "topic": "дом"},
            {"en": "Have you fitted the new lock yet?", "ru": "Ты уже поставил новый замок?", "form": "participle", "topic": "дом"}]}
    v.append(fit); by['fit'] = fit

for b, (us, note, ex) in VERB.items():
    x = by[b]
    if us: x['us'] = us
    else: x.pop('us', None)
    x['usNote'] = note
    if ex: x['usExample'] = {"en": ex[0], "ru": ex[1]}
    if x.get('note', '') and ('американск' in x['note']): x['note'] = None

# British words in examples -> American equivalent
W = json.load(open(d + '/uk_us_words.json', encoding='utf-8'))
n = 0
for x in v:
    for e in x.get('examples', []):
        hits = [w for w in W if re.search(r'\b' + re.escape(w['uk']) + r'\b', e['en'], re.I)]
        if hits: e['ukus'] = hits; n += 1
        else: e.pop('ukus', None)
json.dump(v, open(d + '/verbs.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('verbs with usNote', sum(1 for x in v if x.get('usNote')), 'core', sum(1 for x in v if x['tier']=='core'), 'examples with UK words', n)

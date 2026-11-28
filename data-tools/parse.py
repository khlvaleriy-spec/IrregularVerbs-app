import pdfplumber, re, json, sys
pdf = pdfplumber.open(sys.argv[1])
entries = []
for p in pdf.pages:
    ws = p.extract_words(keep_blank_chars=False)
    nums = [w for w in ws if w['x0'] < 75 and re.fullmatch(r'\d{1,3}', w['text'])]
    nums.sort(key=lambda w: w['top'])
    page_entries = [{"n": int(w['text']), "top": w['top'], "base": [], "past": [], "pp": [], "ru": []} for w in nums]
    for w in ws:
        if w in nums: continue
        t = w['text']
        if not page_entries or re.fullmatch(r'[A-Z]', t): continue
        e = min(page_entries, key=lambda e: abs(e['top'] - w['top']))
        x = w['x0']
        if re.match(r'[\[\]ˈˌəɪʊʌɒɜɔæŋθðʃʒː:]', t) or '[' in t or ']' in t: continue
        if x >= 640:
            e['ru'].append(t)
        elif re.fullmatch(r"[a-zA-Z’'-]+", t):
            col = 'base' if x < 250 else 'past' if x < 460 else 'pp'
            e[col].append(t)
    entries += page_entries
# strip transcription leftovers: remove tokens that are inside brackets split across words
def clean(tokens):
    out, depth = [], 0
    for t in tokens:
        out.append(t)
    return out
res = []
for e in entries:
    res.append({"n": e["n"], "base": e["base"], "past": e["past"], "pp": e["pp"], "ru": " ".join(e["ru"])})
json.dump(res, open(sys.argv[2], "w"), ensure_ascii=False, indent=0)
print(len(res))

import json, csv, sys
# base | past | participle | ru | example | example_ru | note
RAW = """
be|was/were|been|быть|I have been to London twice.|Я был в Лондоне дважды.|was — с I/he/she/it, were — с you/we/they
have|had|had|иметь|We had a meeting this morning.|У нас была встреча сегодня утром.|
do|did|done|делать|Have you done the report yet?|Ты уже сделал отчёт?|
say|said|said|сказать|She said the train was late.|Она сказала, что поезд опаздывает.|
go|went|gone|идти, ехать|They went to Spain last summer.|Прошлым летом они ездили в Испанию.|
get|got|got/gotten|получать, становиться|I got your email yesterday.|Я получил твоё письмо вчера.|gotten — американский вариант
make|made|made|делать, создавать|We made a decision.|Мы приняли решение.|
know|knew|known|знать|I have known him for years.|Я знаю его много лет.|
think|thought|thought|думать|I thought it was a good idea.|Я думал, это хорошая идея.|
take|took|taken|брать, занимать (время)|The trip took three hours.|Поездка заняла три часа.|
see|saw|seen|видеть|Have you seen my keys?|Ты не видел мои ключи?|
come|came|come|приходить|He came home late.|Он пришёл домой поздно.|
find|found|found|находить|I found a cheap flight.|Я нашёл дешёвый билет на самолёт.|
give|gave|given|давать|My boss gave me a day off.|Начальник дал мне выходной.|
tell|told|told|рассказывать, сообщать|Nobody told me about the change.|Никто не сказал мне об изменении.|
become|became|become|становиться|She became a manager last year.|В прошлом году она стала менеджером.|
leave|left|left|уходить, оставлять|I left my phone at the office.|Я оставил телефон в офисе.|
feel|felt|felt|чувствовать|I felt tired after the flight.|После перелёта я чувствовал усталость.|
put|put|put|класть|I put the documents on your desk.|Я положил документы тебе на стол.|
bring|brought|brought|приносить|She brought coffee for everyone.|Она принесла всем кофе.|
begin|began|begun|начинать|The meeting began at nine.|Совещание началось в девять.|
keep|kept|kept|хранить, продолжать|He kept the receipt.|Он сохранил чек.|
hold|held|held|держать, проводить|We held the conference online.|Мы провели конференцию онлайн.|
write|wrote|written|писать|I have written to the bank.|Я написал в банк.|
stand|stood|stood|стоять|We stood in the queue for an hour.|Мы стояли в очереди час.|
hear|heard|heard|слышать|Have you heard the news?|Ты слышал новости?|
let|let|let|позволять|They let us leave early.|Нам разрешили уйти пораньше.|
mean|meant|meant|значить, иметь в виду|I meant to call you.|Я собирался тебе позвонить.|
set|set|set|устанавливать|I set an alarm for six.|Я поставил будильник на шесть.|
meet|met|met|встречать, знакомиться|We met at a conference.|Мы познакомились на конференции.|
run|ran|run|бежать, управлять|She has run her own business for five years.|Она пять лет ведёт свой бизнес.|
pay|paid|paid|платить|I paid the bill online.|Я оплатил счёт онлайн.|
sit|sat|sat|сидеть|We sat in the garden all evening.|Мы весь вечер сидели в саду.|
speak|spoke|spoken|говорить|Have you spoken to the client?|Ты говорил с клиентом?|
lie|lay|lain|лежать|He lay on the beach all day.|Он весь день лежал на пляже.|не путать: lie — lied — lied (врать)
lead|led|led|вести, руководить|She led the project.|Она руководила проектом.|
read|read|read|читать|I read the contract twice.|Я прочитал договор дважды.|пишется одинаково, но читается [ri:d] — [red] — [red]
grow|grew|grown|расти, выращивать|The company has grown fast.|Компания быстро выросла.|
lose|lost|lost|терять, проигрывать|I lost my wallet.|Я потерял кошелёк.|
fall|fell|fallen|падать|Prices have fallen.|Цены упали.|
send|sent|sent|отправлять|I sent you the file.|Я отправил тебе файл.|
build|built|built|строить|They built a new office.|Они построили новый офис.|
understand|understood|understood|понимать|I understood everything.|Я всё понял.|
draw|drew|drawn|рисовать|She drew a plan of the flat.|Она нарисовала план квартиры.|
break|broke|broken|ломать|I have broken my glasses.|Я разбил очки.|
spend|spent|spent|тратить, проводить (время)|We spent a week in Rome.|Мы провели неделю в Риме.|
cut|cut|cut|резать, сокращать|They cut the budget.|Они урезали бюджет.|
rise|rose|risen|подниматься|Rents have risen again.|Аренда снова подорожала.|
drive|drove|driven|водить машину|I drove to work.|Я поехал на работу на машине.|
buy|bought|bought|покупать|We bought a new car.|Мы купили новую машину.|
wear|wore|worn|носить (одежду)|He wore a suit to the interview.|На собеседование он надел костюм.|
choose|chose|chosen|выбирать|Have you chosen a hotel?|Ты уже выбрал отель?|
seek|sought|sought|искать, добиваться|They sought legal advice.|Они обратились за юридической консультацией.|
throw|threw|thrown|бросать|I threw away the old papers.|Я выбросил старые бумаги.|
deal|dealt|dealt|иметь дело, разбираться|She dealt with the complaint.|Она разобралась с жалобой.|
win|won|won|выигрывать|Our team won the contract.|Наша команда выиграла контракт.|
forget|forgot|forgotten|забывать|I have forgotten my password.|Я забыл пароль.|
sell|sold|sold|продавать|They sold their flat.|Они продали квартиру.|
catch|caught|caught|ловить, успевать|I caught the last train.|Я успел на последний поезд.|
eat|ate|eaten|есть|We ate at a small café.|Мы поели в маленьком кафе.|
teach|taught|taught|учить, преподавать|My father taught me to drive.|Отец научил меня водить.|
fight|fought|fought|бороться, драться|They fought for better conditions.|Они боролись за лучшие условия.|
drink|drank|drunk|пить|I drank too much coffee today.|Я сегодня выпил слишком много кофе.|
sleep|slept|slept|спать|I slept badly last night.|Я плохо спал этой ночью.|
fly|flew|flown|летать|We flew to Berlin on Monday.|В понедельник мы полетели в Берлин.|
hang|hung|hung|вешать, висеть|I hung my coat by the door.|Я повесил пальто у двери.|
shake|shook|shaken|трясти, пожимать|We shook hands.|Мы пожали друг другу руки.|
ride|rode|ridden|ехать (верхом, на велосипеде)|I rode my bike to work.|Я поехал на работу на велосипеде.|
show|showed|shown|показывать|She showed me the new system.|Она показала мне новую систему.|
hit|hit|hit|ударять|The storm hit the coast.|Шторм обрушился на побережье.|
cost|cost|cost|стоить|The repair cost a lot.|Ремонт стоил дорого.|
shut|shut|shut|закрывать|They shut the shop early.|Они рано закрыли магазин.|
hurt|hurt|hurt|причинять боль, ушибить|I hurt my back at the gym.|Я потянул спину в спортзале.|
spread|spread|spread|распространять(ся)|The news spread quickly.|Новость быстро разлетелась.|
quit|quit|quit|бросать, увольняться|He quit his job.|Он уволился с работы.|
bet|bet|bet|ставить, держать пари|He bet everything on the new idea.|Он поставил всё на новую идею.|
burst|burst|burst|лопаться|A pipe burst in the kitchen.|На кухне лопнула труба.|
upset|upset|upset|расстраивать|The news upset her.|Новость её расстроила.|
split|split|split|делить|We split the bill.|Мы разделили счёт.|

forecast|forecast|forecast|прогнозировать|They forecast rain for the weekend.|На выходные обещали дождь.|
broadcast|broadcast|broadcast|транслировать|The match was broadcast live.|Матч транслировали в прямом эфире.|
feed|fed|fed|кормить|Have you fed the cat?|Ты покормил кошку?|
lend|lent|lent|давать взаймы|I lent him some money.|Я одолжил ему денег.|
bend|bent|bent|гнуть, наклоняться|He bent down to pick it up.|Он нагнулся, чтобы это поднять.|
light|lit/lighted|lit/lighted|зажигать|We lit a fire.|Мы развели костёр.|
shoot|shot|shot|стрелять, снимать (видео)|They shot the video in one day.|Они сняли видео за один день.|
dig|dug|dug|копать|We dug a hole for the tree.|Мы выкопали яму для дерева.|
stick|stuck|stuck|приклеивать, застревать|I got stuck in traffic.|Я застрял в пробке.|
sweep|swept|swept|подметать|I swept the floor.|Я подмёл пол.|
weep|wept|wept|плакать|She wept at the wedding.|Она плакала на свадьбе.|
bleed|bled|bled|кровоточить|My finger bled for ages.|Палец долго кровоточил.|
kneel|knelt|knelt|вставать на колени|He knelt to tie his shoe.|Он опустился на колено, чтобы завязать шнурок.|
flee|fled|fled|бежать, спасаться|They fled the city.|Они бежали из города.|
lay|laid|laid|класть, накрывать|She laid the table.|Она накрыла на стол.|не путать с lie — lay — lain (лежать)
strike|struck|struck|ударять, поражать|I was struck by the view.|Меня поразил вид.|
shine|shone|shone|светить, сиять|The sun shone all week.|Солнце светило всю неделю.|
slide|slid|slid|скользить|The car slid on the ice.|Машину занесло на льду.|
swing|swung|swung|качаться, раскачивать|The door swung open.|Дверь распахнулась.|
sting|stung|stung|жалить|A bee stung me.|Меня ужалила пчела.|
mislead|misled|misled|вводить в заблуждение|The advert misled customers.|Реклама ввела покупателей в заблуждение.|
misunderstand|misunderstood|misunderstood|неправильно понять|I misunderstood the task.|Я неправильно понял задачу.|
dream|dreamt/dreamed|dreamt/dreamed|мечтать, видеть сон|I dreamt about the sea.|Мне снилось море.|
learn|learnt/learned|learnt/learned|учить, узнавать|I learnt a lot at that job.|Я многому научился на той работе.|
burn|burnt/burned|burnt/burned|гореть, жечь|I burnt the toast.|Я сжёг тост.|
smell|smelt/smelled|smelt/smelled|пахнуть, нюхать|The kitchen smelt of coffee.|На кухне пахло кофе.|
spell|spelt/spelled|spelt/spelled|писать по буквам|You spelt my name wrong.|Ты неправильно написал моё имя.|
spill|spilt/spilled|spilt/spilled|проливать|I spilt coffee on my laptop.|Я пролил кофе на ноутбук.|
spoil|spoilt/spoiled|spoilt/spoiled|портить|The rain spoilt our picnic.|Дождь испортил нам пикник.|
overcome|overcame|overcome|преодолевать|She overcame her fear of flying.|Она преодолела страх полётов.|
beat|beat|beaten|бить, побеждать|We beat our sales record.|Мы побили рекорд продаж.|
hide|hid|hidden|прятать|Where have you hidden the keys?|Куда ты спрятал ключи?|
bite|bit|bitten|кусать|The dog bit the postman.|Собака укусила почтальона.|
freeze|froze|frozen|замерзать, замораживать|The lake froze last night.|Ночью озеро замёрзло.|
forgive|forgave|forgiven|прощать|She forgave him.|Она его простила.|
tear|tore|torn|рвать|I tore my jeans.|Я порвал джинсы.|
steal|stole|stolen|красть|Someone stole my bike.|Кто-то украл мой велосипед.|
swim|swam|swum|плавать|We swam in the sea every day.|Мы каждый день плавали в море.|
sing|sang|sung|петь|She sang at the party.|Она пела на вечеринке.|
ring|rang|rung|звонить|The phone rang twice.|Телефон прозвонил дважды.|
wake|woke|woken|просыпаться, будить|I woke up at five.|Я проснулся в пять.|
sink|sank|sunk|тонуть|The boat sank.|Лодка затонула.|
shrink|shrank|shrunk|садиться (о ткани), сокращаться|My sweater shrank in the wash.|Свитер сел после стирки.|
blow|blew|blown|дуть|The wind blew all night.|Ветер дул всю ночь.|
swear|swore|sworn|клясться, ругаться|He swore he would be on time.|Он поклялся, что придёт вовремя.|
withdraw|withdrew|withdrawn|снимать (деньги), отзывать|I withdrew some cash.|Я снял наличные.|
arise|arose|arisen|возникать|A problem arose.|Возникла проблема.|
forbid|forbade|forbidden|запрещать|Smoking is forbidden here.|Курить здесь запрещено.|
bear|bore|borne/born|выносить, рождать|I was born in Kazan.|Я родился в Казани.|born — только «родиться»
overtake|overtook|overtaken|обгонять|A lorry overtook us.|Нас обогнал грузовик.|
undergo|underwent|undergone|проходить (лечение, проверку)|He underwent surgery.|Ему сделали операцию.|
mistake|mistook|mistaken|принимать за, ошибаться|I mistook him for his brother.|Я принял его за его брата.|
rewrite|rewrote|rewritten|переписывать|I rewrote the introduction.|Я переписал введение.|
"""
GROUP_ORDER = ["AAA", "ABB", "ABA", "AAB", "ABC"]
def group(b, p, pp):
    if b == p == pp: return "AAA"
    if p == pp: return "ABB"
    if b == pp: return "ABA"
    if b == p: return "AAB"
    return "ABC"
verbs, seen, errs = [], set(), []
for i, line in enumerate([l for l in RAW.strip().split("\n") if l.strip()], 1):
    parts = line.split("|")
    if len(parts) != 7: errs.append(f"bad fields: {line}"); continue
    b, p, pp, ru, ex, exru, note = [x.strip() for x in parts]
    past, part = p.split("/"), pp.split("/")
    if b in seen: errs.append(f"dup {b}")
    seen.add(b)
    for f in (b, ru, ex, exru, *past, *part):
        if not f: errs.append(f"empty field in {b}")
    if not any(w.lower().strip(".,?!") in ex.lower() for w in past + part + [b]):
        errs.append(f"example has no form of {b}: {ex}")
    v = {"id": b, "base": b, "past": past, "participle": part, "ru": ru,
         "example": ex, "exampleRu": exru, "group": group(b, past[0], part[0]), "freqRank": i}
    if note: v["note"] = note
    verbs.append(v)
if errs: print("\n".join(errs)); sys.exit(1)
out = sys.argv[1]
json.dump(verbs, open(out + "/verbs.json", "w"), ensure_ascii=False, indent=2)
with open(out + "/verbs.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["№", "V1", "V2 (Past Simple)", "V3 (Past Participle)", "Перевод", "Схема", "Пример", "Перевод примера", "Примечание"])
    for v in verbs:
        w.writerow([v["freqRank"], v["base"], " / ".join(v["past"]), " / ".join(v["participle"]), v["ru"], v["group"], v["example"], v["exampleRu"], v.get("note", "")])
from collections import Counter
c = Counter(v["group"] for v in verbs)
print(len(verbs), {g: c[g] for g in GROUP_ORDER})
print([v["base"] for v in verbs if v["group"] in ("ABA", "AAB")])

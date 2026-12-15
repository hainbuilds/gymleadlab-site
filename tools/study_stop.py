"""Second study: why people stop going to the gym. Europe study, so it exists in all three languages."""
PATHS = {"et": "/uuringud/miks-trennis-kaimine-lopetatakse/", "en": "/en/studies/why-people-stop-going-to-the-gym/", "hu": "/hu/kutatasok/miert-hagyjak-abba-az-edzest/"}

S = {
"et": dict(
 title="Miks inimesed trennis käimise lõpetavad", h1="Miks inimesed <span>trennis käimise lõpetavad</span>",
 desc="Ligi pooled liikmed lähevad esimese aasta jooksul ära. Kuus põhjust ja mida klubi saab teha. Põhineb Euroopa klubikettide aruannetel ja uuringutel.",
 eye="Gym Lead Labi uuring · Euroopa", card="Kuus põhjust, miks liige ära läheb, ja mida klubi saab teha. 20 Euroopa suure klubiketi aruanded ja 12,4 miljoni liikmesuse andmed.", go="Vaata uuringut →",
 lead="Lugesime läbi 20 Euroopa suure klubiketi aruanded ja värsked uuringud. Suurim neist põhineb 12,4 miljoni liikmesuse andmetel. Siin on kuus põhjust, miks inimesed trennist loobuvad, ja mida klubi saab ära teha, et seda vältida.",
 cap=("46 liiget sajast", "läheb esimese aasta jooksul ära.", "38 riigi andmed, kõige rohkem Euroopast, 2024–2026"), nav="Kuus põhjust", do="Mida teha",
 r=[("Esimene kord lükkub edasi", "Iga kümnes, kes ostab liikmesuse internetist, ei jõua klubisse mitte kordagi. Kes jõuab kohale alles kahe nädala pärast, loobub palju tõenäolisemalt.", "Lepi esimene trenn kokku kohe liitumisel, kõige parem sama nädala sisse."),
    ("Tuju ja aeg saavad otsa", "Alguses kannab hoog. Siis tuleb kiire nädal ja järgmisel korral on juba raskem tulla. Kes käib iga nädal samal päeval ja kellaajal, jääb liikmeks keskmiselt kuus kuud kauemaks.", "Aita uuel liikmel valida kindel päev ja kellaaeg. Kui ta kaks nädalat ei käi, kirjuta talle."),
    ("Trennis ollakse üksi", "Kes leiab trennist sõbra, loobub 40% väiksema tõenäosusega. Üksi saalis käijat ei oota keegi ja puudumist ei märka ka keegi.", "Kutsu uued liikmed algajate gruppi ja tutvusta neid teistele."),
    ("Keegi ei räägi nendega", "Peaaegu kõik tahavad, et treener nendega paar sõna räägiks. Viimasel korral juhtus see vähem kui neljal kümnest. Kellega töötajad regulaarselt räägivad, need jäävad kauemaks.", "Tervita nimepidi ja küsi igalt liikmelt üks küsimus: kuidas läheb?"),
    ("Trenn ei paku rõõmu", "Osa inimesi tuleb trenni sellepärast, et liikumine on mõnus. Kui see nii ei ole, lähevad nad ära, ka siis, kui vorm paraneb.", "Küsi kuu aja pärast, mis meeldib ja mis mitte. Siis muuda kava."),
    ("Järjekorrad ja külm vastuvõtt", "Pisiasju on palju, aga kõige rohkem viivad liikmeid ära kaks: seadmeid peab ootama ja töötajad ei tee välja.", "Vaata üle, millal on saal kõige täis. Suuna algajad vaiksemale ajale ja ole tipptunnil ise saalis.")],
 v1=("Mitu kuud makstakse enne loobumist", [("Ei käinud kordagi", "2 kuud", 40, "lo"), ("Käis ühe korra", "5 kuud", 100, "hi")], "Internetist liitunud. Hillsdon ja Bedford, 2017."),
 v2=("Mis takistab trenni tegemast", [("Motivatsiooni pole", "45%", 45, ""), ("Aega pole", "35%", 35, ""), ("Haigus või vigastus", "25%", 25, "")], "Trennis käijad Norras, Rootsis, Taanis ja Soomes, küsitluses osales 4002 inimest. Valida sai kuni kolm vastust. SATS, 2025."),
 v3=("Kui kaua liikmeks jäädakse", [("Käib ainult saalis", "1×", 55.6, "lo"), ("Käib rühmatrennis", "1,8×", 100, "hi")], "SATS, Põhjamaade suurim klubikett, 2025."),
 v4=("Treeneri paar sõna liikmega", [("Peab oluliseks", "ligi 90%", 90, "lo"), ("Sai viimasel korral", "37%", 37, "hi")], "10 062 liiget ligi 200 Briti klubist. TRP 10 000, 2013."),
 v5=("Kui tõenäoliselt loobutakse", [("Trenn on mõnus", "1×", 43.5, "lo"), ("Trenn ei ole mõnus", "2,3×", 100, "hi")], "Liikmed, kes tulid trenni mõnu pärast. TRP 10 000, 2013."),
 v6=("Pidev järjekord ja treener, kes ei räägi", "üle 2×", "tõenäolisem, et liige loobub, kui siis, kui järjekordi pole ja treener räägib temaga regulaarselt.", "TRP 10 000, 2013."),
 nums="Kui kauaks liikmed jäävad", curve="Mitu liiget sajast on alles", cx=["algus", "3 k", "6 k", "1 aasta", "2 aastat"],
 age=("Kes käib tihti, jääb kauemaks", [("Alla korra nädalas", "11 kuud", 52, "lo"), ("Vähemalt 2 korda nädalas", "22 kuud", 100, "hi")], "Kui tihti käidi esimesed 12 nädalat ja kui kauaks tavaliselt jäädi. HFA, 12,4 miljonit liikmesust, 2026."),
 chains="Suured ketid täna", crow=[("Basic-Fit", "keskmine liige jääb", "24 kuud"), ("PureGym", "keskmine liige jääb", "20 kuud"), ("David Lloyd", "aastaga lahkub", "34%"), ("LifeFit", "aastaga lahkub", "34%")], chsrc="Kettide enda aruanded, 2025–2026. Igaüks mõõdab veidi isemoodi.",
 calc="Mida annab paar kuud kauem?", calcp="Uut liiget on raske leida. Vaata, palju toob klubile see, kui olemasolevad jäävad natuke kauemaks.",
 sl=("Uusi liikmeid kuus", "Kuupileti hind", "Mitu kuud kauem jäävad"), price=(62, 20, 200, 1), money="€", loc="et-EE",
 res=("Aastas toob see juurde umbes", "Aasta jooksul liitujaid", "Iga liige maksab juurde"), rnote="Umbkaudne arvutus, mitte lubadus. Uued liikmed aastas × kuupilet × lisakuud.",
 m1="Kuidas me seda uurisime?", m1p=["Käisime läbi 20 suure Euroopa klubiketi aastaaruanded, investoritele mõeldud esitlused ja kodulehed. Juurde võtsime avaldatud uuringud liikmete lahkumise kohta. Ise me liikmeid ei küsitlenud.", "Kui kauaks liikmed jäävad, näitab Health & Fitness Associationi 2026. aasta raport: 12,4 miljonit liikmesust 38 riigist, jaanuar 2024 kuni aprill 2026. Kõige rohkem andmeid on Euroopast, aga iga klubi ja riigi kohta need numbrid ei käi.", "Põhjused 3 kuni 6 toetuvad osalt Briti uuringule, mis on üle kümne aasta vana. Täpsed protsendid võivad täna olla teised.", "Uuringud näitavad, mis käib lahkumisega koos. See ei tõesta, et üks põhjustab teist. Klubist lahkunu võis ka lihtsalt teise klubisse minna."],
 m2="Kust numbrid pärit on?", nohtml="Ühegi nimetatud ettevõttega pole Gym Lead Lab seotud."),
"en": dict(
 title="Why people stop going to the gym", h1="Why people stop <span>going to the gym</span>",
 desc="Almost half of members leave within a year. Six reasons, and what a gym can do about each. Based on European gym chain reports and published studies.",
 eye="Gym Lead Lab research · Europe", card="Six reasons members leave, and what a gym can do about each. From the reports of 20 big European chains and data on 12.4 million memberships.", go="See the study →",
 lead="We read the reports of 20 big European gym chains, plus recent studies. The largest covers 12.4 million memberships. We picked out six reasons people leave. A gym can do something about most of them.",
 cap=("46 members in 100", "leave within the first year.", "38 countries, Europe the largest share, 2024–2026"), nav="Six reasons", do="What to do",
 r=[("The first visit gets put off", "One in ten people who join online never walk in. Those who take longer than two weeks to make their first visit are much more likely to quit.", "Book the first visit while they're joining, ideally for the same week."),
    ("Motivation and time run out", "The start is easy. Then comes a busy week, and the next visit is harder. People who come on the same day and time every week stay six months longer on average.", "Help new members pick a fixed day and time. If they miss two weeks, message them."),
    ("They train alone", "Members who make a friend at the gym are 40% less likely to cancel. When you train alone, nobody is waiting for you and nobody notices you're gone.", "Invite new members to a beginners' group and introduce them to others."),
    ("Nobody talks to them", "Almost everyone likes it when a trainer says a few words. On their last visit, fewer than four in ten got that. Members who staff talk to regularly stay longer.", "Greet people by name and ask every member one question: how's it going?"),
    ("It isn't fun", "Some people come because they enjoy moving. When they don't enjoy it, they leave, even if they're getting fitter.", "After a month, ask what they like and what they don't. Then change the plan."),
    ("Queues and a cold welcome", "There are plenty of small annoyances, but two do the most harm: waiting for equipment, and staff who ignore you.", "Check when the gym is fullest. Point beginners to quieter times, and be on the floor yourself at peak hours.")],
 v1=("Months paid before quitting", [("Never visited", "2 months", 40, "lo"), ("Visited once", "5 months", 100, "hi")], "People who joined online. Hillsdon and Bedford, 2017."),
 v2=("What stops people training", [("No motivation", "45%", 45, ""), ("No time", "35%", 35, ""), ("Illness or injury", "25%", 25, "")], "People who exercise in Norway, Sweden, Denmark and Finland, from a survey of 4,002. Up to three answers each. SATS, 2025."),
 v3=("How long members stay", [("Gym floor only", "1×", 55.6, "lo"), ("Group classes", "1.8×", 100, "hi")], "SATS, the largest gym chain in the Nordics, 2025."),
 v4=("A few words from a trainer", [("Members who value it", "nearly 90%", 90, "lo"), ("Got it on their last visit", "37%", 37, "hi")], "10,062 members of nearly 200 UK clubs. TRP 10,000, 2013."),
 v5=("How likely members are to cancel", [("Enjoys training", "1×", 43.5, "lo"), ("Doesn't enjoy it", "2.3×", 100, "hi")], "Members who came for the enjoyment. TRP 10,000, 2013."),
 v6=("Constant queues and a trainer who doesn't talk", "over 2×", "more likely to cancel than members who don't queue and whose trainer talks to them regularly.", "TRP 10,000, 2013."),
 nums="How long members stay", curve="Members still there out of 100", cx=["start", "3 mo", "6 mo", "1 year", "2 years"],
 age=("Members who come often stay longer", [("Less than once a week", "11 months", 52, "lo"), ("At least twice a week", "22 months", 100, "hi")], "How often they came in the first 12 weeks, and how long they typically stayed. HFA, 12.4 million memberships, 2026."),
 chains="The big chains today", crow=[("Basic-Fit", "average member stays", "24 months"), ("PureGym", "average member stays", "20 months"), ("David Lloyd", "leave in a year", "34%"), ("LifeFit", "leave in a year", "34%")], chsrc="The chains' own reports, 2025–2026. Each measures it slightly differently.",
 calc="What are a few more months worth?", calcp="New members are hard to find. See what it brings in when the ones you have stay a little longer.",
 sl=("New members a month", "Monthly price", "Extra months they stay"), price=(50, 15, 200, 1), money="€", loc="en-IE",
 res=("That adds about, per year", "People joining in a year", "Each member pays an extra"), rnote="A rough estimate, not a promise. New members a year × monthly price × extra months.",
 m1="How did we study this?", m1p=["We went through the annual reports, investor presentations and websites of 20 big European gym chains, and added published studies on why members leave. We didn't survey members ourselves.", "How long members stay comes from the Health & Fitness Association's 2026 report: 12.4 million memberships in 38 countries, January 2024 to April 2026. Europe has the largest share of the data, but the numbers don't describe every gym or country.", "Reasons 3 to 6 rely partly on a UK study that is more than ten years old. The exact percentages may be different today.", "The studies show what goes together with leaving. They don't prove that one causes the other. Someone who left a gym may also have joined another one."],
 m2="Where are the numbers from?", nohtml="Gym Lead Lab isn't affiliated with any of the companies named."),
"hu": dict(
 title="Miért hagyják abba az emberek az edzést?", h1="Miért hagyják abba <span>az emberek az edzést?</span>",
 desc="A tagok közel fele egy éven belül távozik. Hat ok, és hogy mit tehet ellene egy edzőterem. Európai láncok jelentései és kutatások alapján.",
 eye="Gym Lead Lab kutatás · Európa", card="Hat ok, amiért a tagok elmennek, és hogy mit tehet ellene egy edzőterem. 20 nagy európai lánc jelentései és 12,4 millió tagság adatai alapján.", go="Megnézem a kutatást →",
 lead="Átnéztük 20 nagy európai edzőteremlánc jelentéseit és a friss kutatásokat. A legnagyobb 12,4 millió tagság adataira épül. Hat okot emeltünk ki, amiért a tagok elmennek. A legtöbb ellen lehet tenni.",
 cap=("100 tagból 46", "az első évben távozik.", "38 ország adatai, a legtöbb Európából, 2024–2026"), nav="Hat ok", do="Mit tehetsz",
 r=[("Az első edzés egyre csúszik", "Aki online vesz bérletet, minden tizedik esetben egyszer sem megy el. Aki csak két hét után jut el először, sokkal nagyobb eséllyel hagyja abba.", "Beszéljétek meg az első edzést már a belépéskor, lehetőleg még arra a hétre."),
    ("Elfogy a kedv és az idő", "Az elején könnyű. Aztán jön egy zsúfolt hét, és legközelebb már nehezebb elindulni. Aki minden héten ugyanazon a napon, ugyanabban az időben jár, átlagosan hat hónappal tovább marad.", "Segíts az új tagnak fix napot és időpontot választani. Ha két hétig nem jön, írj neki."),
    ("Egyedül edzenek", "Aki barátra talál az edzőteremben, 40%-kal kisebb eséllyel mondja le a bérletét. Aki egyedül edz, azt senki sem várja, és a hiánya sem tűnik fel senkinek.", "Hívd meg az új tagokat egy kezdő csoportba, és mutasd be őket a többieknek."),
    ("Senki sem szól hozzájuk", "Szinte mindenki örül, ha az edző vált vele pár szót. A legutóbbi alkalommal tízből négynél is kevesebben kapták ezt meg. Akikkel rendszeresen beszélgetnek, tovább maradnak.", "Köszönj név szerint, és kérdezz meg minden tagot: hogy megy az edzés?"),
    ("Nem élvezik", "Van, aki azért jár edzeni, mert szeret mozogni. Ha nem élvezi, elmegy, még akkor is, ha közben egyre fittebb.", "Egy hónap után kérdezd meg, mit szeret és mit nem. Utána igazíts az edzésterven."),
    ("Sorban állás és hideg fogadtatás", "Sok apróság bosszantja a tagokat, de kettő árt a legtöbbet: ha várni kell a gépekre, és ha a személyzet rájuk se néz.", "Nézd meg, mikor van a legnagyobb tömeg. A kezdőknek ajánlj nyugodtabb időpontot, csúcsidőben pedig legyél te is a teremben.")],
 v1=("Hány hónapig fizetnek, mielőtt lemondják", [("Egyszer sem jött el", "2 hónap", 40, "lo"), ("Egyszer jött el", "5 hónap", 100, "hi")], "Online csatlakozott tagok. Hillsdon és Bedford, 2017."),
 v2=("Mi akadályozza az embereket az edzésben", [("Nincs motiváció", "45%", 45, ""), ("Nincs idő", "35%", 35, ""), ("Betegség vagy sérülés", "25%", 25, "")], "Sportoló emberek Norvégiában, Svédországban, Dániában és Finnországban, egy 4002 fős felmérésből. Legfeljebb három választ adhattak. SATS, 2025."),
 v3=("Meddig maradnak a tagok", [("Csak a teremben edz", "1×", 55.6, "lo"), ("Csoportos órára jár", "1,8×", 100, "hi")], "SATS, a legnagyobb északi edzőteremlánc, 2025."),
 v4=("Pár szó az edzőtől", [("Fontosnak tartja", "közel 90%", 90, "lo"), ("Legutóbb megkapta", "37%", 37, "hi")], "10 062 tag közel 200 brit klubból. TRP 10 000, 2013."),
 v5=("Mekkora eséllyel mondják le", [("Élvezi az edzést", "1×", 43.5, "lo"), ("Nem élvezi", "2,3×", 100, "hi")], "Olyan tagok, akik a mozgás öröméért jöttek. TRP 10 000, 2013."),
 v6=("Állandó sorban állás, és az edző sem szól hozzájuk", "több mint 2×", "akkora eséllyel mondják le, mint azok, akiknek nem kell várniuk, és akikkel az edző rendszeresen beszélget.", "TRP 10 000, 2013."),
 nums="Meddig maradnak a tagok", curve="Száz tagból ennyien vannak még ott", cx=["kezdés", "3 hó", "6 hó", "1 év", "2 év"],
 age=("Aki gyakran jár, tovább marad", [("Hetente egynél kevesebbszer", "11 hónap", 52, "lo"), ("Legalább heti kétszer", "22 hónap", 100, "hi")], "Milyen gyakran jártak az első 12 hétben, és jellemzően meddig maradtak. HFA, 12,4 millió tagság, 2026."),
 chains="A nagy láncok ma", crow=[("Basic-Fit", "egy átlagos tag marad", "24 hónap"), ("PureGym", "egy átlagos tag marad", "20 hónap"), ("David Lloyd", "egy év alatt távozik", "34%"), ("LifeFit", "egy év alatt távozik", "34%")], chsrc="A láncok saját jelentései, 2025–2026. Mindegyik kicsit máshogy méri.",
 calc="Mennyit ér pár plusz hónap?", calcp="Új tagot nehéz találni. Nézd meg, mennyit hoz, ha a meglévők kicsit tovább maradnak.",
 sl=("Új tagok havonta", "Havi bérlet ára", "Ennyi hónappal maradnak tovább"), price=(20000, 5000, 60000, 500), money="Ft", loc="hu-HU",
 res=("Ez évente körülbelül ennyit hoz", "Egy év alatt csatlakozik", "Egy tag ennyivel fizet többet"), rnote="Becslés, nem ígéret. Új tagok évente × havi bérlet × plusz hónapok.",
 m1="Hogyan vizsgáltuk?", m1p=["Átnéztük 20 nagy európai edzőteremlánc éves jelentéseit, befektetői prezentációit és weboldalait, és hozzávettük a tagok távozásáról megjelent kutatásokat. Mi magunk nem kérdeztünk meg tagokat.", "Hogy meddig maradnak a tagok, azt a Health & Fitness Association 2026-os jelentése mutatja: 12,4 millió tagság 38 országból, 2024 januárjától 2026 áprilisáig. A legtöbb adat Európából származik, de a számok nem írnak le minden termet és országot.", "A 3–6. ok részben egy több mint tízéves brit kutatásra épül. A pontos százalékok ma mások lehetnek.", "A kutatások azt mutatják, mi jár együtt a távozással. Azt nem bizonyítják, hogy az egyik okozza a másikat. Aki elment egy teremből, akár egy másikba is átmehetett."],
 m2="Honnan vannak a számok?", nohtml="A Gym Lead Lab egyik említett céggel sem áll kapcsolatban."),
}

HCM = "https://www.healthclubmanagement.co.uk/health-club-management-features/"
SOURCES = [
 ("46%, 78 / 66 / 54 / 36, 11 / 22", "Health & Fitness Association (Paul Bedford), 2026 Global Retention Report", "https://www.healthandfitness.org/global-fitness-study-finds-54-of-members-remain-active-after-one-year/"),
 ("40%, 37%, 90%, 2.3×, 2×", "Melvyn Hillsdon, TRP 10,000, UK 2013–2014", HCM + "What-do-10000-members-say/29553"),
 ("10%, 2 / 5, 6", "Hillsdon & Bedford, 2017", HCM + "Did-you-know…/31620"),
 ("45%, 35%, 25%", "SATS, Treningsrapporten 2026 (Verian, n = 4002)", "https://satsgroup.com/wp-content/uploads/2025/12/Treningsrapporten-2026_Norge.pdf"),
 ("1.8×", "SATS, Q3 2025", "https://storage.mfn.se/5c0ada6f-b7ac-4e1f-a7ed-5d9908d28095/sats-asa-q3-2025-presentation.pdf"),
 ("Basic-Fit", "Q3 2026 trading update", "https://assets.ctfassets.net/n2vcrsstbkc9/5rjjgnf6yCv2Vor5Y5mwkU/d2ebc5125edfacdd02219a279e7d9160/261021_Trading_Update_Q3_2026_BFIT.pdf"),
 ("PureGym", "Q2 2026 investor presentation", "https://s25.q4cdn.com/171963401/files/doc_financials/2026/q2/PureGym_Q2-26-Presentation.pdf"),
 ("David Lloyd", "Annual report 2025", "https://imagelibrary.davidlloyd.co.uk/asset/1aeb6ffc-193c-4907-ac87-935f1203ade0/End-of-year-accounts-2025.pdf"),
 ("LifeFit", "Annual report 2025", "https://www.lifefit-group.com/sites/g/files/tbchtk416/files/2026-02/lfg_group_annual_report_2025_translation_en.pdf"),
]

CSS = """
.dots-cap small { display: block; margin-top: 6px; font-size: .8rem; color: var(--slate); }
.s-hero .curve { display: block; width: 100%; max-width: 440px; justify-self: center; }
.s-hero .dots-cap { max-width: 440px; }
.chain { display: grid; gap: 0; margin: 0; }
.chain div { display: flex; justify-content: space-between; align-items: center; gap: 14px; padding: 12px 0; border-bottom: 1px solid rgba(148,163,184,.16); }
.chain dt { font-weight: 600; } .chain dt span { display: block; font-weight: 400; font-size: .85rem; color: var(--slate); }
.chain dd { margin: 0; font-size: 1.25rem; font-weight: 600; letter-spacing: -.02em; white-space: nowrap; }
.result .bigv.money { font-size: clamp(2.5rem, 6vw, 4rem); letter-spacing: -.04em; }
.pair.even { grid-template-columns: 1.3fr 1fr; }
@media (max-width: 860px) { .pair.even { grid-template-columns: minmax(0, 1fr); } }
"""

def curve_svg(l):
    """Members still there out of 100, by year. The study's own picture (cards, opening, share image)."""
    s, vals, xs = S[l], (100, 78, 66, 54, 36), (26, 66.5, 107, 188, 350)  # x = months 0, 3, 6, 12, 24
    pts = [(x, 262 - v * 2.2) for x, v in zip(xs, vals)]
    line = " ".join(f"{x},{y:g}" for x, y in pts)
    marks = "".join(f'<circle cx="{x}" cy="{y:g}" r="{8 if i == 3 else 5.5}" fill="{"#C6F432" if i == 3 else "#3E7BFA"}" stroke="#0E1524" stroke-width="3"/>'
                    f'<text x="{x + (10 if i == 0 else 4)}" y="{y - 15:g}" text-anchor="{"start" if i < 4 else "middle"}" font-size="{30 if i == 3 else 19}" font-weight="600" fill="#fff">{v}</text>'
                    for i, ((x, y), v) in enumerate(zip(pts, vals)))
    labels = "".join(f'<text x="{x}" y="288" text-anchor="middle" font-size="13" fill="#94A3B8">{t}</text>' for i, (x, t) in enumerate(zip(xs, s["cx"])))
    return (f'<svg class="curve" viewBox="0 0 380 300" role="img" aria-label="{s["curve"]}: ' + ", ".join(f"{t} {v}" for t, v in zip(s["cx"], vals)) + '">'
            f'<defs><linearGradient id="cg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3E7BFA" stop-opacity=".5"/><stop offset="1" stop-color="#3E7BFA" stop-opacity=".04"/></linearGradient></defs>'
            f'<polygon points="26,262 {line} 350,262" fill="url(#cg)"/><line x1="12" y1="262" x2="372" y2="262" stroke="#94A3B8" stroke-opacity=".35"/>'
            f'<polyline points="{line}" fill="none" stroke="#3E7BFA" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>{marks}{labels}</svg>')

def bars(v):
    h, rows, src = v
    r = "".join(f'<div class="r"><div class="l"><span>{a}</span><b>{b}</b></div><div class="t"><i{f" class={chr(34)}{c}{chr(34)}" if c else ""} style="width:{w}%"></i></div></div>' for a, b, w, c in rows)
    return f'<figure class="viz"><h3>{h}</h3><div class="hb">{r}</div><p class="src">{src}</p></figure>'

def body(l, founder):
    s = S[l]
    h, n, say, src = s["v6"]
    viz = [bars(s[f"v{i}"]) for i in range(1, 6)] + [f'<figure class="viz"><h3>{h}</h3><p class="hero-n">{n}</p><p class="say">{say}</p><p class="src">{src}</p></figure>']
    nav = "".join(f'<li><a href="#p{i}"><b>{i}</b>{r[0]}</a></li>' for i, r in enumerate(s["r"], 1))
    reasons = "".join(f"""
    <section class="reason" id="p{i}">
      <div class="txt"><p class="no">{i} <span>/ 6</span></p><h2>{r[0]}</h2><p>{r[1]}</p><p class="fix"><b>{s['do']}</b>{r[2]}</p></div>
      {viz[i - 1]}
    </section>""" for i, r in enumerate(s["r"], 1))
    chain = "".join(f"<div><dt>{a}<span>{b}</span></dt><dd>{c}</dd></div>" for a, b, c in s["crow"])
    p0, lo, hi, st = s["price"]
    src = "".join(f'<li><b>{a}:</b> <a href="{u}" rel="noopener">{b}</a></li>' for a, b, u in SOURCES)
    return f"""
  <div class="progress" aria-hidden="true"></div>
  <main class="study" id="top">
    <header class="s-hero">
      <div><p class="eyebrow">{s['eye']}</p><h1>{s['h1']}</h1><p class="s-lead">{s['lead']}</p></div>
      <div>{curve_svg(l)}<p class="dots-cap"><b>{s['cap'][0]}</b><br>{s['cap'][1]}<small>{s['cap'][2]}</small></p></div>
    </header>
    <nav aria-label="{s['nav']}"><ol class="path">{nav}</ol></nav>{reasons}
    <div class="nums">
      <h2>{s['nums']}</h2>
      <div class="pair even">
        {bars(s['age'])}
        <div class="viz"><h3>{s['chains']}</h3><dl class="chain">{chain}</dl><p class="src">{s['chsrc']}</p></div>
      </div>
    </div>
    <div class="nums">
      <h2>{s['calc']}</h2>
      <p class="s-lead">{s['calcp']}</p>
      <div class="calc">
        <div class="viz inputs">
          <div class="inp"><label for="c_new">{s['sl'][0]} <b id="t_new"></b></label><input type="range" id="c_new" min="2" max="150" step="1" value="20"></div>
          <div class="inp"><label for="c_price">{s['sl'][1]} <b id="t_price"></b></label><input type="range" id="c_price" min="{lo}" max="{hi}" step="{st}" value="{p0}"></div>
          <div class="inp"><label for="c_more">{s['sl'][2]} <b id="t_more"></b></label><input type="range" id="c_more" min="1" max="12" step="1" value="3"></div>
        </div>
        <div class="result" aria-live="polite">
          <span>{s['res'][0]}</span><span class="bigv money" id="o_sum"></span>
          <div class="rw"><span>{s['res'][1]}</span><b id="o_year"></b></div>
          <div class="rw"><span>{s['res'][2]}</span><b id="o_each"></b></div>
          <small>{s['rnote']}</small>
        </div>
      </div>
    </div>
    <div class="meth">
      <details><summary>{s['m1']}</summary><div>{"".join(f"<p>{p}</p>" for p in s["m1p"])}</div></details>
      <details><summary>{s['m2']}</summary><div><ul>{src}</ul><p>{s['nohtml']}</p></div></details>
    </div>
    {founder}
  </main>
"""

def script(l):
    s = S[l]
    return """<script>
(function () {
  const bar = document.querySelector('.progress'), root = document.documentElement;
  function prog() { const h = root.scrollHeight - innerHeight; bar.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, scrollY / h) : 0) + ')'; }
  addEventListener('scroll', prog, { passive: true }); addEventListener('resize', prog); prog();
  if ('IntersectionObserver' in window) {
    root.classList.add('js');
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .25 });
    document.querySelectorAll('.viz').forEach((v) => io.observe(v));
  }
  const $ = (id) => document.getElementById(id), L = '%s', C = '%s';
  const money = (n) => C === 'Ft' || L === 'et-EE' ? n.toLocaleString(L) + '\\u00a0' + C : C + n.toLocaleString(L);
  function calc() {
    const n = +$('c_new').value, p = +$('c_price').value, m = +$('c_more').value;
    $('t_new').textContent = n; $('t_price').textContent = money(p); $('t_more').textContent = m;
    $('o_sum').textContent = money(n * 12 * p * m); $('o_year').textContent = n * 12; $('o_each').textContent = money(p * m);
  }
  ['c_new', 'c_price', 'c_more'].forEach((id) => $(id).addEventListener('input', calc)); calc();
})();
</script>
""" % (s["loc"], s["money"])

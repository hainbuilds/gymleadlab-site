"""Second study: why people stop going to the gym. Europe study, so it exists in all three languages."""
import json

PATHS = {"et": "/uuringud/miks-trennis-kaimine-lopetatakse/", "en": "/en/studies/why-people-stop-going-to-the-gym/", "hu": "/hu/kutatasok/miert-hagyjak-abba-az-edzest/"}

S = {
"et": dict(
 title="Miks inimesed trennis käimise lõpetavad", h1="Miks inimesed <span>trennis käimise lõpetavad</span>",
 desc='Ligi pooled liikmed lahkuvad esimese aasta jooksul. Kuus põhjust ja mida klubi saab ära teha. Põhineb Euroopa klubikettide aruannetel ja värsketel uuringutel.',
 eye="Gym Lead Labi uuring · Euroopa", card='Kuus põhjust, miks liikmed lahkuvad, ja mida klubi saab ära teha. Aluseks on 20 Euroopa suure klubiketi aruanded ja 12,4\xa0miljoni liikmesuse andmed.', go="Vaata uuringut →",
 lead='Lugesime läbi 20 Euroopa suure klubiketi aruanded ja värsked uuringud. Suurim neist hõlmab 12,4\xa0miljonit liikmesust. Siin on kuus põhjust, miks inimesed trennist loobuvad, ja mida klubi saab ära teha, et seda vältida.',
 cap=('46 liiget sajast', 'lahkub esimese aasta jooksul.', '38 riigi andmed, kõige rohkem Euroopast, 2024–2026'), nav="Kuus põhjust", do="Mida teha",
 r=[('Ei tea, millest alustada', 'Uus liige astub saali ega tea, mida esimesena teha. Küsida on ebamugav. Kahtlevad ka need, kes juba käivad: 44% algajatest pole kindlad, kas nad teevad harjutusi õigesti.', 'Näita esimesel korral ette kolm harjutust ja anna kaasa lihtne kava. Siis ei pea uus liige ise küsima.'),
    ('Harjumus ei teki', 'Kaks liiget kolmest käib esimesel kolmel kuul trennis harvem kui korra nädalas. Nemad püsivad liikmena umbes poole lühemat aega kui need, kes käivad vähemalt kaks korda nädalas.', 'Lepi esimene trenn kokku kohe liitumisel ja pange üheskoos paika ka kaks järgmist nädalat.'),
    ('Motivatsioon ja aeg saavad otsa', 'Alguses on hoog sees. Siis tuleb väsitav nädal ja uuesti minna on juba raskem. Kolm lahkujat neljast ei käinud liikmesuse viimasel kuul enam kordagi trennis.', 'Aita uuel liikmel valida kindlad trennipäevad ja kellaajad. Kui teda pole kaks nädalat näha olnud, kirjuta talle.'),
    ('Pole kellegagi koos käia', 'Iga viies harva liikuv eestimaalane ütleb, et üks peamisi takistusi on sobiva seltskonna puudumine. Rühmatrennis on seltskond juba olemas ja seal käijad püsivad liikmena kauem.', 'Luba uuel liikmel esimesel kuul sõber tasuta kaasa võtta. Kes tuleb üksi, sellele paku väikest algajate rühma.'),
    ('Järjekorrad ja külm vastuvõtt', 'Seadmete taga on järjekord, abi pole kelleltki küsida ja treenerid vahetuvad tihti. Suurbritannias ütles iga viies liikmesuse lõpetaja, et klubis oli liiga palju rahvast.', 'Uuri välja, millal on klubis kõige rohkem rahvast. Soovita algajatele vaiksemaid aegu ja ole tipptunnil ise saalis abiks.'),
    ('Raha kulub, aga kasu pole näha', 'Suurbritannias on hind praegu kõige sagedasem liikmesuse lõpetamise põhjus. Kes käib harva, sellele tundub iga kuumakse kallis.', 'Näita liikmele, kuidas ta on arenenud. Kui ta tahab lahkuda, paku pausi või soodsamat paketti.')],
 v1=('Soovib alustada jõutrenniga', '54%', 'inimestest, kes sooviksid jõutrenniga alustada, ei tea, kust pihta hakata.', '10 442 inimest 13 riigist, ka Põhjamaadest. Les Mills, 2026.'),
 v2=('Mida tihedamini käiakse, seda kauem püsitakse', [('Harvem kui kord nädalas', '11 kuud', 52, 'lo'), ('Vähemalt kaks korda nädalas', '22 kuud', 100, 'hi')], 'Trennis käimine esimesel 12 nädalal ja liikmesuse tavaline kestus. HFA, 12,4\xa0miljonit liikmesust, 2026.'),
 v3=('Mis takistab eestimaalasi liikumast', [('Väsimus', '50%', 50, ''), ('Huvi või viitsimise puudus', '40%', 40, ''), ('Ajapuudus', '36%', 36, '')], '378 eestimaalast, kes liiguvad harvem kui kord nädalas. Liikumisharrastuse kompetentsikeskus ja Turu-uuringute AS, 2025.'),
 v4=('Kui kaua liikmena püsitakse', [('Käib ainult jõusaalis', '1×', 55.6, 'lo'), ('Käib rühmatrennis', '1,8×', 100, 'hi')], 'SATS, Põhjamaade suurim klubikett, 2025.'),
 v5=('Mille pärast võidakse lahkuda', [('Kehv teenindus', '32%', 100, 'hi'), ('Tervis', '20%', 62, 'lo'), ('Treeneri vähene tugi', '15%', 47, 'hi')], 'Küsitleti ühe Portugali klubiketi 540 liiget. Ratola jt, 2025.'),
 v6=('Miks liikmesus lõpetati', [('Hind', '43%', 100, 'hi'), ('Ajapuudus', '25%', 58, 'lo'), ('Muutused elus', '25%', 58, 'lo')], 'Küsitlus Suurbritannias, üle 2000 inimese. PureGym, 2026.'),
 nums='Kui kaua liikmena püsitakse?', curve='Mitu liiget sajast on alles', cx=['algus', '3', '6 kuud', '1 aasta', '2 aastat'],
 scp='Panime Euroopa klubiketid ühele skaalale. Allpool saad arvutada, kui kaua püsitakse sinu klubis.',
 loy=('Kes püsib üle 18 kuu, jääb aastateks', 'David Lloydi liikmed, kes on käinud üle 18 kuu, püsivad keskmiselt lausa 84 kuud ehk umbes 7 aastat.', 'Kõik liikmed', 'Üle 18 kuu käinud liikmed', 'David Lloydi 2025. aasta aruanne. Kõigi liikmete kuud arvutasime lahkujate osakaalu põhjal.'),
 sch='Mitu kuud püsib keskmine liige',
 scl='Aastas lahkub 100 liikme kohta',
 mon='kuud',
 you='Sinu klubi',
 scn={'lf': ('LifeFit', 'Saksamaa'), 'dl': ('David Lloyd', 'Suurbritannia ja Euroopa'), 'bf': ('Basic-Fit', 'Euroopa suurim kett'), 'pg': ('PureGym', 'Suurbritannia'), 'tg': ('The Gym Group', 'Suurbritannia'), 'eu': ('Euroopa klubide keskmine', 'Churnedi andmestik')},
 scs='Basic-Fiti, PureGymi ja The Gym Groupi kuud on nende enda aruannetest. David Lloydi, LifeFiti ja Euroopa keskmise kuud arvutasime lahkujate osakaalu põhjal. Võrdlus on ligikaudne. Andmed aastatest 2025–2026.',
 sci=('Liikmeid kokku', 'Lahkub keskmiselt kuus'),
 sco=('Sinu klubis püsib liige keskmiselt', 'Aastas lahkub 100 liikme kohta', 'Kui püsitaks sama kaua kui David Lloydis, lahkuks aastas vähem', 'Sinu klubis püsitakse kauem kui David Lloydis'),
 scnote='Keskmine püsimise aeg = liikmete arv ÷ kuus lahkujate arv.',
 calc='Mida annab paar lisakuud?', calcp='Uut liiget on raske leida. Arvuta, kui palju teenib klubi juurde, kui liikmed püsivad veidi kauem.',
 sl=('Uusi liikmeid kuus', 'Kuumaks', 'Mitu kuud kauem püsitakse'), price=(62, 20, 200, 1), money="€", loc="et-EE",
 res=('Lisatulu aastas umbes', 'Uusi liikmeid aastas', 'Lisatulu ühe liikme kohta'), rnote='Ligikaudne arvutus, mitte lubadus. Uued liikmed aastas × kuumaks × lisakuud.',
 m1="Kuidas me seda uurisime?", m1p=['Vaatasime läbi 20 Euroopa suure klubiketi aastaaruanded, investoriesitlused ja kodulehed. Lisasime avaldatud uuringud selle kohta, miks liikmed lahkuvad. Ise me liikmeid ei küsitlenud.', 'Liikmena püsimise andmed pärinevad Health & Fitness Associationi 2026. aasta raportist: 12,4\xa0miljonit liikmesust 38 riigist, jaanuar 2024 kuni aprill 2026. Kõige rohkem andmeid on Euroopast, kuid need ei kirjelda iga riiki ega klubi.', 'Kõik numbrid on aastatest 2024–2026. Allikad on uurinud erinevaid klubisid, seepärast erinevad ka tulemused. Näiteks Churnedi andmetel lahkub Euroopas esimese aasta jooksul 68 uut liiget sajast. Meie kasutame suurema andmestiku tagasihoidlikumat numbrit.', 'Uuringud näitavad, mis lahkumisega kaasas käib, kuid ei tõesta, et just see lahkumise põhjustas. Osa lahkujaid võis minna lihtsalt teise klubisse.', 'Ketid mõõdavad püsimist erinevalt: ühed kuudes, teised aastas lahkujate osakaaluna. Viisime kõik samale kujule: kui kuus lahkub 5% liikmetest, püsib liige keskmiselt 100 ÷ 5 = 20 kuud. Basic-Fit on avaldanud mõlemad numbrid (umbes 4% kuus ja umbes 24 kuud) ja need lähevad kokku. PureGym ja The Gym Group ei selgita, kuidas nad keskmise arvutavad.'],
 m2="Kust numbrid pärit on?", nohtml="Ühegi nimetatud ettevõttega pole Gym Lead Lab seotud."),
"en": dict(
 title="Why people stop going to the gym", h1="Why people stop <span>going to the gym</span>",
 desc="Almost half of members leave within a year. Six reasons, and what a gym can do about each. Based on European gym chain reports and published studies.",
 eye="Gym Lead Lab research · Europe", card="Six reasons members leave, and what a gym can do about each. From the reports of 20 big European chains and data on 12.4 million memberships.", go="See the study →",
 lead="We read the reports of 20 big European gym chains, plus recent studies. The largest covers 12.4 million memberships. We picked out six reasons people leave. A gym can do something about most of them.",
 cap=("46 members in 100", "leave within the first year.", "38 countries, Europe the largest share, 2024–2026"), nav="Six reasons", do="What to do",
 r=[("They don't know where to start", "A new member walks in and doesn't know what to do first. Asking feels awkward. Even people who already train have doubts: 44% of beginners aren't sure their technique is right.", "On the first visit, show them three exercises and give them a simple plan to take away. Then they don't have to ask."),
    ('The habit never forms', 'In their first three months, two in three members train less than once a week. They stay about half as long as people who come at least twice a week.', "Book the first visit while they're joining, and plan the next two weeks together."),
    ('Motivation and time run out', "The start is easy. Then comes a busy week, and the next visit is harder. Three in four people who leave didn't come once in the last month of their membership.", 'Help new members pick a fixed day and time. If they miss two weeks, message them.'),
    ('They have nobody to go with', "Going alone is harder, and nobody notices if you don't turn up. In the UK, 7% of people who quit did so because their friends stopped going. In a group class, the others are already there.", "Let new members bring a friend for free in their first month. Offer a small beginners' group to those who come alone."),
    ('Queues and a cold welcome', "You wait for a machine, there's nobody to ask for help, and the trainers keep changing. In the UK, one in five people who cancelled said the gym was too busy.", 'Check when the gym is fullest. Point beginners to quieter times, and be on the floor yourself at peak hours.'),
    ("They pay but don't see the value", 'In the UK, cost is now the most common reason for cancelling. If you rarely go, every monthly payment feels expensive.', 'Show members what has improved. Before they leave, offer a pause or a smaller plan.')],
 v1=('Want to start strength training', '54%', "of people who want to start strength training don't know where to begin.", '10,442 people in 13 countries, including the Nordics. Les Mills, 2026.'),
 v2=('Members who come often stay longer', [('Less than once a week', '11 months', 52, 'lo'), ('At least twice a week', '22 months', 100, 'hi')], 'How often they came in the first 12 weeks, and how long they typically stayed. HFA, 12.4 million memberships, 2026.'),
 v3=('What stops people training', [('No motivation', '45%', 45, ''), ('No time', '35%', 35, ''), ('Illness or injury', '25%', 25, '')], 'People who exercise in Norway, Sweden, Denmark and Finland, from a survey of 4,002. Up to three answers each. SATS, 2025.'),
 v4=('How long members stay', [('Gym floor only', '1×', 55.6, 'lo'), ('Group classes', '1.8×', 100, 'hi')], 'SATS, the largest gym chain in the Nordics, 2025.'),
 v5=('What would make members quit', [('Poor service', '32%', 100, 'hi'), ('Health', '20%', 62, 'lo'), ('Too little help from trainers', '15%', 47, 'hi')], '540 members of a Portuguese gym chain. Ratola et al., 2025.'),
 v6=('Why people cancelled', [('Cost', '43%', 100, 'hi'), ('Not enough time', '25%', 58, 'lo'), ('Life changed', '25%', 58, 'lo')], 'UK survey of more than 2,000 people. PureGym, 2026.'),
 nums="How long members stay", curve="Members still there out of 100", cx=["start", "3 mo", "6 mo", "1 year", "2 years"],
 scp="We put Europe's gym chains on one scale. Below, you can work out how long members stay at your gym.",
 loy=('Past 18 months, they stay for years', "David Lloyd members who make it past 18 months stay 84 months on average. That's about 7 years.", 'All members', 'Members past 18 months', 'David Lloyd annual report 2025. We worked out the months for all members from the share who leave.'),
 sch='Months the average member stays',
 scl='Leavers a year per 100 members',
 mon='months',
 you='Your gym',
 scn={'lf': ('LifeFit', 'Germany'), 'dl': ('David Lloyd', 'UK and Europe'), 'bf': ('Basic-Fit', "Europe's largest chain"), 'pg': ('PureGym', 'UK'), 'tg': ('The Gym Group', 'UK'), 'eu': ('Average European gym', 'Churned dataset')},
 scs='The months for Basic-Fit, PureGym and The Gym Group come from their own reports. For David Lloyd, LifeFit and the European average we worked them out from the share who leave. The comparison is approximate. Data from 2025–2026.',
 sci=('Total members', 'Members who leave in an average month'),
 sco=('Your average member stays', 'Leavers a year per 100 members', "If they stayed as long as at David Lloyd, you'd lose this many fewer a year", "Your members stay longer than David Lloyd's"),
 scnote='Average stay = total members ÷ members who leave each month.',
 calc="What are a few more months worth?", calcp="New members are hard to find. See what it brings in when the ones you have stay a little longer.",
 sl=("New members a month", "Monthly price", "Extra months they stay"), price=(50, 15, 200, 1), money="€", loc="en-IE",
 res=("That adds about, per year", "People joining in a year", "Each member pays an extra"), rnote="A rough estimate, not a promise. New members a year × monthly price × extra months.",
 m1="How did we study this?", m1p=["We went through the annual reports, investor presentations and websites of 20 big European gym chains, and added published studies on why members leave. We didn't survey members ourselves.", "How long members stay comes from the Health & Fitness Association's 2026 report: 12.4 million memberships in 38 countries, January 2024 to April 2026. Europe has the largest share of the data, but the numbers don't describe every gym or country.", "All the numbers are from 2024–2026. Different sources measure different gyms. Churned's European data shows as many as 68 in 100 new members leaving within a year. We use the more cautious number from the larger dataset.", "The studies show what goes together with leaving. They don't prove that one causes the other. Someone who left a gym may also have joined another one.", "Chains measure this differently: some in months, others as the share of members who leave in a year. We turned them all into the same thing: if 5% leave each month, the average member stays 100 ÷ 5 = 20 months. Basic-Fit has published both numbers (about 4% a month and about 24 months), and they match. PureGym and The Gym Group don't explain how they work out their average."],
 m2="Where are the numbers from?", nohtml="Gym Lead Lab isn't affiliated with any of the companies named."),
"hu": dict(
 title="Miért hagyják abba az emberek az edzést?", h1="Miért hagyják abba <span>az emberek az edzést?</span>",
 desc="A tagok közel fele egy éven belül távozik. Hat ok, és hogy mit tehet ellene egy edzőterem. Európai láncok jelentései és kutatások alapján.",
 eye="Gym Lead Lab kutatás · Európa", card="Hat ok, amiért a tagok elmennek, és hogy mit tehet ellene egy edzőterem. 20 nagy európai lánc jelentései és 12,4 millió tagság adatai alapján.", go="Megnézem a kutatást →",
 lead="Átnéztük 20 nagy európai edzőteremlánc jelentéseit és a friss kutatásokat. A legnagyobb 12,4 millió tagság adataira épül. Hat okot emeltünk ki, amiért a tagok elmennek. A legtöbb ellen lehet tenni.",
 cap=("100 tagból 46", "az első évben távozik.", "38 ország adatai, a legtöbb Európából, 2024–2026"), nav="Hat ok", do="Mit tehetsz",
 r=[('Nem tudják, hogyan kezdjék', 'Az új tag belép a terembe, és nem tudja, mivel kezdje. Kérdezni kínos. Még az is bizonytalan, aki már jár: a kezdők 44%-a nem biztos benne, hogy jól végzi a gyakorlatokat.', 'Az első alkalommal mutass meg három gyakorlatot, és adj hozzá egy egyszerű tervet. Így nem kell kérdeznie.'),
    ('Nem alakul ki a szokás', 'Az első három hónapban három tagból kettő hetente egynél kevesebbszer edz. Ők nagyjából feleannyi ideig maradnak, mint azok, akik legalább hetente kétszer jönnek.', 'Már a csatlakozáskor beszéljétek meg az első edzést, és tervezzétek meg együtt a következő két hetet.'),
    ('Elfogy a kedv és az idő', 'Az elején visz a lendület. Aztán jön egy zsúfolt hét, és legközelebb már nehezebb elindulni. Négy távozóból három a tagsága utolsó hónapjában már egyszer sem járt a teremben.', 'Segíts az új tagnak fix napot és időpontot választani. Ha két hétig nem jön, írj neki.'),
    ('Nincs kivel menniük', 'Egyedül nehezebb elindulni, és az sem tűnik fel senkinek, ha valaki elmarad. Az Egyesült Királyságban a lemondók 7%-a azért hagyta abba, mert a barátai már nem jártak. Csoportos órán a többiek már ott vannak.', 'Az első hónapban az új tag hozhasson magával ingyen egy barátot. Aki egyedül jön, annak ajánlj egy kis kezdő csoportot.'),
    ('Sorban állás és hűvös fogadtatás', 'Várni kell a gépre, nincs kitől segítséget kérni, és folyton cserélődnek az edzők. Az Egyesült Királyságban minden ötödik lemondó szerint túl sokan voltak a teremben.', 'Nézd meg, mikor van a legnagyobb tömeg. A kezdőket irányítsd nyugodtabb időpontokra, csúcsidőben pedig legyél te is a teremben.'),
    ('Fizetnek, de nem látják az értelmét', 'Az Egyesült Királyságban ma az ár a lemondás leggyakoribb oka. Aki ritkán jár, annak minden havidíj drágának tűnik.', 'Mutasd meg a tagnak, miben fejlődött. Mielőtt elmegy, ajánlj szünetet vagy kisebb csomagot.')],
 v1=('Akik erősíteni szeretnének', '54%', 'azok közül, akik el szeretnék kezdeni az erősítést, nem tudja, hogyan fogjon hozzá.', '10 442 ember 13 országból. Les Mills, 2026.'),
 v2=('Aki gyakran jár, tovább marad', [('Hetente egynél kevesebbszer', '11 hónap', 52, 'lo'), ('Legalább heti kétszer', '22 hónap', 100, 'hi')], 'Milyen gyakran jártak az első 12 hétben, és jellemzően meddig maradtak. HFA, 12,4\xa0millió tagság, 2026.'),
 v3=('Mi akadályozza az embereket az edzésben', [('Nincs motiváció', '45%', 45, ''), ('Nincs idő', '35%', 35, ''), ('Betegség vagy sérülés', '25%', 25, '')], 'Sportoló emberek Norvégiában, Svédországban, Dániában és Finnországban, egy 4002 fős felmérésből. Legfeljebb három választ adhattak. SATS, 2025.'),
 v4=('Meddig maradnak a tagok', [('Csak a teremben edz', '1×', 55.6, 'lo'), ('Csoportos órára jár', '1,8×', 100, 'hi')], 'SATS, a legnagyobb északi edzőteremlánc, 2025.'),
 v5=('Mi miatt mennének el a tagok', [('Rossz kiszolgálás', '32%', 100, 'hi'), ('Egészségi ok', '20%', 62, 'lo'), ('Kevés segítség az edzőtől', '15%', 47, 'hi')], 'Egy portugál edzőteremlánc 540 tagja. Ratola és társai, 2025.'),
 v6=('Miért mondták le', [('Ár', '43%', 100, 'hi'), ('Nem volt idő', '25%', 58, 'lo'), ('Megváltozott az élete', '25%', 58, 'lo')], 'Több mint 2000 fős brit felmérés. PureGym, 2026.'),
 nums="Meddig maradnak a tagok", curve="Száz tagból ennyien vannak még ott", cx=["kezdés", "3 hó", "6 hó", "1 év", "2 év"],
 scp='Egy skálára tettük az európai edzőteremláncokat. Lejjebb kiszámolhatod, nálad mennyi ideig maradnak a tagok.',
 loy=('Aki 18 hónapnál tovább marad, évekig marad', 'A David Lloyd tagjai közül azok, akik túljutnak a 18. hónapon, átlagosan 84 hónapig maradnak. Ez nagyjából 7 év.', 'Összes tag', '18 hónapnál régebbi tagok', 'David Lloyd, 2025-ös éves jelentés. Az összes tag hónapjait a távozók arányából számoltuk ki.'),
 sch='Ennyi hónapig marad egy átlagos tag',
 scl='100 tagból évente távozik',
 mon='hónap',
 you='A te termed',
 scn={'lf': ('LifeFit', 'Németország'), 'dl': ('David Lloyd', 'Egyesült Királyság és Európa'), 'bf': ('Basic-Fit', 'Európa legnagyobb lánca'), 'pg': ('PureGym', 'Egyesült Királyság'), 'tg': ('The Gym Group', 'Egyesült Királyság'), 'eu': ('Átlagos európai terem', 'A Churned adatai')},
 scs='A Basic-Fit, a PureGym és a The Gym Group hónapjai a saját jelentéseikből származnak. A David Lloyd, a LifeFit és az európai átlag hónapjait a távozók arányából számoltuk ki. Az összehasonlítás közelítő. 2025–2026-os adatok.',
 sci=('Összes tag', 'Ennyien mennek el egy átlagos hónapban'),
 sco=('Nálad egy átlagos tag ennyi ideig marad', '100 tagból évente távozik', 'Ha addig maradnának, mint a David Lloydnál, évente ennyivel kevesebben mennének el', 'Nálad tovább maradnak, mint a David Lloydnál'),
 scnote='Átlagos idő = összes tag ÷ havonta távozó tagok.',
 calc="Mennyit ér pár plusz hónap?", calcp="Új tagot nehéz találni. Nézd meg, mennyit hoz, ha a meglévők kicsit tovább maradnak.",
 sl=("Új tagok havonta", "Havi bérlet ára", "Ennyi hónappal maradnak tovább"), price=(20000, 5000, 60000, 500), money="Ft", loc="hu-HU",
 res=("Ez évente körülbelül ennyit hoz", "Egy év alatt csatlakozik", "Egy tag ennyivel fizet többet"), rnote="Becslés, nem ígéret. Új tagok évente × havi bérlet × plusz hónapok.",
 m1="Hogyan vizsgáltuk?", m1p=["Átnéztük 20 nagy európai edzőteremlánc éves jelentéseit, befektetői prezentációit és weboldalait, és hozzávettük a tagok távozásáról megjelent kutatásokat. Mi magunk nem kérdeztünk meg tagokat.", "Hogy meddig maradnak a tagok, azt a Health & Fitness Association 2026-os jelentése mutatja: 12,4 millió tagság 38 országból, 2024 januárjától 2026 áprilisáig. A legtöbb adat Európából származik, de a számok nem írnak le minden termet és országot.", "Minden szám 2024 és 2026 közötti. A források más-más termeket mérnek. A Churned európai adatai szerint 100 új tagból akár 68 is elmegy egy éven belül. Mi a nagyobb adatbázis óvatosabb számát használjuk.", "A kutatások azt mutatják, mi jár együtt a távozással. Azt nem bizonyítják, hogy az egyik okozza a másikat. Aki elment egy teremből, akár egy másikba is átmehetett.", 'A láncok másképp mérnek: van, amelyik hónapokban, más az évente távozók arányában. Mindet közös alapra hoztuk: ha havonta a tagok 5%-a távozik, egy átlagos tag 100 ÷ 5 = 20 hónapig marad. A Basic-Fit mindkét számot közölte (havi kb. 4% és kb. 24 hónap), és ezek egyeznek. A PureGym és a The Gym Group nem írja le, hogyan számolja az átlagot.'],
 m2="Honnan vannak a számok?", nohtml="A Gym Lead Lab egyik említett céggel sem áll kapcsolatban."),
}

SOURCES = [
 ("46%, 78 / 66 / 54 / 36, 11 / 22", "Health & Fitness Association (Paul Bedford), 2026 Global Retention Report", "https://www.healthandfitness.org/global-fitness-study-finds-54-of-members-remain-active-after-one-year/"),
 ("3 / 4, 68%", "Churned, Gym Membership Retention Benchmark Report 2026", "https://www.churned.io/reports/gym-retention-benchmark-report-2026"),
 ("54%, 44%", "Les Mills, 2026 Global Fitness Report (n = 10,442)", "https://www.lesmills.com/us/articles/strength-has-a-confidence-crisis-heres-how-your-club-can-solve-it"),
 ("50%, 40%, 36%, 1 / 5 (Eesti)", "Liikumisharrastuse kompetentsikeskus, Turu-uuringute AS, 2025", "https://liigume.ee/wp-content/uploads/2025/11/Liikumisaktiivsuse-uuring-raport-2025.pdf"),
 ("32%, 20%, 15%", "Ratola et al., Possible reasons for exercise dropout in fitness centres, JPES 25 (9), 2025", "https://www.fitnessmanagement.de/kundenbindung-drop-out-fitnessstudio-science-news-studie/"),
 ("19% (1 / 5, UK)", "PPL PRS, 2025 (n = 500)", "https://pplprs.co.uk/uncategorised/most-brits-cancel-their-gym-memberships-on-the-51st-day-of-the-year-finds-ppl-prs-research"),
 ("43%, 25%, 7%", "PureGym, The UK Fitness Report 2026/27 (Censuswide, n > 2000)", "https://www.puregym.com/blog/uk-fitness-report-gym-statistics/"),
 ("45%, 35%, 25%", "SATS, Treningsrapporten 2026 (Verian, n = 4002)", "https://satsgroup.com/wp-content/uploads/2025/12/Treningsrapporten-2026_Norge.pdf"),
 ("1.8×", "SATS, Q3 2025", "https://storage.mfn.se/5c0ada6f-b7ac-4e1f-a7ed-5d9908d28095/sats-asa-q3-2025-presentation.pdf"),
 ("Basic-Fit", "Q3 2026 trading update", "https://assets.ctfassets.net/n2vcrsstbkc9/5rjjgnf6yCv2Vor5Y5mwkU/d2ebc5125edfacdd02219a279e7d9160/261021_Trading_Update_Q3_2026_BFIT.pdf"),
 ("PureGym", "Q2 2026 investor presentation", "https://s25.q4cdn.com/171963401/files/doc_financials/2026/q2/PureGym_Q2-26-Presentation.pdf"),
 ("The Gym Group", "Half-year results 2026", "https://www.tggplc.com/media/02sjcows/rns-hy26-final.pdf"),
 ("David Lloyd", "Annual report 2025", "https://imagelibrary.davidlloyd.co.uk/asset/1aeb6ffc-193c-4907-ac87-935f1203ade0/End-of-year-accounts-2025.pdf"),
 ("LifeFit", "Annual report 2025", "https://www.lifefit-group.com/sites/g/files/tbchtk416/files/2026-02/lfg_group_annual_report_2025_translation_en.pdf"),
]

CSS = """
.dots-cap small { display: block; margin-top: 6px; font-size: .8rem; color: var(--slate); }
.s-hero .curve { display: block; width: 100%; max-width: 440px; justify-self: center; }
.s-hero .dots-cap { max-width: 440px; }
.scale { display: grid; gap: 14px; }
.sc-you { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.sc-h { display: flex; justify-content: space-between; gap: 20px; margin-bottom: 8px; } .sc-h b { color: var(--paper); font-weight: 600; } .sc-h span { color: var(--slate); font-size: .88rem; text-align: right; }
.sc { list-style: none; margin: 0; padding: 0; }
.sc li { display: grid; grid-template-columns: 250px minmax(0, 1fr) 104px 52px; gap: 18px; align-items: center; padding: 11px 12px; margin: 0 -12px; border-radius: 12px; }
.sc .nm { font-weight: 600; color: var(--paper); line-height: 1.25; } .sc .nm small { display: block; font-weight: 400; font-size: .82rem; color: var(--slate); }
.sc .tr i { display: block; height: 16px; border-radius: 0 4px 4px 0; background: var(--blue); transition: width .35s; }
.sc b { font-size: 1.2rem; font-weight: 600; letter-spacing: -.02em; color: var(--paper); text-align: right; white-space: nowrap; } .sc .lv { text-align: right; color: var(--slate); font-variant-numeric: tabular-nums; }
.loyal { display: grid; grid-template-columns: 1fr 1.3fr; gap: 20px 48px; align-items: center; } .loyal h3 { font-size: 1.45rem; line-height: 1.2; letter-spacing: -.03em; margin: 0 0 10px; } .loyal p { margin: 0; }
@media (max-width: 860px) { .sc-you, .loyal { grid-template-columns: minmax(0, 1fr); }
  .sc li { grid-template-columns: minmax(0, 1fr) auto 34px; gap: 6px 12px; } .sc .tr { grid-row: 2; grid-column: 1 / -1; } .sc b { font-size: 1.08rem; } }
.result .bigv.money { font-size: clamp(2.5rem, 6vw, 4rem); letter-spacing: -.04em; }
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

def big(v):
    h, n, say, src = v
    return f'<figure class="viz"><h3>{h}</h3><p class="hero-n">{n}</p><p class="say">{say}</p><p class="src">{src}</p></figure>'

# Average stay in months and leavers a year per 100 members, all on one basis: months = 12 / yearly leavers share.
# David Lloyd 34.1% and LifeFit 33.8% of the opening member base (2025); Churned 8.4% a month (Jan-Sep 2026);
# Basic-Fit >24 (2026), PureGym 20, The Gym Group 18.5 months as reported. David Lloyd members past 18 months (about 7 years) have their own card.
SCALE = [("lf", 12 / .338, 33.8), ("dl", 12 / .341, 34.1), ("bf", 24, 50), ("pg", 20, 60), ("tg", 18.5, 1200 / 18.5), ("eu", 100 / 8.4, 8.4 * 12)]

def scale(s):
    def n(m):
        return (f"{m:.1f}" if m == 18.5 else f"{m:.0f}").replace(".", "." if s["loc"] == "en-IE" else ",")
    top = max(m for _, m, _ in SCALE)
    return "".join(f'<li><span class="nm">{s["scn"][k][0]}<small>{s["scn"][k][1]}</small></span><span class="tr"><i style="width:{m / top * 100:.1f}%"></i></span>'
                   f'<b>{n(m)} {s["mon"]}</b><span class="lv">{lv:.0f}</span></li>' for k, m, lv in SCALE)

def body(l, founder):
    s = S[l]
    viz = [big(v) if len(v) == 4 else bars(v) for v in (s[f"v{i}"] for i in range(1, 7))]
    nav = "".join(f'<li><a href="#p{i}"><b>{i}</b>{r[0]}</a></li>' for i, r in enumerate(s["r"], 1))
    reasons = "".join(f"""
    <section class="reason" id="p{i}">
      <div class="txt"><p class="no">{i} <span>/ 6</span></p><h2>{r[0]}</h2><p>{r[1]}</p><p class="fix"><b>{s['do']}</b>{r[2]}</p></div>
      {viz[i - 1]}
    </section>""" for i, r in enumerate(s["r"], 1))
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
      <p class="s-lead">{s['scp']}</p>
      <div class="scale">
        <div class="viz"><div class="sc-h"><b>{s['sch']}</b><span>{s['scl']}</span></div><ol class="sc" id="sc">{scale(s)}</ol><p class="src">{s['scs']}</p></div>
        <div class="viz loyal"><div><h3>{s['loy'][0]}</h3><p>{s['loy'][1]}</p></div>
          <div class="hb"><div class="r"><div class="l"><span>{s['loy'][2]}</span><b>35 {s['mon']}</b></div><div class="t"><i class="lo" style="width:41.9%"></i></div></div>
          <div class="r"><div class="l"><span>{s['loy'][3]}</span><b>84 {s['mon']}</b></div><div class="t"><i class="hi" style="width:100%"></i></div></div><p class="src">{s['loy'][4]}</p></div></div>
        <div class="sc-you">
          <div class="viz inputs"><h3>{s['you']}</h3>
            <div class="inp"><label for="y_all">{s['sci'][0]} <b id="t_all"></b></label><input type="range" id="y_all" min="20" max="3000" step="10" value="400"></div>
            <div class="inp"><label for="y_out">{s['sci'][1]} <b id="t_out"></b></label><input type="range" id="y_out" min="1" max="200" step="1" value="25"></div>
          </div>
          <div class="result" aria-live="polite">
            <span>{s['sco'][0]}</span><span class="bigv money" id="y_mon"></span>
            <div class="rw"><span>{s['sco'][1]}</span><b id="y_lv"></b></div>
            <div class="rw"><span id="y_lab">{s['sco'][2]}</span><b id="y_less"></b></div>
            <small>{s['scnote']}</small>
          </div>
        </div>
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
  const LAB = %s;
  function mine() {
    const all = +$('y_all').value, o = $('y_out'); o.max = Math.max(5, Math.round(all * .2)); const out = +o.value, m = all / out, lv = out * 12 / all * 100;
    const less = Math.round(out * 12 - all * .341), t = (m < 120 ? Math.round(m) : '120+') + ' ' + LAB[0];
    $('t_all').textContent = all.toLocaleString(L); $('t_out').textContent = out; $('y_mon').textContent = t; $('y_lv').textContent = Math.round(lv);
    $('y_lab').textContent = less > 0 ? LAB[1] : LAB[2]; $('y_less').textContent = less > 0 ? less.toLocaleString(L) : '✓';
  }
  ['y_all', 'y_out'].forEach((id) => $(id).addEventListener('input', mine)); mine();
  function calc() {
    const n = +$('c_new').value, p = +$('c_price').value, m = +$('c_more').value;
    $('t_new').textContent = n; $('t_price').textContent = money(p); $('t_more').textContent = m;
    $('o_sum').textContent = money(n * 12 * p * m); $('o_year').textContent = n * 12; $('o_each').textContent = money(p * m);
  }
  ['c_new', 'c_price', 'c_more'].forEach((id) => $(id).addEventListener('input', calc)); calc();
})();
</script>
""" % (s["loc"], s["money"], json.dumps([s["mon"], s["sco"][2], s["sco"][3]], ensure_ascii=False))

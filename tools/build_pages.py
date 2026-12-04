"""Builds /et/ and /en/ homepages and puts the Founding Gym Pilot offer into all three homepages (HU, ET, EN).
The Hungarian homepage (index.html) is the design source: its <style> block is reused, and only the marked
offer block and language switch are rewritten there. Run: python3 tools/build_pages.py (from the site folder).
Keep the offer wording identical in meaning across languages; change OFFER below when the offer changes."""
import json, re, pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
HU = ROOT / "index.html"
src = HU.read_text(encoding="utf-8")

EXTRA_CSS = """
/* language switch and pilot offer (tools/build_pages.py) */
.langs { display: inline-flex; border: 1px solid rgba(148,163,184,.25); border-radius: 999px; padding: 3px; background: var(--night-2); }
.langs a { font-size: .74rem; font-weight: 600; color: var(--slate); text-decoration: none; padding: 3px 9px; border-radius: 999px; }
.langs a[aria-current="page"] { background: rgba(148,163,184,.18); color: var(--paper); }
.offer-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
@media (max-width: 820px) { .offer-grid { grid-template-columns: 1fr; } }
.offer-grid h3 { margin: 0 0 12px; font-size: 1.08rem; font-weight: 600; letter-spacing: -.01em; }
.ticks { list-style: none; margin: 0; padding: 0; display: grid; gap: 8px; }
.ticks li { display: grid; grid-template-columns: 22px minmax(0, 1fr); color: var(--text); font-size: .96rem; line-height: 1.45; }
.ticks li::before { content: "✓"; color: var(--signal); font-weight: 700; }
.card.pay { border-color: rgba(198,244,50,.45); }
.zero { display: block; font-family: var(--f-logo); font-weight: 800; font-size: 3.4rem; line-height: 1; letter-spacing: -.04em; color: var(--signal); margin: 0 0 4px; }
.zero + span { display: block; color: var(--slate); font-size: .9rem; margin-bottom: 12px; }
.card p.note { margin: 10px 0 0; color: var(--text); font-size: .96rem; }
.card p.note + p.note { margin-top: 6px; color: var(--slate); }
.tiers { display: grid; gap: 10px; }
.tiers > div + div { border-top: 1px solid rgba(148,163,184,.2); padding-top: 10px; }
.tiers b { color: var(--paper); font-weight: 600; }
.tiers span { display: block; color: var(--slate); font-size: .93rem; margin-top: 2px; }
.offer-foot { display: flex; flex-wrap: wrap; gap: 14px 22px; align-items: center; }
.offer-foot .method { flex: 1 1 320px; }
.kitlink { display: inline-block; font-weight: 600; color: var(--signal); text-decoration: none; }
.kitlink:hover { text-decoration: underline; }
"""

OFFER = {
 "hu": dict(
  eyebrow="Alapító edzőtermi pilot · 5 hely",
  h2="Az első 5 edzőterem: 0 € előre, csak az eredményért fizetsz",
  lead="5 edzőtermet keresünk, akikkel együtt indítjuk el a rendszert. Te nem kockáztatsz semmit: ha nincs új tag, nekünk nem fizetsz semmit.",
  build_h="Amit felépítünk neked",
  build=["Érdeklődő oldal és próbaajánlat a weboldaladon",
         "Automatikus követés: e-mailek és WhatsApp-üzenetek az érdeklődőknek",
         "Értesítés neked minden új érdeklődőről",
         "10–15 kész Meta-hirdetéssablon és egy indító hívás",
         "Telefonos és első látogatási forgatókönyv a csapatodnak",
         "Havi 30 perces áttekintés a számokról"],
  pay_h="Amit fizetsz", zero="0 €", zero_sub="beállítás és havidíj 90 napig",
  pay=["Minden új tagért az első havi tagdíját. Nincs új tag, nincs számla.",
       "Szerződés nélkül. Bármikor kiszállhatsz, és minden, amit felépítettünk, a tiéd marad."],
  ask_h="Amit tőled kérünk",
  ask=["Legalább havi 300 € (kb. 120 000 Ft) hirdetési keret 90 napig, a saját hirdetési fiókodból",
       "Az új érdeklődőket 15 percen belül felhívod",
       "A rendszerben jelölöd, ki csatlakozott",
       "Engedély, hogy az eredményeket esettanulmányként bemutassuk"],
  after_h="90 nap után, ha folytatnád",
  tiers=[("Stúdió · 290 €/hó (kb. 115 000 Ft)", "A 490 € beállítási díj elmarad. Az a hónap, amikor 3-nál kevesebb új tag jön, ingyenes."),
         ("Pro · 490 €/hó (kb. 195 000 Ft)", "Az a hónap, amikor 5-nél kevesebb új tag jön, ingyenes."),
         ("Tagonként", "Maradsz a tagonkénti díjnál, havi minimum 150 €.")],
  fine="Új tagnak az számít, aki az űrlapon vagy a hirdetésen keresztül érkezett, és 30 napon belül csatlakozott. A forintösszegek tájékoztató jellegűek.",
  cta="Kérek egy helyet az 5-ből"),
 "et": dict(
  eyebrow="Esimesed 5 klubi",
  h2="Ette ei maksa midagi. Tasu tuleb ainult uute liikmete pealt.",
  lead="Otsime 5 klubi, kellega koos alustada. Sinu jaoks riski pole: kui uusi liikmeid ei tule, ei maksa sa meile sentigi.",
  build_h="Mida me teeme",
  build=["Päringulehe ja proovitrenni pakkumise sinu kodulehele",
         "Automaatsed e-kirjad ja WhatsAppi sõnumid igale huvilisele",
         "Teavituse sulle, kui tuleb uus päring",
         "10–15 valmis Meta reklaami ja abi nende käivitamisel",
         "Telefonikõne ja esimese külastuse skripti sinu meeskonnale",
         "Kord kuus 30-minutilise kokkuvõtte numbritest"],
  pay_h="Mida sa maksad", zero="0 €", zero_sub="esimesel 90 päeval pole liitumis- ega kuutasu",
  pay=["Iga uue liikme pealt tema esimese kuu tasu. Kui uusi liikmeid pole, pole ka arvet.",
       "Lepingut ei ole. Võid igal ajal lõpetada ja kõik tehtu jääb sulle."],
  ask_h="Mida ootame sinult",
  ask=["Vähemalt 300 € kuus reklaamile 90 päeva jooksul, sinu enda reklaamikontolt",
       "Uuele huvilisele helistad 15 minuti jooksul",
       "Märgid süsteemis ära, kes liitus",
       "Lubad tulemusi teistele klubidele näitena tutvustada"],
  after_h="Kui tahad pärast 90 päeva jätkata",
  tiers=[("Stuudio · 290 € kuus", "490 € liitumistasu jääb ära. Kui kuus tuleb alla 3 uue liikme, on see kuu tasuta."),
         ("Pro · 490 € kuus", "Kui kuus tuleb alla 5 uue liikme, on see kuu tasuta."),
         ("Liikme pealt", "Maksad edasi iga uue liikme pealt, aga vähemalt 150 € kuus.")],
  fine="Uueks liikmeks loeme inimese, kes tuli vormi või reklaami kaudu ja liitus 30 päeva jooksul. Hindadele lisandub käibemaks.",
  cta="Tahan ühte viiest kohast"),
 "en": dict(
  eyebrow="Founding Gym Pilot · 5 spots",
  h2="The first 5 gyms: €0 upfront, pay only for results",
  lead="We're looking for 5 gyms to launch the system with. You take no risk: if no new members join, you pay us nothing.",
  build_h="What we build for you",
  build=["A lead page and trial offer on your website",
         "Automatic email and WhatsApp follow-ups for new leads",
         "An alert to you for every new lead",
         "10–15 ready Meta ad templates and a launch call",
         "A phone and first-visit script for your team",
         "A 30-minute review of the numbers every month"],
  pay_h="What you pay", zero="€0", zero_sub="setup and monthly fee for 90 days",
  pay=["For each new member, their first month's fee. No new members, no invoice.",
       "No contract. Stop any time, and keep everything we built."],
  ask_h="What we ask from you",
  ask=["An ad budget of at least €300 a month for 90 days, in your own ad account",
       "You call new leads within 15 minutes",
       "You mark in the system who joined",
       "Permission to share the results as a case study"],
  after_h="After 90 days, if you want to continue",
  tiers=[("Studio · €290/month", "The €490 setup fee is waived. Any month with fewer than 3 new members is free."),
         ("Pro · €490/month", "Any month with fewer than 5 new members is free."),
         ("Per member", "Stay on a fee per new member, with a €150 monthly minimum.")],
  fine="A new member is someone who came through the form or an ad and joined within 30 days. Prices exclude VAT.",
  cta="Claim one of the 5 spots"),
}

def offer_section(l, sid):
    o = OFFER[l]
    li = lambda xs: "".join(f"<li>{html.escape(x)}</li>" for x in xs)
    tiers = "".join(f"<div><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>" for a, b in o["tiers"])
    pay = "".join(f'<p class="note">{html.escape(x)}</p>' for x in o["pay"])
    return f"""<!-- OFFER:START (generated by tools/build_pages.py) -->
    <section class="sec" id="{sid}" aria-labelledby="{sid}-title">
      <p class="eyebrow">{o['eyebrow']}</p>
      <h2 id="{sid}-title">{o['h2']}</h2>
      <p class="lead">{o['lead']}</p>
      <div class="offer-grid">
        <div class="card"><h3>{o['build_h']}</h3><ul class="ticks">{li(o['build'])}</ul></div>
        <div class="card pay"><h3>{o['pay_h']}</h3><b class="zero">{o['zero']}</b><span>{o['zero_sub']}</span>{pay}</div>
        <div class="card"><h3>{o['ask_h']}</h3><ul class="ticks">{li(o['ask'])}</ul></div>
        <div class="card"><h3>{o['after_h']}</h3><div class="tiers">{tiers}</div></div>
      </div>
      <div class="offer-foot"><p class="method">{o['fine']}</p><a class="cta" href="#top" data-to-form>{o['cta']}</a></div>
    </section>
    <!-- OFFER:END -->"""

def langs(cur):
    items = [("hu", "/", "HU"), ("et", "/et/", "ET"), ("en", "/en/", "EN")]
    a = "".join(f'<a href="{h}" hreflang="{l}" lang="{l}"' + (' aria-current="page"' if l == cur else "") + f">{t}</a>" for l, h, t in items)
    return f'<span class="langs" aria-label="Keel / Nyelv / Language">{a}</span>'

ALTS = """<link rel="alternate" hreflang="hu" href="https://gymleadlab.eu/">
<link rel="alternate" hreflang="et" href="https://gymleadlab.eu/et/">
<link rel="alternate" hreflang="en" href="https://gymleadlab.eu/en/">
<link rel="alternate" hreflang="x-default" href="https://gymleadlab.eu/en/">"""

style = src[src.index("<style>"):src.index("</style>")]
style = re.sub(r"\n/\* language switch and pilot offer.*", "", style, flags=re.S)  # idempotent
STYLE = style + EXTRA_CSS + "</style>"

# ---------- Hungarian page: in-place updates ----------
hu = src.replace(src[src.index("<style>"):src.index("</style>") + 8], STYLE)
hu = re.sub(r'<link rel="alternate" hreflang="hu"[^\n]*\n<link rel="alternate" hreflang="x-default"[^\n]*', ALTS, hu)
hu = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n)+<link rel="alternate" hreflang="x-default"[^\n]*', ALTS, hu)
hu = re.sub(r'\n[ \t]*<span class="langs"[^\n]*?</a></span>', "", hu)
hu = hu.replace('<a class="navlink" href="/mission/">Küldetésünk</a>', '<a class="navlink opt" href="/mission/">Küldetésünk</a>')
hu = hu.replace('<a class="navlink opt" href="#gyik">GYIK</a>', '<a class="navlink opt" href="#ajanlat">Ajánlat</a>\n      <a class="navlink opt" href="#gyik">GYIK</a>') if 'href="#ajanlat">Ajánlat' not in hu else hu
hu = hu.replace('</nav>\n  </header>', "  " + langs("hu") + '\n    </nav>\n  </header>', 1)
block = offer_section("hu", "ajanlat")
if "<!-- OFFER:START" in hu:
    hu = re.sub(r"<!-- OFFER:START.*?<!-- OFFER:END -->", block, hu, flags=re.S)
else:
    hu = hu.replace('    <section class="sec" aria-labelledby="alapito-title">', "    " + block + '\n\n    <section class="sec" aria-labelledby="alapito-title">', 1)
HU.write_text(hu, encoding="utf-8")

# ---------- Estonian and English pages ----------
P = {
 "et": dict(
  path="et", title="Rohkem liikmeid sinu spordiklubile | Gym Lead Lab",
  desc="Aitame Eesti spordiklubidel ja stuudiotel huvilistest liikmeid teha. Esimesed 5 klubi ei maksa midagi ette: tasu tuleb ainult uute liikmete pealt.",
  locale="et_EE", nav=[("#kuidas", "Kuidas see käib"), ("#uuring", "Uuring"), ("#pakkumine", "Pakkumine"), ("#kkk", "KKK")],
  mission=("/mission/?lang=et", "Missioon"), f_href="/mission/?lang=et", offer_id="pakkumine",
  status="Spordiklubidele ja stuudiotele", h1='Tahad oma klubisse <span>rohkem liikmeid?</span>',
  pitch="Seame üles kõik, mida on vaja, et huvilisest saaks liige. Ette maksma ei pea: maksad alles siis, kui uus liige liitub, ja ainult tema esimese kuu tasu.",
  email_label="E-post", email_ph="Sinu e-post", btn1="Soovin pakkumist",
  phone_label="Telefoninumber", phone_ph="Sinu telefoninumber", btn2="Saada",
  consent='Olen nõus, et Gym Lead Lab võtab minuga ühendust telefoni või e-posti teel. Täpsemalt <a href="#privacy">privaatsustingimustes</a>. Nõusoleku saan igal ajal tagasi võtta.',
  done_b="Aitäh, kätte saime!", done_s="Helistame sulle lähiajal.",
  fine='Kõigepealt e-post, siis telefoninumber. Helistame ja arutame, kas ja kuidas saame aidata. Kohustusi see kaasa ei too. <a href="#privacy">Privaatsus</a>',
  r_id="uuring", r_eyebrow="Gym Lead Labi uuring · Eesti", r_h2="Vaatasime läbi Eesti spordiklubide kodulehed",
  r_big="Ainult 14% kodulehtedest pakub proovitrenni või tutvumistreeningut. Ülejäänutel pole uuel inimesel lihtsat viisi alustada.",
  r_stats=[("437", "spordiklubi ja stuudiot üle Eesti, kokku 623 asukohta"), ("43%", "neist ei ole kodulehte üldse"), ("42%", "kodulehtedest ei ole ühtegi hinda"), ("77%", "asukohtadest on Google'is alla 20 arvustuse")],
  r_method="Kuidas me seda tegime: detsembris 2026 panime äriregistri ja Google Mapsi avalike andmete põhjal kokku Eesti spordiklubide, treeningstuudiote ja personaaltreenerite nimekirja. 437 ettevõttest 248-l on koduleht. 226 neist vaatasime läbi: kas lehel on hinnad, tunniplaan, proovitrenn ja võimalus online'is broneerida. Ühegi klubi nime ega tulemusi me ei avalda.",
  kit=("/kit/et/", "Tasuta juhend: 6 põhjust, miks huvilised sinu klubisse ei jõua →"),
  h_eyebrow="Kuidas see käib", h_id="kuidas", h_h2="Riski võtame meie. Sina maksad ainult uute liikmete eest.",
  steps=[("Lühike kõne", "15 minutiga vaatame koos sinu klubi ja numbrid üle ning näitame, kus huvilised kõige rohkem ära kukuvad. Kohustusi see kaasa ei too."),
         ("Paneme kõik püsti", "Teeme valmis päringulehe ja proovitrenni pakkumise, automaatsed sõnumid huvilistele ja reklaamid. Reklaamid jooksevad sinu enda kontolt."),
         ("Maksad ainult tulemuse eest", "Iga uue liikme pealt maksad tema esimese kuu tasu. Kord kuus vaatame koos numbrid üle: päringud, külastused, uued liikmed.")],
  f_eyebrow="Kes me oleme", f_alt="Hain Särg, Gym Lead Labi asutaja",
  f_quote="„Olen 8 aastat müügiga tegelenud ja müügimeeskondi juhtinud. Nüüd aitan spordiklubidel teha sama: vastata kiiresti, aidata inimesel otsus ära teha ja hoida teda kauem trennis.”",
  f_who="<b>Hain Särg</b>, Gym Lead Labi asutaja", f_facts="8 aastat müügis · üle 15 000 müügivestluse · üle 2100 müügi silmast silma",
  f_link="Miks ma Gym Lead Labi asutasin →",
  q_id="kkk", q_eyebrow="Korduma kippuvad küsimused", q_h2="Enne kui kirjutad",
  faq=[("Mis on Gym Lead Lab?", "Aitame spordiklubidel ja stuudiotel saada rohkem liikmeid. Paneme püsti süsteemi, mis võtab huvilistega kohe ühendust, teeme valmis reklaamid ja õpetame meeskonda müüma. Kõik põhineb meie enda uuringul: vaatasime läbi 437 Eesti spordiklubi ja stuudiot ning 249 Ameerika ja Euroopa ekspertide videot. Ettevõtte taga on Eesti firma OÜ Eulers."),
       ("Palju see maksab?", "Esimesel 90 päeval pole liitumis- ega kuutasu. Iga uue liikme pealt, kes tuleb vormi või reklaami kaudu ja liitub 30 päeva jooksul, maksad tema esimese kuu tasu. Reklaamile kulutad ise vähemalt 300 € kuus. Pärast 90 päeva saad jätkata 290 € või 490 € kuutasuga, maksta edasi liikme pealt või lõpetada."),
       ("Miks ma reklaamid ise kinni maksan?", "Nii jääb reklaamikonto ja kogu sinna kogunenud info sulle. Meie teeme reklaamid valmis ja aitame need käima panna, raha läheb otse Metale."),
       ("Kellele see sobib?", "Spordiklubidele, jõusaalidele, treeningstuudiotele, personaaltreeneritele, poksi- ja võitlusspordiklubidele, jooga- ja pilatesestuudiotele ning CrossFiti saalidele."),
       ("Kas pean lepingu sõlmima?", "Pikka lepingut ei ole. Tingimused lepime kokku lühikese kõne ajal ja paneme enne alustamist kirja. Võid igal ajal lõpetada ja kõik tehtu jääb sulle."),
       ("Mis saab pärast seda, kui olen kontaktid jätnud?", "Helistame ja räägime umbes 15 minutit, kas saame sinu klubi aidata. Kui saame, räägime tingimustest. Kui ei, ütleme seda ka otse.")],
  last_h2="Tahad oma klubisse rohkem liikmeid?", last_lead="Jäta e-post ja telefoninumber, me helistame.", last_cta="Soovin pakkumist",
  mission_line="Et rohkem inimesi vahetaks diivani trennisaali vastu.",
  privacy_h="Privaatsustingimused",
  privacy="""<p>Gym Lead Labi taga on OÜ Eulers (registrikood 14942836, Mäe tn 2a, Elva). Kontakt: hain.sarg@gmail.com</p>
      <h3>Milliseid andmeid kogume?</h3>
      <p>Ainult su e-posti aadressi ja telefoninumbrit ning selle, millega ja millal nõustusid. Kasutame neid, et sinuga ühendust võtta ja arutada, kas saame sinu klubi aidata. Andmeid töötleme sinu nõusolekul. Nõusoleku saad igal ajal tagasi võtta, kui kirjutad aadressile hain.sarg@gmail.com. Me ei müü su andmeid ega anna neid kellelegi edasi.</p>
      <h3>Kus andmeid hoitakse?</h3>
      <p>Andmed salvestab vormiteenus, mille kaudu kontaktid meieni jõuavad. Lehe fondid tulevad Google Fontsist, nii et su brauser saadab Google'ile su IP-aadressi. Analüütika- ega reklaamiküpsiseid me ei kasuta.</p>
      <h3>Kui kaua andmeid hoiame ja millised on sinu õigused?</h3>
      <p>Hoiame andmeid kuni 24 kuud pärast viimast suhtlust, kui sa just meie kliendiks ei saa. Võid igal ajal küsida, milliseid andmeid me sinu kohta hoiame, ja paluda neid parandada või kustutada: kirjuta hain.sarg@gmail.com. Kaebuse saad esitada Andmekaitse Inspektsioonile (www.aki.ee).</p>""",
  back="← Tagasi", foot_left="© 2026 Gym Lead Lab · OÜ Eulers",
  foot_links='<a href="/kit/et/">Tasuta juhend</a> · <a href="/mission/?lang=et">Missioon</a> · <a href="#privacy">Privaatsus</a>',
  js=dict(step2='Veel üks samm. E-post: <b></b> · <button type="button" class="linkbtn" id="back">muuda</button>',
          bad_email="See e-posti aadress ei tundu õige.",
          bad_phone="Kirjuta palun telefoninumber koos suunakoodiga, näiteks +372 5123 4567.",
          no_consent="Tee kasti linnuke, et saaksime sinuga ühendust võtta.",
          offline="Vorm pole veel ühendatud, nii et midagi ei saadetud. Proovi hiljem uuesti.",
          sending="Saadan…", error="Midagi läks valesti ja andmed ei jõudnud meieni. Proovi uuesti või kirjuta hain.sarg@gmail.com."),
  area="Estonia", service="Tulemuspõhine liikmete juurdetoomine spordiklubidele"),
 "en": dict(
  path="en", title="More members for your gym | Gym Lead Lab",
  desc="For independent gyms and studios: we build the system that turns enquiries into members. The first 5 gyms pay nothing upfront, only each new member's first month's fee.",
  locale="en_GB", nav=[("#how", "How it works"), ("#research", "Research"), ("#offer", "Offer"), ("#faq", "FAQ")],
  mission=("/mission/?lang=en", "Our mission"), offer_id="offer",
  status="For gyms that want to grow", h1='Want more members <span>in your gym?</span>',
  pitch="We build the system that turns interested people into members. You pay nothing upfront: only each new member's first month's fee.",
  email_label="Email address", email_ph="Your email address", btn1="Apply",
  phone_label="Phone number", phone_ph="Your phone number", btn2="Send",
  consent='I agree that Gym Lead Lab may contact me by phone and email about my application, as described in the <a href="#privacy">privacy notice</a>. I can withdraw my consent at any time.',
  done_b="Thanks, we've got it!", done_s="We'll call you soon to talk about how we can help.",
  fine='Two quick steps: email, then phone. We call you and talk, with no obligation, about whether we can help. <a href="#privacy">Privacy</a>',
  r_id="research", r_eyebrow="From Gym Lead Lab research · Estonia", r_h2="We read the websites of Estonia's gyms and studios",
  r_big="Only 14% of the Estonian gym and studio websites we read mention a free trial or intro offer. The rest give a new person no easy first step.",
  r_stats=[("437", "gyms and studios mapped across Estonia, 623 locations"), ("43%", "of those businesses have no website at all"), ("42%", "of the websites we read show no price"), ("77%", "of locations have fewer than 20 Google reviews")],
  r_method="Method: in December 2026 we listed Estonia's gyms, training studios and personal training businesses from public Business Register and Google Maps data. 248 of the 437 businesses have a website; we read 226 of them and checked for prices, a class schedule, a trial offer and online booking. We never publish any gym's name or result.",
  kit=("/kit/et/", "Free guide (in Estonian): 6 reasons people skip your gym →"),
  h_eyebrow="How it works", h_id="how", h_h2="We take the risk, you pay for new members",
  steps=[("A 15-minute call", "We look at your gym and your numbers together and show you where you lose the most interested people. No obligation."),
         ("We build the system", "A lead page and trial offer, automatic follow-ups and ready ad templates. You run the ads in your own account."),
         ("You pay only for new members", "For each new member, you pay their first month's fee. Every month we review enquiries, visits and new members together.")],
  f_eyebrow="Who's behind it", f_alt="Hain Särg, founder of Gym Lead Lab",
  f_quote="“I've spent 8 years selling face to face and leading sales teams. Now I help gyms do the same: answer fast, guide people to a yes, and keep them coming.”",
  f_who="<b>Hain Särg</b>, founder, Gym Lead Lab", f_facts="8 years in sales · 15,000+ sales conversations · 2,100+ sales made face to face",
  f_link="Why I started Gym Lead Lab →",
  q_id="faq", q_eyebrow="Questions", q_h2="Before you apply",
  faq=[("What is Gym Lead Lab?", "Gym Lead Lab helps independent gyms and studios get more members. We build the system that handles new enquiries, give you ready ad templates and train your team to sell. What we recommend is based on our own research: we mapped 437 gyms and studios in Estonia, speed-tested 213 gym websites in Budapest and analysed 249 expert videos from the US and Europe. The company is run by OÜ Eulers in Estonia."),
       ("How much does it cost?", "In the pilot, €0 upfront and €0 a month. For each new member who comes through the form or an ad and joins within 30 days, you pay their first month's fee. You spend at least €300 a month on ads in your own account. After 90 days you can continue at €290 or €490 a month, per member, or stop."),
       ("Why do I run the ads myself?", "So the ad account, the data and the whole history stay yours. We give you ready ad templates and help you launch; you pay Meta directly."),
       ("Who is it for?", "Independent gyms, studios, personal trainers, boxing and martial arts gyms, yoga and Pilates studios and CrossFit boxes in Estonia and Hungary."),
       ("Is there a contract?", "No long contract. We agree the terms on a short call and put them in writing before we start. You can stop any time, and everything we built stays yours."),
       ("What happens after I apply?", "We call you and spend about 15 minutes working out whether we can help your gym. If we can, we explain the terms. If not, we'll tell you honestly.")],
  last_h2="Want more members in your gym?", last_lead="Leave your email and phone number, and we'll call you.", last_cta="Apply",
  mission_line="Help more people choose the gym over the couch.",
  privacy_h="Privacy notice",
  privacy="""<p>Gym Lead Lab is run by OÜ Eulers (registry code 14942836, Mäe tn 2a, Elva, Estonia). Contact: hain.sarg@gmail.com</p>
      <h3>What data do we collect?</h3>
      <p>Only the email address and phone number you give us, and what you agreed to and when. We use them to contact you by phone and email and talk about whether we can help your gym. The legal basis is your consent, which you can withdraw at any time by emailing hain.sarg@gmail.com. We never sell or share your details.</p>
      <h3>Who stores it?</h3>
      <p>Your details are stored by the form service we use to receive applications. This page loads fonts from Google Fonts, so your browser sends your IP address to Google. We don't use analytics or advertising cookies.</p>
      <h3>How long do we keep it, and what are your rights?</h3>
      <p>We keep your details for up to 24 months after our last contact, unless you become a client. You can ask to see, correct or delete them at any time by emailing hain.sarg@gmail.com. You can also complain to the Estonian Data Protection Inspectorate (www.aki.ee) or your local data protection authority.</p>""",
  back="← Back", foot_left="© 2026 Gym Lead Lab · OÜ Eulers, Estonia",
  foot_links='<a href="/mission/?lang=en">Our mission</a> · <a href="#privacy">Privacy</a>',
  js=dict(step2='Last step. Applying with: <b></b> · <button type="button" class="linkbtn" id="back">change</button>',
          bad_email="Please enter a valid email address.",
          bad_phone="Please enter a phone number we can reach you on, ideally with the country code (e.g. +372).",
          no_consent="Please tick the box so we can contact you.",
          offline="Applications aren't connected yet, so nothing was sent. Please try again later.",
          sending="Sending…", error="Something went wrong and your details didn't reach us. Please try again, or email hain.sarg@gmail.com."),
  area="Europe", service="Pay-per-result member growth for gyms"),
}

def page(l):
    p = P[l]
    url = f"https://gymleadlab.eu/{p['path']}/"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": "https://gymleadlab.eu/#org", "name": "Gym Lead Lab", "url": "https://gymleadlab.eu/",
         "logo": "https://gymleadlab.eu/icon.png", "legalName": "OÜ Eulers", "founder": {"@id": "https://gymleadlab.eu/#founder"},
         "address": {"@type": "PostalAddress", "streetAddress": "Mäe tn 2a", "addressLocality": "Elva", "addressCountry": "EE"}},
        {"@type": "WebPage", "@id": url, "url": url, "name": p["title"], "inLanguage": l, "isPartOf": {"@id": "https://gymleadlab.eu/#website"}},
        {"@type": "Service", "name": p["service"], "provider": {"@id": "https://gymleadlab.eu/#org"}, "areaServed": p["area"], "description": p["desc"]},
        {"@type": "FAQPage", "inLanguage": l, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}]}
    nav = "\n      ".join(f'<a class="navlink opt" href="{h}">{t}</a>' for h, t in p["nav"])
    stats = "\n        ".join(f'<div class="card"><b>{n}</b><span>{t}</span></div>' for n, t in p["r_stats"])
    steps = "\n        ".join(f'<li class="card"><h3>{a}</h3><p>{b}</p></li>' for a, b in p["steps"])
    faq = "\n        ".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in p["faq"])
    big_num, big_rest = "14%", p["r_big"]
    js = p["js"]
    return f"""<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{p['title']}</title>
<meta name="description" content="{p['desc']}">
<link rel="canonical" href="{url}">
{ALTS}
<meta property="og:type" content="website">
<meta property="og:locale" content="{p['locale']}">
<meta property="og:site_name" content="Gym Lead Lab">
<meta property="og:title" content="{p['title']}">
<meta property="og:description" content="{p['desc']}">
<meta property="og:image" content="https://gymleadlab.eu/og.png">
<meta property="og:image:alt" content="Gym Lead Lab">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
<meta name="theme-color" content="#0B0F1A">
<link rel="icon" type="image/png" href="/icon.png">
<link rel="apple-touch-icon" href="/icon.png">
</head>
<body>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Sora:wght@700;800&display=swap">
{STYLE}

<div class="bg" aria-hidden="true">
  <div class="glow blue"></div>
  <div class="glow lime"></div>
  <div class="lines"></div>
</div>

<div class="shell">
  <header class="top">
    <a class="lockup" href="#top" aria-label="Gym Lead Lab">Gym Lead<span class="tag"><span>Lab</span></span></a>
    <nav class="nav" aria-label="Menu">
      {nav}
      <a class="navlink opt" href="{p['mission'][0]}">{p['mission'][1]}</a>
      {langs(l)}
    </nav>
  </header>

  <main class="center" id="top">
    <div class="box">
      <span class="status"><i aria-hidden="true"></i>{p['status']}</span>
      <h1>{p['h1']}</h1>
      <p class="pitch">{p['pitch']}</p>
      <form id="apply" novalidate>
        <div class="row" id="step1">
          <label class="sr" for="email">{p['email_label']}</label>
          <input id="email" name="email" type="email" placeholder="{p['email_ph']}" autocomplete="email" required>
          <button type="submit">{p['btn1']}</button>
        </div>
        <div id="step2" hidden>
          <div class="row">
            <label class="sr" for="phone">{p['phone_label']}</label>
            <input id="phone" name="phone" type="tel" placeholder="{p['phone_ph']}" autocomplete="tel" inputmode="tel" required>
            <button type="submit" id="send">{p['btn2']}</button>
          </div>
          <label class="consent" for="consent">
            <input id="consent" name="consent" type="checkbox" value="yes" required>
            <span id="consent-text">{p['consent']}</span>
          </label>
        </div>
        <input type="hidden" name="lang" value="{l}">
        <input type="hidden" name="source" value="gymleadlab.eu/{p['path']}/ homepage">
        <input type="hidden" name="consent_wording" id="consent_wording">
        <input type="hidden" name="consent_time" id="consent_time">
        <input type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px">
        <div class="done" id="done" hidden><b>{p['done_b']}</b><span>{p['done_s']}</span></div>
        <p class="msg" id="msg" role="status" aria-live="polite"></p>
        <p class="fine" id="fine">{p['fine']}</p>
      </form>
    </div>
  </main>

  <div class="more">
    <section class="sec" id="{p['r_id']}" aria-labelledby="{p['r_id']}-title">
      <p class="eyebrow">{p['r_eyebrow']}</p>
      <h2 id="{p['r_id']}-title">{p['r_h2']}</h2>
      <div class="card big">
        <span class="num">{big_num}</span>
        <p>{big_rest}</p>
      </div>
      <div class="stats">
        {stats}
      </div>
      <p class="method">{p['r_method']}</p>
      <a class="kitlink" href="{p['kit'][0]}">{p['kit'][1]}</a>
    </section>

    <section class="sec" id="{p['h_id']}" aria-labelledby="{p['h_id']}-title">
      <p class="eyebrow">{p['h_eyebrow']}</p>
      <h2 id="{p['h_id']}-title">{p['h_h2']}</h2>
      <ol class="steps">
        {steps}
      </ol>
    </section>

    {offer_section(l, p['offer_id'])}

    <section class="sec" aria-labelledby="founder-title">
      <p class="eyebrow" id="founder-title">{p['f_eyebrow']}</p>
      <div class="card founder">
        <img src="/mission/hain-sarg.png" width="132" height="132" alt="{p['f_alt']}" loading="lazy">
        <div>
          <blockquote>{p['f_quote']}</blockquote>
          <p class="who">{p['f_who']}</p>
          <p class="facts">{p['f_facts']}</p>
          <a href="{p.get('f_href', '/mission/?lang=en')}">{p['f_link']}</a>
        </div>
      </div>
    </section>

    <section class="sec" id="{p['q_id']}" aria-labelledby="{p['q_id']}-title">
      <p class="eyebrow">{p['q_eyebrow']}</p>
      <h2 id="{p['q_id']}-title">{p['q_h2']}</h2>
      <div class="faq">
        {faq}
      </div>
    </section>

    <section class="sec last" aria-labelledby="last-title">
      <h2 id="last-title">{p['last_h2']}</h2>
      <p class="lead">{p['last_lead']}</p>
      <a class="cta" href="#top" data-to-form>{p['last_cta']}</a>
    </section>
  </div>

  <p class="mission">{p['mission_line']}</p>

  <section id="privacy" aria-labelledby="privacy-title">
    <div class="legal">
      <h2 id="privacy-title">{p['privacy_h']}</h2>
      {p['privacy']}
      <a class="back" href="#top">{p['back']}</a>
    </div>
  </section>

  <footer class="foot">
    <span>{p['foot_left']}</span>
    <span>{p['foot_links']}</span>
  </footer>
</div>

<script>
const CONFIG = {{ endpoint: 'https://formspree.io/f/xljbynza' }};
const T = {json.dumps(js, ensure_ascii=False)};
document.querySelectorAll('[data-to-form]').forEach((a) => a.addEventListener('click', (e) => {{
  e.preventDefault();
  const step1 = document.getElementById('step1');
  document.getElementById('top').scrollIntoView({{ behavior: 'smooth', block: 'center' }});
  const target = step1.hidden ? document.getElementById('phone') : document.getElementById('email');
  setTimeout(() => target.focus({{ preventScroll: true }}), 400);
}}));
(function () {{
  const form = document.getElementById('apply');
  const step1 = document.getElementById('step1');
  const step2 = document.getElementById('step2');
  const email = document.getElementById('email');
  const phone = document.getElementById('phone');
  const msg = document.getElementById('msg');
  const fine = document.getElementById('fine');
  const fineStart = fine.innerHTML;
  const live = /^https:\\/\\//.test(CONFIG.endpoint);
  function showStep2() {{
    step1.hidden = true; step2.hidden = false; msg.textContent = '';
    fine.innerHTML = T.step2;
    fine.querySelector('b').textContent = email.value.trim();
    fine.querySelector('#back').addEventListener('click', () => {{ step2.hidden = true; step1.hidden = false; email.focus(); fine.innerHTML = fineStart; }});
    phone.focus();
  }}
  form.addEventListener('submit', (e) => {{
    e.preventDefault();
    if (!step1.hidden) {{
      if (!email.checkValidity()) {{ msg.textContent = T.bad_email; email.focus(); return; }}
      showStep2(); return;
    }}
    if (phone.value.replace(/\\D/g, '').length < 7) {{ msg.textContent = T.bad_phone; phone.focus(); return; }}
    const consent = document.getElementById('consent');
    if (!consent.checked) {{ msg.textContent = T.no_consent; consent.focus(); return; }}
    document.getElementById('consent_wording').value = document.getElementById('consent-text').textContent.trim();
    document.getElementById('consent_time').value = new Date().toISOString();
    if (!live) {{ msg.textContent = T.offline; return; }}
    const send = document.getElementById('send');
    send.disabled = true; msg.textContent = T.sending;
    fetch(CONFIG.endpoint, {{ method: 'POST', body: new FormData(form), headers: {{ Accept: 'application/json' }} }})
      .then((r) => {{
        if (!r.ok) throw new Error(String(r.status));
        step2.hidden = true; fine.hidden = true; msg.textContent = '';
        document.getElementById('done').hidden = false;
      }})
      .catch(() => {{ send.disabled = false; msg.textContent = T.error; }});
  }});
}})();
</script>

</body>
</html>
"""

for l in ("et", "en"):
    d = ROOT / P[l]["path"]
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(page(l), encoding="utf-8")
print("built hu (updated), et, en")

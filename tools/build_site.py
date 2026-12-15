"""Builds the waitlist version of gymleadlab.eu. Run from the site folder: python3 tools/build_site.py

Writes: / (Estonian, default), /en/, /hu/, the Studies pages, the /et/ redirect and sitemap.xml, and refreshes
the header of the mission and guide pages. Change wording in T below, never in the generated pages.
The earlier full-offer site is the git tag full-offer-site-2026-12-15 (branch archive/full-offer-site)."""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://gymleadlab.eu"
LANGS = ("et", "en", "hu")  # menu order; the first is the default
NAMES = {"et": "Eesti", "en": "English", "hu": "Magyar"}
HOME = {"et": "/", "en": "/en/", "hu": "/hu/"}
STUDIES = {"et": "/uuringud/", "en": "/en/studies/", "hu": "/hu/kutatasok/"}
MISSION = {l: f"/mission/?lang={l}" for l in LANGS}
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import study_stop
STOP = study_stop.PATHS
STUDY_ET = "/uuringud/miks-huvilised-ei-joua/"
KIT = {l: f"/kit/{l}/" for l in LANGS}

T = {
 "et": dict(
  locale="et_EE", title="Rohkem liikmeid sinu klubisse | Gym Lead Lab",
  desc="Aitame spordiklubidel ja stuudiotel huvilistest liikmeid teha. Liitu ootenimekirjaga.",
  mission_nav="Missioon", studies_nav="Uuringud", menu="Menüü",
  h1="Aitame spordiklubidel <span>rohkem liikmeid saada</span>",
  pitch="Et huviline jõuaks trenni, saaks liikmeks ja käiks seal ka aasta pärast. Liitu ootenimekirjaga ja kirjutame sulle, kui võtame uusi klubisid juurde.",
  reads="Uuringud, millest võib abi olla",
  email="E-posti aadress", btn="Liitu ootenimekirjaga", join="Liitun",
  fine='Kirjutame ainult ootenimekirja asjus. Loobuda saad igal ajal. <a href="#privacy">Privaatsus</a>',
  done="Oled nimekirjas!", done2="Kirjutame sulle, kui võtame uusi klubisid juurde.",
  js=dict(bad="Selline e-posti aadress ei tundu õige.", sending="Saadan…", error="Midagi läks viltu ja andmed ei jõudnud meieni. Proovi uuesti või kirjuta hain.sarg@gmail.com."),
  foot="© 2026 Gym Lead Lab · OÜ Eulers", privacy="Privaatsus",
  legal="""<h2 id="privacy-title">Privaatsustingimused</h2>
      <p>Gym Lead Labi taga on OÜ Eulers (registrikood 14942836, Mäe tn 2a, Elva). Kontakt: hain.sarg@gmail.com</p>
      <h3>Mis andmeid kogume?</h3>
      <p>E-posti aadressi ja aja, millal nimekirjaga liitusid. Muud mitte. Kirjutame sulle ainult ootenimekirja asjus. Andmeid töötleme sinu nõusolekul. Kui tahad nõusoleku tagasi võtta, kirjuta hain.sarg@gmail.com. Andmeid ei müü ega anna me kellelegi edasi.</p>
      <h3>Kus andmed asuvad?</h3>
      <p>Andmed salvestab vormiteenus, mille kaudu kontaktid meieni jõuavad. Lehe fondid laaditakse Google Fontsist, seega näeb Google su IP-aadressi. Analüütika- ja reklaamiküpsiseid siin lehel pole.</p>
      <h3>Kui kaua andmeid hoiame ja mis õigused sul on?</h3>
      <p>Kui sa meie kliendiks ei saa, kustutame andmed hiljemalt 24 kuud pärast viimast suhtlust. Igal ajal võid küsida, mis andmed meil sinu kohta on, ja paluda neid parandada või kustutada: kirjuta hain.sarg@gmail.com. Kaebusega saad pöörduda Andmekaitse Inspektsiooni (www.aki.ee).</p>""",
  back="← Tagasi",
  s_title="Uuringud | Gym Lead Lab", s_desc="Käisime läbi Eesti spordiklubide kodulehed. Vaata, mida leidsime.",
  s_h1="Uuringud", s_lead="Uurime, mis klubidele päriselt liikmeid toob, ja jagame tulemusi siin.",
  r_eyebrow="Gym Lead Labi uuring · Eesti", r_h="Käisime läbi Eesti spordiklubide kodulehed",
  num="14%", num_p="Proovitrenni pakub vaid 14% kodulehtedest. Teistel peab uus inimene ise välja mõtlema, kuidas alustada.",
  stats=[("437", "klubi ja stuudiot üle Eesti, 544 asukohta"), ("42%", "kodulehtedest hinda ei leia")],
  how="Kuidas me seda mõõtsime?",
  method="Detsembris 2026 koostasime äriregistri ja Google Mapsi avalike andmete põhjal nimekirja Eesti spordiklubidest, treeningstuudiotest ja personaaltreeneritest. Kodulehe leidsime 248 ettevõttel 437-st. Neist 226 käisime läbi ja panime kirja, kas seal on hinnad, tunniplaan, proovitrenn ja online-broneerimine. Klubide nimesid ega tulemusi me ei avalda."),
 "en": dict(
  locale="en_GB", title="More members for your gym | Gym Lead Lab",
  desc="We help gyms and studios turn interested people into members. Join the waitlist.",
  mission_nav="Mission", studies_nav="Studies", menu="Menu",
  h1="We help gyms <span>get more members</span>",
  pitch="So people who are curious about your gym come in, become members and are still there a year later. Join the waitlist and we'll email you when we take on new gyms.",
  reads="Research that might help you",
  email="Your email address", btn="Join the waitlist", join="Join",
  fine='We\'ll only email you about the waitlist. You can leave at any time. <a href="#privacy">Privacy</a>',
  done="You're on the waitlist!", done2="We'll email you when we open for new gyms.",
  js=dict(bad="Please enter a valid email address.", sending="Sending…", error="Something went wrong and your details didn't reach us. Please try again, or email hain.sarg@gmail.com."),
  foot="© 2026 Gym Lead Lab · OÜ Eulers, Estonia", privacy="Privacy",
  legal="""<h2 id="privacy-title">Privacy notice</h2>
      <p>Gym Lead Lab is run by OÜ Eulers (registry code 14942836, Mäe tn 2a, Elva, Estonia). Contact: hain.sarg@gmail.com</p>
      <h3>What data do we collect?</h3>
      <p>Only your email address and when you joined the waitlist. We only email you about the waitlist. The legal basis is your consent, which you can withdraw at any time by emailing hain.sarg@gmail.com. We never sell or share your details.</p>
      <h3>Who stores it?</h3>
      <p>Your details are stored by the form service we use to receive sign-ups. This page loads fonts from Google Fonts, so your browser sends your IP address to Google. We don't use analytics or advertising cookies.</p>
      <h3>How long do we keep it, and what are your rights?</h3>
      <p>We keep your details for up to 24 months after our last contact, unless you become a client. You can ask to see, correct or delete them at any time by emailing hain.sarg@gmail.com. You can also complain to the Estonian Data Protection Inspectorate (www.aki.ee) or your local data protection authority.</p>""",
  back="← Back",
  s_title="Studies | Gym Lead Lab", s_desc="What we've learned about how gyms win new members.",
  s_h1="Studies", s_lead="We study what actually brings gyms new members, and share the results here.",
  r_eyebrow="Gym Lead Lab research · Europe and the US", r_h="What we studied to find out what works",
  num="249", num_p="We analysed 249 expert videos on what brings gyms new members, from 14 gym-growth companies.",
  stats=[("7", "countries: the US, the UK, Ireland, Germany, the Netherlands, Spain and Italy"), ("5", "published studies, including a 13,000-person European one")],
  how="", method='<a href="/kit/hu/research.html">Read the full research →</a>'),
 "hu": dict(
  locale="hu_HU", title="Több tag az edzőtermedbe | Gym Lead Lab",
  desc="Segítünk az edzőtermeknek és stúdióknak, hogy az érdeklődőkből tagok legyenek. Iratkozz fel a várólistára.",
  mission_nav="Küldetés", studies_nav="Kutatások", menu="Menü",
  h1="Segítünk, hogy <span>több tagja legyen az edzőtermednek</span>",
  pitch="Hogy az érdeklődők eljussanak az első edzésre, tagok legyenek, és egy év múlva is járjanak. Iratkozz fel a várólistára, és írunk, amikor új termeket fogadunk.",
  reads="Kutatások, amelyek segíthetnek",  email="Az e-mail-címed", btn="Feliratkozom a várólistára", join="Feliratkozom",
  fine='Csak a várólistával kapcsolatban írunk. Bármikor leiratkozhatsz. <a href="#privacy">Adatvédelem</a>',
  done="Rajta vagy a listán!", done2="Írunk, amikor új termeket fogadunk.",
  js=dict(bad="Kérjük, adj meg egy érvényes e-mail-címet.", sending="Küldés…", error="Valami hiba történt, és az adataid nem érkeztek meg. Próbáld újra, vagy írj a hain.sarg@gmail.com címre."),
  foot="© 2026 Gym Lead Lab · OÜ Eulers, Észtország", privacy="Adatvédelem",
  legal="""<h2 id="privacy-title">Adatkezelési tájékoztató</h2>
      <p>A Gym Lead Lab üzemeltetője az OÜ Eulers (cégjegyzékszám: 14942836, székhely: Mäe tn 2a, Elva, Észtország). Kapcsolat: hain.sarg@gmail.com</p>
      <h3>Milyen adatokat kezelünk?</h3>
      <p>Csak az e-mail-címedet, valamint azt, hogy mikor iratkoztál fel. Kizárólag a várólistával kapcsolatban írunk neked. Az adatkezelés jogalapja a hozzájárulásod, amelyet bármikor visszavonhatsz egy e-maillel a hain.sarg@gmail.com címre. Az adataidat nem adjuk el, és nem adjuk tovább másnak.</p>
      <h3>Ki tárolja az adatokat?</h3>
      <p>Az adataidat az az űrlapkezelő szolgáltatás tárolja, amelyen keresztül a feliratkozásokat fogadjuk. Az oldal a betűtípusokat a Google Fonts szolgáltatásból tölti be, ezért a böngésződ elküldi az IP-címedet a Google-nek. Analitikai és hirdetési sütiket nem használunk.</p>
      <h3>Meddig őrizzük meg, és milyen jogaid vannak?</h3>
      <p>Az adataidat az utolsó kapcsolatfelvételtől számítva legfeljebb 24 hónapig őrizzük meg, kivéve, ha az ügyfelünk leszel. Bármikor kérheted, hogy megnézhesd, kijavítsuk vagy töröljük őket: írj a hain.sarg@gmail.com címre. Panaszt tehetsz a Nemzeti Adatvédelmi és Információszabadság Hatóságnál (NAIH, www.naih.hu) vagy az észt adatvédelmi hatóságnál (www.aki.ee) is.</p>""",
  back="← Vissza",
  s_title="Kutatások | Gym Lead Lab", s_desc="Megmértük a budapesti edzőtermek weboldalait. Nézd meg az eredményt.",
  s_h1="Kutatások", s_lead="Azt kutatjuk, mi hoz valóban új tagokat az edzőtermeknek, és itt megosztjuk az eredményeket.",
  r_eyebrow="A Gym Lead Lab kutatásaiból · Budapest", r_h="Megmértük a budapesti edzőtermek weboldalait",
  num="92%", num_p="Az általunk tesztelt 213 budapesti edzőtermi weboldal 92%-a 3 másodpercnél tovább tölt be telefonon. Ennyit nem minden érdeklődő vár ki.",
  stats=[("213", "budapesti edzőtermi weboldalt teszteltünk mobilon"), ("8,3 mp", "a betöltési idő mediánja telefonon")],
  how="Hogyan mértük?",
  method='A Google Térképen listázott 420 budapesti edzőterem 239 egyedi weboldalát teszteltük Google Lighthouse mobilteszttel (ugyanez fut a PageSpeed Insightsban), és azt mértük, mikor jelenik meg a fő tartalom. 21 oldal nem volt elérhető, 5 link nem edzőtermi weboldal volt, így 213 maradt. Egyetlen edzőterem nevét vagy eredményét sem tesszük közzé. A sajátodat ingyen megmérheted a <a href="https://pagespeed.web.dev/" rel="noopener">PageSpeed Insights</a> oldalán.'),
}

# ---------- language switcher ----------
def flag(l, uid=""):
    if l == "hu":
        return '<svg class="f" viewBox="0 0 3 2" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="3" height="2" fill="#477050"/><rect width="3" height="1.333" fill="#fff"/><rect width="3" height=".667" fill="#CE2939"/></svg>'
    if l == "et":
        return '<svg class="f" viewBox="0 0 33 21" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="33" height="21" fill="#fff"/><rect width="33" height="14" fill="#000"/><rect width="33" height="7" fill="#0072CE"/></svg>'
    c = f"uk{uid}"
    return (f'<svg class="f" viewBox="0 0 60 30" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><clipPath id="{c}"><path d="M30,15h30v15zv15h-30zh-30v-15zv-15h30z"/></clipPath>'
            f'<rect width="60" height="30" fill="#012169"/><path d="M0,0L60,30M60,0L0,30" stroke="#fff" stroke-width="6"/><path d="M0,0L60,30M60,0L0,30" clip-path="url(#{c})" stroke="#C8102E" stroke-width="4"/>'
            '<path d="M30,0v30M0,15h60" stroke="#fff" stroke-width="10"/><path d="M30,0v30M0,15h60" stroke="#C8102E" stroke-width="6"/></svg>')

SWITCH_JS = "<script>if(!window.__gllLang){window.__gllLang=1;document.addEventListener('click',function(e){document.querySelectorAll('details.gll-lang[open]').forEach(function(d){if(!d.contains(e.target))d.open=false})});document.addEventListener('keydown',function(e){if(e.key==='Escape')document.querySelectorAll('details.gll-lang[open]').forEach(function(d){d.open=false})})}</script>"
CHEV = '<svg class="chev" viewBox="0 0 10 10" aria-hidden="true"><path d="M2 3.5 5 6.5 8 3.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def switcher(cur, hrefs, data_set=False):
    def item(l):
        state = "true" if data_set else "page"
        cur_attr = f' aria-current="{state}"' if l == cur else (' aria-current="false"' if data_set else "")
        ds = f' data-set="{l}"' if data_set else ""
        return f'<a href="{hrefs[l]}" hreflang="{l}" lang="{l}"{ds}{cur_attr}>{flag(l, "-" + l)}<span>{NAMES[l]}</span></a>'
    return (f'<details class="gll-lang"><summary aria-label="Keel / Language / Nyelv: {NAMES[cur]}"><span class="gll-cur">{flag(cur, "-cur")}</span>{CHEV}</summary>'
            f'<div class="gll-menu">{"".join(map(item, LANGS))}</div></details>{SWITCH_JS}')

# ---------- shared page parts ----------
CSS = (ROOT / "tools" / "site.css").read_text(encoding="utf-8")
LOGO = 'Gym Lead<span class="tag"><span>Lab</span></span>'

def alternates(paths):
    if len(paths) < 2:
        return ""
    out = [f'<link rel="alternate" hreflang="{l}" href="{BASE}{paths[l]}">' for l in LANGS]
    return "\n".join(out + [f'<link rel="alternate" hreflang="x-default" href="{BASE}{paths[LANGS[0]]}">'])

def links(l, current=""):
    t = T[l]
    items = (("mission", MISSION), ("studies", STUDIES))
    return '<span class="links">' + "".join(
        f'<a class="navlink" href="{u[l]}"' + (' aria-current="page"' if k == current else "") + f'>{t[k + "_nav"]}</a>' for k, u in items) + "</span>"

def page(l, paths, title, desc, body, current="", script="", schema=None, css="", image="/og.png"):
    t, e = T[l], html.escape
    ld = f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>\n' if schema else ""
    return f"""<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{paths[l]}">
{alternates(paths)}
<meta property="og:type" content="website">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:site_name" content="Gym Lead Lab">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{BASE}{image}">
<meta property="og:url" content="{BASE}{paths[l]}">
<meta name="twitter:card" content="summary_large_image">
{ld}<meta name="theme-color" content="#0B0F1A">
<link rel="icon" type="image/png" href="/icon.png">
<link rel="apple-touch-icon" href="/icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Sora:wght@700;800&display=swap">
<style>
{CSS}{css}</style>
</head>
<body>
<!-- Generated by tools/build_site.py: edit that file, not this one -->
<div class="bg" aria-hidden="true"><div class="glow blue"></div><div class="glow lime"></div><div class="lines"></div></div>
<div class="shell">
  <header class="top">
    <a class="lockup" href="{HOME[l]}" aria-label="Gym Lead Lab">{LOGO}</a>
    <nav class="nav" aria-label="{t['menu']}">
      {links(l, current)}
      {switcher(l, {**STUDIES, **paths})}
    </nav>
  </header>
{body}
  <footer class="foot">
    <span>{t['foot']}</span>
    <span><a href="{HOME[l]}#privacy">{t['privacy']}</a></span>
  </footer>
</div>
{script}</body>
</html>
"""

FORM_JS = """<script>
(function () {
  const ENDPOINT = 'https://formspree.io/f/xljbynza';
  const M = %s;
  const form = document.getElementById('waitlist'), msg = document.getElementById('msg'), btn = form.querySelector('button');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!form.email.checkValidity()) { msg.textContent = M.bad; form.email.focus(); return; }
    document.getElementById('consent_wording').value = document.getElementById('fine').textContent.trim();
    document.getElementById('consent_time').value = new Date().toISOString();
    btn.disabled = true; msg.textContent = M.sending;
    fetch(ENDPOINT, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
      .then(function (r) {
        if (!r.ok) throw new Error(String(r.status));
        form.hidden = true; document.getElementById('done').hidden = false;
      })
      .catch(function () { btn.disabled = false; msg.textContent = M.error; });
  });
})();
</script>
"""

# two small study cards below the sign-up: number, what it means, title, link
READS = {
 "et": [("14%", "Eesti klubide kodulehtedest on proovitrenn", "6 peamist põhjust, miks huvilised spordiklubisse ei jõua", STUDY_ET),
        ("46%", "liikmetest lahkub esimese aasta jooksul", None, None)],
 "en": [("249", "expert videos behind this free guide", "6 reasons people skip your gym, and how to fix them", KIT["en"]),
        ("46%", "of members leave within their first year", None, None)],
 "hu": [("92%", "a budapesti edzőtermi weboldalaknak 3 másodpercnél tovább tölt be", "Megmértük a budapesti edzőtermek weboldalait", STUDIES["hu"]),
        ("46%", "a tagoknak egy éven belül elmegy", None, None)],
}

def reads(l):
    out = []
    for n, what, title, url in READS[l]:
        title, url = title or study_stop.S[l]["title"], url or STOP[l]
        out.append(f'<a class="card read" href="{url}"><span class="n">{n}</span><span class="w">{what}</span><h3>{title} <span aria-hidden="true">→</span></h3></a>')
    return "".join(out)

def home(l):
    t = T[l]
    body = f"""
  <main class="center" id="top">
    <div class="box">
      <h1>{t['h1']}</h1>
      <p class="pitch">{t['pitch']}</p>
      <form id="waitlist" novalidate>
        <label class="sr" for="email">{t['email']}</label>
        <div class="row">
          <input id="email" name="email" type="email" placeholder="{t['email']}" autocomplete="email" required>
          <button type="submit">{t['join']}</button>
        </div>
        <input type="hidden" name="lang" value="{l}">
        <input type="hidden" name="source" value="gymleadlab.eu{HOME[l]} waitlist">
        <input type="hidden" name="consent_wording" id="consent_wording">
        <input type="hidden" name="consent_time" id="consent_time">
        <input type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px">
        <p class="msg" id="msg" role="status" aria-live="polite"></p>
        <p class="fine" id="fine">{t['fine']}</p>
      </form>
      <div class="done" id="done" role="status" hidden><b>{t['done']}</b><span>{t['done2']}</span></div>
    </div>
  </main>
  <section class="reads" aria-labelledby="reads-title">
    <h2 id="reads-title">{t['reads']}</h2>
    <div class="reads-g">{reads(l)}</div>
  </section>
  <section id="privacy" aria-labelledby="privacy-title">
    <div class="legal">
      {t['legal']}
      <a class="back" href="#top">{t['back']}</a>
    </div>
  </section>
"""
    org = {"@context": "https://schema.org", "@type": "Organization", "@id": BASE + "/#org", "name": "Gym Lead Lab",
           "url": BASE + "/", "logo": BASE + "/icon.png", "legalName": "OÜ Eulers",
           "address": {"@type": "PostalAddress", "streetAddress": "Mäe tn 2a", "addressLocality": "Elva", "addressCountry": "EE"}}
    return page(l, HOME, t["title"], t["desc"], body, script=FORM_JS % json.dumps(t["js"], ensure_ascii=False), schema=org)

GUIDE = {
 "en": dict(head="Free guide", eyebrow="Free guide · 2027", title="6 reasons people skip your gym, and how to fix them",
  items=["The 6 places gyms lose interested people, each with a fix", "10 ready-to-send messages and a 5-day follow-up plan"], btn="Get the free guide", imgs=["g-landing", "g-messages", "g-cover"]),
 "hu": dict(head="Ingyenes csomag", eyebrow="Ingyenes · 2027", title="2027-es Taglétszám-növelő Csomag: két rövid riport",
  items=["Mit kérdeznek a budapestiek, mielőtt edzőtermet választanak", "A 6 pont, ahol az érdeklődők elvesznek, és a javításuk", "A riportok angol nyelvűek"], btn="Kérem a csomagot", imgs=["r2-landing", "r2-messages", "r1-cover"]),
}

def dots(on):
    return '<i class="on"></i>' * on + "<i></i>" * (100 - on)

def guide_card(l):
    g = GUIDE[l]
    imgs = "".join(f'<img src="{KIT[l]}assets/{n}.png" width="150" height="212" alt="">' for n in g["imgs"])
    return f"""<section class="sec" aria-labelledby="guide-title">
      <h2 id="guide-title">{g['head']}</h2>
      <a class="card guide" href="{KIT[l]}">
        <div class="pages">{imgs}</div>
        <div><span class="g-eyebrow">{g['eyebrow']}</span><h3>{g['title']}</h3><ul>{"".join(f"<li>{i}</li>" for i in g["items"])}</ul><span class="g-btn">{g['btn']} →</span></div>
      </a>
    </section>"""

def study_et():
    prices = [("alla 20 €", 6), ("20–39 €", 20), ("40–59 €", 26), ("60–79 €", 20), ("80–99 €", 21), ("100–119 €", 12), ("120 € ja rohkem", 10)]
    cols = "".join(f'<div role="img" aria-label="{k}: {n} klubi" title="{k}: {n} klubi"><b>{n}</b><i style="height:{n * 6.5:g}px"></i></div>' for k, n in prices)
    rows = "\n        ".join(f"<tr><th>Kuuhind {k}</th><td>{n} / 115</td></tr>" for k, n in prices)
    body = (ROOT / "tools/study_et.html").read_text(encoding="utf-8").replace("{{DOTS}}", dots(14)).replace("{{COLS}}", cols).replace("{{ROWS}}", rows).replace("{{FOUNDER}}", founder("et", FIRST_STORY))
    title, desc = "6 peamist põhjust, miks huvilised spordiklubisse ei jõua | Gym Lead Lab", "Kuus kohta, kus huviline enne esimest trenni kaob, ja mida sellega teha. Uurisime 226 Eesti spordiklubi kodulehte."
    schema = {"@context": "https://schema.org", "@type": "Article", "headline": "6 peamist põhjust, miks huvilised spordiklubisse ei jõua", "inLanguage": "et", "datePublished": "2026-12-15",
              "author": {"@type": "Person", "name": "Hain Särg"}, "publisher": {"@type": "Organization", "name": "Gym Lead Lab"}}
    return page("et", {"et": STUDY_ET}, title, desc, body, current="studies", schema=schema, image="/uuringud/miks-huvilised-ei-joua/og.png",
                css=(ROOT / "tools/study_et.css").read_text(encoding="utf-8"), script="<script>\n" + (ROOT / "tools/study.js").read_text(encoding="utf-8") + "</script>\n")

# photo card with the start of the mission letter, then the closing waitlist bar (below the studies)
FOUNDER = {
 "et": dict(h="Trenni alustamist ei peaks keegi kartma",
  p="Trennis käin iga päev ja ilma selleta ma oma päeva ette ei kujuta. Gym Lead Labi tegin sellepärast, et liiga paljud jäävad saalist eemale hirmu pärast. Seda tahan muuta. Aitame klubidel teha esimese sammu lihtsaks ja turvaliseks.",
  role="Gym Lead Labi asutaja", heart="See on mulle südameasi.", link="Loe, miks ma selle projektiga alustasin →",
  last="Tahad klubisse rohkem liikmeid?", sub="Liitu ootenimekirjaga ja kirjutame sulle, kui võtame uusi klubisid juurde."),
 "en": dict(h="No one should be afraid to start",
  p="I'm deeply passionate about fitness and I train every day. I created this company with one purpose: to help more people overcome the fear of going to the gym. We help gyms make that first step easy and safe.",
  role="founder, Gym Lead Lab", heart="This is a passion project of mine.", link="Read why I started this project →",
  last="Want more members in your gym?", sub="Join the waitlist and we'll email you when we take on new gyms."),
 "hu": dict(h="Senkinek se kelljen félnie az első edzéstől",
  p="Szenvedélyesen szeretem a sportot, és minden nap edzek. Ezt a céget egyetlen céllal hoztam létre: hogy minél több embernek segítsek legyőzni a félelmet, ami visszatartja attól, hogy elmenjen az edzőterembe. Segítünk az edzőtermeknek, hogy az első lépés könnyű és biztonságos legyen.",
  role="alapító, Gym Lead Lab", heart="Ez nekem szívügyem.", link="Olvasd el, miért kezdtem bele ebbe a projektbe →",
  last="Szeretnél több tagot az edzőtermedbe?", sub="Iratkozz fel a várólistára, és írunk, amikor új termeket fogadunk."),
}

# the second study (why people stop) tells Hain's own story about weekly meetings instead
STOP_STORY = {
 "et": dict(h="Lihtsam on jätkata, kui keegi sind ootab",
  p="Juhtisin Ameerikas tiime ja koolitasin tudengeid. Õpetasin neile kasulikke oskusi ja aitasin neil inimesena kasvada. Märkasin, et kõige rohkem aitasid head iganädalased kohtumised. Kui keegi sind igal nädalal ootab, püsib huvi alles, õppimisest saab harjumus ja pooleli jätta on palju raskem. Usun, et trenniga on samamoodi."),
 "en": dict(h="It's easier to keep going when someone expects you",
  p="I used to lead teams in America, training college students in good skills and character. What I noticed is how much a good weekly meeting mattered. When someone expected them every week, it was much easier for them to stay in the program, stay interested and make learning a habit. I believe the gym works the same way."),
 "hu": dict(h="Könnyebb folytatni, ha valaki számít rád",
  p="Amerikában csapatokat vezettem, és egyetemistákat képeztem: hasznos készségeket tanítottam nekik, és segítettem, hogy emberileg is fejlődjenek. Azt vettem észre, hogy a jó heti találkozók segítettek a legtöbbet. Ha valaki minden héten számított rájuk, könnyebben maradtak a programban, megmaradt az érdeklődésük, és szokásukká vált a tanulás. Hiszem, hogy az edzéssel is így van."),
}

# the first study (why people never reach the gym, Estonian only) tells his sales story
FIRST_STORY = dict(h="Müüma õppisin uksest uksele käies",
  p="Müügiga olen tegelenud kaheksa aastat. Viis suve, neist kolm Alaskal, müüsin Ameerikas uksest uksele õppematerjale. Seal sain selgeks, et pealekäimisest pole kasu. Tuleb küsida, kuulata ja teha järgmine samm lihtsaks. Spordiklubis on samamoodi: inimene tahab alustada, aga keegi peab teda esimese sammuga aitama.")

def founder(l, story=None):
    f = {**FOUNDER[l], **(story or {})}
    return f"""<section class="card founder" aria-labelledby="founder-title">
      <img src="/mission/hain-portrait.png" width="250" height="298" alt="Hain Särg, {f['role']}" loading="lazy">
      <div>
        <h2 id="founder-title">{f['h']}</h2>
        <p class="catch-p">{f['p']}</p>
        <p class="who"><b>Hain Särg</b>, {f['role']}</p>
        <p class="passion">{f['heart']} <a href="{MISSION[l]}">{f['link']}</a></p>
      </div>
    </section>
    <section class="last" aria-labelledby="last-title">
      <h2 id="last-title">{f['last']}</h2>
      <p>{f['sub']}</p>
      <a class="cta" href="{HOME[l]}">{T[l]['btn']}</a>
    </section>"""

def study_stop_page(l):
    s = study_stop.S[l]
    schema = {"@context": "https://schema.org", "@type": "Article", "headline": s["title"], "inLanguage": l, "datePublished": "2026-12-15",
              "author": {"@type": "Person", "name": "Hain Särg"}, "publisher": {"@type": "Organization", "name": "Gym Lead Lab"}}
    return page(l, STOP, s["title"] + " | Gym Lead Lab", s["desc"], study_stop.body(l, founder(l, STOP_STORY[l])), current="studies", schema=schema, image=STOP[l] + "og.png",
                css=(ROOT / "tools/study_et.css").read_text(encoding="utf-8") + study_stop.CSS, script=study_stop.script(l))

def stop_card(l):
    s = study_stop.S[l]
    return f"""<a class="card feature line" href="{STOP[l]}">
      <div><span class="g-eyebrow">{s['eye']}</span><h2>{s['title']}</h2><p>{s['card']}</p><span class="g-btn">{s['go']}</span></div>
      <div class="f-viz" aria-hidden="true">{study_stop.curve_svg(l)}<p>{s['cap'][0]} {s['cap'][1].rstrip('.')}</p></div>
    </a>"""

def studies(l):
    t = T[l]
    stats = "".join(f'<div class="card"><b>{n}</b><span>{s}</span></div>' for n, s in t["stats"])
    method = f'<p class="method">{t["method"]}</p>'
    if t["how"]:
        method = f'<details class="how"><summary>{t["how"]}</summary>{method}</details>'
    if l == "et":
        content = f"""<div class="lib"><a class="card feature" href="{STUDY_ET}">
      <div><span class="g-eyebrow">{t['r_eyebrow']}</span><h2>6 peamist põhjust, miks huvilised spordiklubisse ei jõua</h2><p>Kuus kohta, kus inimene enne esimest trenni kaob, ja mida sellega teha. 226 kodulehte, hinnad ja kalkulaator.</p><span class="g-btn">Vaata uuringut →</span></div>
      <div class="f-viz" aria-hidden="true"><div class="dots">{dots(14)}</div><p>14 kodulehel sajast on proovitrenn kirjas</p></div>
    </a>
    {stop_card(l)}</div>"""
    else:
        content = f"""<section class="sec" aria-labelledby="study-title">
      <p class="eyebrow">{t['r_eyebrow']}</p>
      <h2 id="study-title">{t['r_h']}</h2>
      <div class="card big"><span class="num">{t['num']}</span><p>{t['num_p']}</p></div>
      <div class="stats">{stats}</div>
      {method}
    </section>
    {stop_card(l)}
    {guide_card(l)}"""
    body = f"""
  <main class="more" id="top">
    <div class="head"><h1>{t['s_h1']}</h1><p class="pitch">{t['s_lead']}</p></div>
    {content}
    {founder(l)}
  </main>
"""
    return page(l, STUDIES, t["s_title"], t["s_desc"], body, current="studies")

def write(url, text):
    f = ROOT / url.strip("/") / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")

for l in LANGS:
    write(HOME[l], home(l))
    write(STUDIES[l], studies(l))
    write(STOP[l], study_stop_page(l))

write(STUDY_ET, study_et())

# Estonian used to live at /et/: keep old links working
write("/et/", f"""<!doctype html>
<html lang="et"><head><meta charset="utf-8"><title>Gym Lead Lab</title>
<link rel="canonical" href="{BASE}/"><meta name="robots" content="noindex">
<script>location.replace('/' + location.search + location.hash)</script>
<meta http-equiv="refresh" content="0; url=/"></head>
<body><a href="/">gymleadlab.eu</a></body></html>
""")

# ---------- hand-written pages: refresh only the language switcher ----------
def put_switch(path, cur, hrefs, data_set=False):
    f = ROOT / path
    s = f.read_text(encoding="utf-8")
    s, n = re.subn(r'<details class="gll-lang">.*?</details>(<script>if\(!window\.__gllLang\).*?</script>)?',
                   lambda m: switcher(cur, hrefs, data_set), s, count=1, flags=re.S)
    assert n == 1, f"no language switcher in {path}"
    f.write_text(s, encoding="utf-8")

for l in LANGS:
    put_switch(f"kit/{l}/index.html", l, KIT)
    f = ROOT / f"kit/{l}/index.html"
    s = re.sub(r'<span class="links">.*?</span>', "", f.read_text(encoding="utf-8"), flags=re.S)
    assert s.count('<span class="hdr-r">') == 1
    f.write_text(s.replace('<span class="hdr-r">', '<span class="hdr-r">' + links(l)), encoding="utf-8")
put_switch("mission/index.html", LANGS[0], {l: f"?lang={l}" for l in LANGS}, data_set=True)

# ---------- sitemap ----------
def entry(url, paths=None):
    alt = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{BASE}{paths[l]}"/>' for l in LANGS) if paths else ""
    return f"  <url>\n    <loc>{BASE}{url}</loc>{alt}\n  </url>\n"
urls = "".join(entry(p[l], p) for p in (HOME, STUDIES, STOP) for l in LANGS) + entry(STUDY_ET) + entry("/mission/") + "".join(entry(KIT[l]) for l in LANGS)
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + "</urlset>\n", encoding="utf-8")
print("built: home and studies in", ", ".join(LANGS), "+ /et/ redirect, switchers, sitemap")

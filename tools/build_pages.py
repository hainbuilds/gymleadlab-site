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
.langs a { display: inline-flex; align-items: center; gap: 6px; }
.langs svg { width: 20px; height: 14px; border-radius: 3px; display: block; box-shadow: 0 0 0 1px rgba(255,255,255,.15); }
.langs a:not([aria-current="page"]) svg { opacity: .8; }
.navcta { font-size: .88rem; font-weight: 600; color: var(--signal); text-decoration: none; }
.navcta:hover { text-decoration: underline; }
.navcta { white-space: nowrap; }
.navcta .short { display: none; }
@media (max-width: 520px) { .navcta .long { display: none; } .navcta .short { display: inline; } .nav { gap: 12px; } }
@media (max-width: 520px) { .langs a span { display: none; } }
.offer-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }
.stats { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.how summary { cursor: pointer; font-size: .85rem; color: var(--slate); }
.how .method { margin-top: 8px; }
.legal h1 { margin: 0 0 6px; font-size: clamp(1.8rem, 4vw, 2.4rem); letter-spacing: -.03em; font-weight: 600; line-height: 1.1; }
.legal ul { margin: 0; padding-left: 20px; color: var(--slate); font-size: .96rem; display: grid; gap: 4px; }
.legal ul + p, .legal p + ul { margin-top: 8px; }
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
.price small { display: block; font-size: .74rem; letter-spacing: .14em; text-transform: uppercase; color: var(--slate); margin-bottom: 6px; }
.price + .price { margin-top: 16px; padding-top: 16px; border-top: 1px solid rgba(148,163,184,.18); }
.price .zero { margin: 0; }
.fee { display: block; font-family: var(--f-logo); font-weight: 800; font-size: 2rem; line-height: 1.05; letter-spacing: -.03em; color: var(--paper); }
.ask-big { margin: 0 0 6px; font-size: 1.55rem; font-weight: 600; line-height: 1.2; letter-spacing: -.02em; color: var(--paper); }
.ask-sub { margin: 0; color: var(--slate); font-size: .96rem; }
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
  eyebrow="Alapító edzőtermi pilot · 5 hely Magyarországon",
  h2="Az első 5 magyarországi edzőterem: 0 € előre, nekünk csak az új tagokért fizetsz",
  lead='A hirdetéseket, a hirdetési keretet, a hívásokat és a foglalásokat mi intézzük. Ha nincs új tag, nem fizetsz semmit.',
  build_h='Amit mi csinálunk',
  build=['Érdeklődő oldal és próbaajánlat', 'Instagram- és Facebook-hirdetések, a hirdetési keretet mi fizetjük', 'Minden érdeklődőt felhívunk, és időpontot foglalunk neki nálad', 'Emlékeztetők, hogy az érdeklődők el is jöjjenek'],
  build_short=['Érdeklődő oldal és próbaajánlat', 'Hirdetések a mi költségünkön', 'Hívások és időpontfoglalás', 'Emlékeztetők az edzés előtt'],
  zero_label='Előre',
  fee_label='Minden új tagért',
  fee='2 havi tagdíj',
  ask_big='Fogadd az érdeklődőket.',
  ask_sub='Minden mást mi intézünk.',
  pay_h='Amit fizetsz',
  zero='0 €',
  zero_sub='beállítás és havidíj, a hirdetéseket is mi fizetjük',
  pay=['Minden új tagért két havi tagdíjat. Nincs új tag, nincs számla.', 'Nincs hosszú távú szerződés, bármikor kiszállhatsz.'],
  ask_h='A te részed',
  ask=['Fogadod a hozzád foglalt érdeklődőket. Minden mást mi intézünk.'],
  terms_ask=['Fogadod a hozzád foglalt érdeklődőket', 'A rendszerben jelölöd, ki csatlakozott', 'Engedély, hogy az eredményeket esettanulmányként bemutassuk'],
  after_h='90 nap után',
  after_p='Ha a pilot beválik, a 90. nap végén ajánlatot adunk a folytatásra. Te döntöd el, hogy folytatod-e.',
  fine='Nincs hosszú távú szerződés. Nincs új tag, nincs számla. <a href="/feltetelek/">Minden feltétel →</a>',
  catch=('Hol a csapda?', 'Az eladásban a bizalom kiépítése a legnehezebb. Hiszek abban, hogy ha segítek elérni a céljaidat, utána is szívesen dolgozol majd velem. Ha a projekt 90 nap alatt beválik, felajánlom, hogy fizetős ügyfélként folytassuk. Ha az ár megfelel, és megtérül a vállalkozásodnak, abból mi is profitálunk.', 'alapító'),
  cta="Kérek egy helyet az 5-ből"),
 "et": dict(
  eyebrow="Viis esimest klubi Eestis",
  h2="Ette ei maksa midagi. Arve tuleb alles uute liikmete pealt.",
  lead='Reklaamid, reklaamiraha, kõned ja broneeringud on meie teha. Kui uusi liikmeid ei tule, ei maksa sa midagi.',
  build_h='Mis me ära teeme',
  build=['Päringuleht ja proovitrenni pakkumine', 'Reklaamid Instagramis ja Facebookis, reklaamiraha maksame meie', 'Helistame igale huvilisele ja broneerime talle aja sinu klubisse', 'Meeldetuletused, et huvilised ka kohale jõuaksid'],
  build_short=['Päringuleht ja proovitrenn', 'Reklaamid meie kulul', 'Kõned ja broneeringud', 'Meeldetuletused enne trenni'],
  zero_label='Ette',
  fee_label='Iga uue liikme eest',
  fee='2 kuu liikmetasu',
  ask_big='Võta huvilised vastu.',
  ask_sub='Kõik muu teeme meie.',
  pay_h='Mis see maksab',
  zero='0 €',
  zero_sub='liitumis- ega kuutasu, reklaamiraha maksame meie',
  pay=['Iga uue liikme eest kahe kuu liikmetasu. Pole uusi liikmeid, pole ka arvet.', 'Pikka lepingut pole, lõpetada võid igal ajal.'],
  ask_h='Sinu osa',
  ask=['Võtad broneeritud huvilised klubis vastu. Kõik muu teeme meie.'],
  terms_ask=['Võtad broneeritud huvilised klubis vastu', 'Märgid süsteemis, kes liitus', 'Tulemusi võime teistele klubidele näidata'],
  after_h='90 päeva pärast',
  after_p='Kui pilootprojekt õnnestub, teen 90 päeva lõpus pakkumise, kuidas edasi minna. Sina otsustad, kas jätkad.',
  fine='Pikka lepingut pole. Pole uusi liikmeid, pole ka arvet. <a href="/et/tingimused/">Kõik tingimused →</a>',
  catch=('Milles konks on?', 'Usalduse loomine on müügis kõige keerulisem osa. Usun, et kui aitan sul su eesmärgid saavutada, jätkad minuga koostööd ka hiljem. Kui projekt 90 päeva lõpuks õnnestub, pakun sulle võimalust minu teenuse eest edasi maksta. Kui hind sobib ja tasub sinu ettevõttele ära, teenib sellest ka meie ettevõte.', 'asutaja'),
  cta="Võtan ühe koha"),
 "en": dict(
  eyebrow="Founding Gym Pilot · 5 spots per country",
  h2="The first 5 gyms in each country: €0 upfront, you pay us only for new members",
  lead='We run the ads, pay for them, call every lead and book their visit. If no new members join, you pay nothing.',
  build_h='What we do for you',
  build=['A lead page and trial offer', 'Instagram and Facebook ads, with the ad budget paid by us', 'We call every lead and book their visit to your gym', 'Reminders so interested people actually show up'],
  build_short=['A lead page and trial offer', 'Ads, paid by us', 'Calls and bookings', 'Reminders before their visit'],
  zero_label='Upfront',
  fee_label='Per new member',
  fee="2 months' fee",
  ask_big='Welcome the people we book in.',
  ask_sub='We do everything else.',
  pay_h='What you pay',
  zero='€0',
  zero_sub='setup and monthly fee, and we pay the ads',
  pay=['For each new member, two months of their membership fee. No new members, no invoice.', 'No long-term contract. You can stop any time.'],
  ask_h='Your part',
  ask=['Welcome the people we book in. We do everything else.'],
  terms_ask=['Welcome the people we book in', 'Mark in the system who joined', 'Permission to share the results as a case study'],
  after_h='After 90 days',
  after_p="If the pilot works, at the end of the 90 days we'll offer you a price to continue. You decide whether to continue.",
  fine='No long-term contract. No new members, no invoice. <a href="/en/terms/">Full terms →</a>',
  catch=("What's the catch?", "Building trust is the hardest part of sales. I believe that if I help you reach your goals, you'll want to keep working with me afterwards. If the project works within the 90 days, I'll offer you the chance to continue as a paying client. If the price is right and it pays off for your business, our business benefits too.", 'founder'),
  cta="Claim a spot"),
}

# ---------- homepage offer block: "we do 5 things, you do 1" ----------
# Visual layout chosen 2026-12-05 (mockup B). The badge stresses that the
# pilot price is only for the first 5 gyms. OFFER above still feeds the terms
# pages and the small print / button here.
ICONS = {
    "page": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
    "ads": '<path d="M4 10v4h3l6 4V6L7 10z"/><path d="M17 9a4 4 0 0 1 0 6"/>',
    "money": '<circle cx="12" cy="12" r="8"/><path d="M15 9.2a3.5 3.5 0 1 0 0 5.6M8 11h5M8 13.2h5"/>',
    "phone": '<path d="M6 4h3l1.5 4-2 1.3a10 10 0 0 0 4.2 4.2l1.3-2L18 13v3a2 2 0 0 1-2 2A12 12 0 0 1 4 6a2 2 0 0 1 2-2z"/>',
    "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4M9 15l2 2 4-4"/>',
    "door": '<path d="M5 21V4h9v17M14 6h5v15M3 21h18"/><circle cx="11.5" cy="12.5" r=".9" fill="currentColor"/>',
}


def icon(name):
    return f'<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


OFFERB = {
    "hu": dict(badge="Csak az első 5 magyarországi edzőteremnek",
               h2="Szinte mindent mi csinálunk. <em>Te fogadod az új embereket.</em>",
               we_h="Mi csináljuk", we_n="5 dolog",
               tiles=[("page", "Érdeklődő oldal", "és próbaajánlat"), ("ads", "Hirdetések", "Instagram és Facebook"),
                      ("money", "Hirdetési keret", "mi fizetjük"), ("phone", "Hívások", "minden érdeklődőnek"),
                      ("cal", "Foglalások", "és emlékeztetők")],
               you_h="Te csinálod", you_n="1 dolog", you_big="Fogadod a hozzád foglalt érdeklődőket.",
               strip_h="Ár az első 5 edzőteremnek",
               strip=[("0 €", "előre és havidíj", 1), ("2 havi tagdíj", "minden új tagért", 0), ("0 €", "ha nincs új tag", 1)],
               cta="Kérek egy helyet az 5-ből"),
    "et": dict(badge="Ainult viiele esimesele klubile Eestis",
               h2="Meie teeme peaaegu kõik. <em>Sina võtad uued inimesed vastu.</em>",
               we_h="Meie teeme", we_n="5 asja",
               tiles=[("page", "Päringuleht", "ja proovitrenni pakkumine"), ("ads", "Reklaamid", "Instagram ja Facebook"),
                      ("money", "Reklaamiraha", "maksame meie"), ("phone", "Kõned", "igale huvilisele"),
                      ("cal", "Broneeringud", "ja meeldetuletused")],
               you_h="Sina teed", you_n="1 asi", you_big="Võtad broneeritud huvilised klubis vastu.",
               strip_h="Hind viiele esimesele klubile",
               strip=[("0 €", "ette ja kuutasu", 1), ("2 kuu tasu", "iga uue liikme eest", 0), ("0 €", "kui uusi liikmeid ei tule", 1)],
               cta="Võtan ühe viiest kohast"),
    "en": dict(badge="Only for the first 5 gyms in each country",
               h2="We do almost everything. <em>You welcome the new people.</em>",
               we_h="We do", we_n="5 things",
               tiles=[("page", "Lead page", "and trial offer"), ("ads", "Ads", "Instagram and Facebook"),
                      ("money", "Ad budget", "paid by us"), ("phone", "Calls", "to every lead"),
                      ("cal", "Bookings", "and reminders")],
               you_h="You do", you_n="1 thing", you_big="Welcome the people we book in.",
               strip_h="Price for the first 5 gyms",
               strip=[("€0", "upfront and monthly", 1), ("2 months' fee", "per new member", 0), ("€0", "if no new members join", 1)],
               cta="Claim one of the 5 spots"),
}

OFFERB_CSS = """
/* offer block: we do 5, you do 1 (tools/build_pages.py) */
.ob-badge { justify-self: start; display: inline-flex; align-items: center; gap: 10px; padding: 9px 18px 9px 10px; border-radius: 999px; background: rgba(198,244,50,.12); border: 1px solid rgba(198,244,50,.6); color: var(--signal); font-size: 1.02rem; margin: 0; font-weight: 600; }
.ob-badge i { display: grid; place-items: center; width: 28px; height: 28px; border-radius: 50%; background: var(--signal); color: #0B1220; font-style: normal; font-family: var(--f-logo); font-weight: 800; font-size: .85rem; }
.sec h2 em { font-style: normal; color: var(--signal); }
.ob-split { display: grid; grid-template-columns: 1.65fr 1fr; gap: 12px; }
.ob-split .card { padding: 26px; }
.ob-side { display: flex; align-items: baseline; justify-content: space-between; gap: 12px; margin-bottom: 18px; }
.ob-side h3 { margin: 0; font-size: 1.15rem; font-weight: 600; }
.ob-n { font-family: var(--f-logo); font-weight: 800; font-size: .9rem; color: #8FB3FF; white-space: nowrap; }
.ob-tiles { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; }
.ob-tile { display: grid; grid-template-columns: 42px minmax(0, 1fr); gap: 12px; align-items: center; padding: 14px; border-radius: 14px; background: rgba(62,123,250,.07); border: 1px solid rgba(62,123,250,.22); }
.ob-tile:last-child:nth-child(odd) { grid-column: 1 / -1; }
.ob-ico { width: 42px; height: 42px; border-radius: 12px; display: grid; place-items: center; background: rgba(62,123,250,.16); color: #8FB3FF; }
.ob-tile b { display: block; font-size: .98rem; font-weight: 600; line-height: 1.3; }
.ob-tile small { color: var(--slate); font-size: .84rem; }
.ob-you { display: grid; grid-template-rows: auto 1fr auto; gap: 18px; border-color: rgba(198,244,50,.5); background: linear-gradient(180deg, rgba(198,244,50,.07), rgba(18,26,43,.72)); }
.ob-you .ob-n { color: var(--signal); }
.ob-you .ob-ico { width: 54px; height: 54px; border-radius: 16px; background: rgba(198,244,50,.14); color: var(--signal); align-self: center; }
.ob-you .ob-ico svg { width: 28px; height: 28px; }
.ob-you p { margin: 0; font-size: clamp(1.4rem, 2.4vw, 1.85rem); font-weight: 600; line-height: 1.15; letter-spacing: -.025em; color: var(--paper); }
.ob-price { border: 1px solid rgba(148,163,184,.2); border-radius: 20px; overflow: hidden; }
.ob-price-h { margin: 0; padding: 10px 22px; font-size: .74rem; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: var(--signal); background: rgba(198,244,50,.07); border-bottom: 1px solid rgba(148,163,184,.2); }
.ob-strip { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); }
.ob-strip > div { padding: 18px 22px; display: grid; gap: 4px; }
.ob-strip > div + div { border-left: 1px solid rgba(148,163,184,.2); }
.ob-strip b { font-family: var(--f-logo); font-weight: 800; font-size: 1.85rem; line-height: 1; letter-spacing: -.03em; color: var(--paper); }
.ob-strip b.g { color: var(--signal); }
.ob-strip small { color: var(--slate); font-size: .9rem; }
@media (max-width: 820px) {
  .ob-split { grid-template-columns: 1fr; }
  .ob-tiles { grid-template-columns: 1fr; }
  .ob-tile:last-child:nth-child(odd) { grid-column: auto; }
  .ob-you { grid-template-rows: auto; grid-template-columns: 54px 1fr; align-items: center; }
  .ob-you .ob-side { grid-column: 1 / -1; margin-bottom: 0; }
  .ob-strip { grid-template-columns: 1fr; }
  .ob-strip > div + div { border-left: 0; border-top: 1px solid rgba(148,163,184,.2); }
}
"""


def offer_section(l, sid):
    o, b = OFFER[l], OFFERB[l]
    tiles = "".join(f'<div class="ob-tile"><span class="ob-ico">{icon(i)}</span><div><b>{h}</b><small>{s}</small></div></div>' for i, h, s in b["tiles"])
    cls = {1: ' class="g"', 0: ""}
    strip = "".join(f'<div><b{cls[g]}>{html.escape(v)}</b><small>{d}</small></div>' for v, d, g in b["strip"])
    return f"""<!-- OFFER:START (generated by tools/build_pages.py) -->
    <section class="sec" id="{sid}" aria-labelledby="{sid}-title">
      <p class="ob-badge"><i>5</i>{b['badge']}</p>
      <h2 id="{sid}-title">{b['h2']}</h2>
      <div class="ob-split">
        <div class="card"><div class="ob-side"><h3>{b['we_h']}</h3><span class="ob-n">{b['we_n']}</span></div><div class="ob-tiles">{tiles}</div></div>
        <div class="card ob-you"><div class="ob-side"><h3>{b['you_h']}</h3><span class="ob-n">{b['you_n']}</span></div><span class="ob-ico">{icon("door")}</span><p>{b['you_big']}</p></div>
      </div>
      <div class="ob-price"><p class="ob-price-h">{b['strip_h']}</p><div class="ob-strip">{strip}</div></div>
      <div class="offer-foot"><p class="method">{o['fine']}</p><a class="cta" href="#top" data-to-form>{b['cta']}</a></div>
    </section>
    <!-- OFFER:END -->"""


def flag(l, uid=""):
    if l == "hu":
        return '<svg class="f" viewBox="0 0 3 2" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="3" height="2" fill="#477050"/><rect width="3" height="1.333" fill="#fff"/><rect width="3" height=".667" fill="#CE2939"/></svg>'
    if l == "et":
        return '<svg class="f" viewBox="0 0 33 21" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="33" height="21" fill="#fff"/><rect width="33" height="14" fill="#000"/><rect width="33" height="7" fill="#0072CE"/></svg>'
    cid = f"uk{uid}"
    return (f'<svg class="f" viewBox="0 0 60 30" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><clipPath id="{cid}"><path d="M30,15h30v15zv15h-30zh-30v-15zv-15h30z"/></clipPath>'
            f'<rect width="60" height="30" fill="#012169"/><path d="M0,0L60,30M60,0L0,30" stroke="#fff" stroke-width="6"/><path d="M0,0L60,30M60,0L0,30" clip-path="url(#{cid})" stroke="#C8102E" stroke-width="4"/>'
            '<path d="M30,0v30M0,15h60" stroke="#fff" stroke-width="10"/><path d="M30,0v30M0,15h60" stroke="#C8102E" stroke-width="6"/></svg>')

LANG_NAMES = {"hu": "Magyar", "et": "Eesti", "en": "English"}
SWITCH_CSS = """.gll-lang { position: relative; }
.gll-lang summary { list-style: none; cursor: pointer; display: inline-flex; align-items: center; gap: 7px; padding: 6px 10px; border: 1px solid rgba(148,163,184,.28); border-radius: 999px; background: rgba(18,26,43,.75); color: #E6ECF5; line-height: 1; }
.gll-lang summary::-webkit-details-marker { display: none; }
.gll-lang summary:focus-visible { outline: 2px solid #C6F432; outline-offset: 2px; }
.gll-lang svg.f { width: 22px; height: 15px; border-radius: 3px; display: block; box-shadow: 0 0 0 1px rgba(255,255,255,.18); }
.gll-lang .chev { width: 10px; height: 10px; opacity: .7; transition: transform .15s; }
.gll-lang[open] .chev { transform: rotate(180deg); }
.gll-menu { position: absolute; right: 0; top: calc(100% + 8px); min-width: 160px; padding: 6px; background: #121A2B; border: 1px solid rgba(148,163,184,.28); border-radius: 14px; box-shadow: 0 12px 30px rgba(0,0,0,.45); z-index: 60; display: grid; gap: 2px; }
.gll-menu a { display: flex; align-items: center; gap: 10px; padding: 9px 10px; border-radius: 10px; color: #E6ECF5; text-decoration: none; font-size: .92rem; font-weight: 500; font-family: inherit; }
.gll-menu a:hover, .gll-menu a:focus-visible { background: rgba(148,163,184,.16); }
.gll-menu a[aria-current="page"], .gll-menu a[aria-current="true"] { display: none; }"""
SWITCH_JS = "<script>if(!window.__gllLang){window.__gllLang=1;document.addEventListener('click',function(e){document.querySelectorAll('details.gll-lang[open]').forEach(function(d){if(!d.contains(e.target))d.open=false})});document.addEventListener('keydown',function(e){if(e.key==='Escape')document.querySelectorAll('details.gll-lang[open]').forEach(function(d){d.open=false})})}</script>"
CHEV = '<svg class="chev" viewBox="0 0 10 10" aria-hidden="true"><path d="M2 3.5 5 6.5 8 3.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def switcher(cur, hrefs, data_set=False):
    """One-line flag dropdown: shows the current flag; the menu lists the other languages."""
    items = "".join(f'<a href="{hrefs[l]}" hreflang="{l}" lang="{l}"' + (f' data-set="{l}"' if data_set else "")
                    + (f' aria-current="{"true" if data_set else "page"}"' if l == cur else (' aria-current="false"' if data_set else ""))
                    + f'>{flag(l, "-" + l)}<span>{LANG_NAMES[l]}</span></a>' for l in ("hu", "et", "en"))
    return (f'<details class="gll-lang"><summary aria-label="Keel / Nyelv / Language: {LANG_NAMES[cur]}"><span class="gll-cur">{flag(cur, "-cur")}</span>{CHEV}</summary>'
            f'<div class="gll-menu">{items}</div></details>{SWITCH_JS}')

def langs(cur):
    return switcher(cur, {"hu": "/", "et": "/et/", "en": "/en/"})

ALTS = """<link rel="alternate" hreflang="hu" href="https://gymleadlab.eu/">
<link rel="alternate" hreflang="et" href="https://gymleadlab.eu/et/">
<link rel="alternate" hreflang="en" href="https://gymleadlab.eu/en/">
<link rel="alternate" hreflang="x-default" href="https://gymleadlab.eu/en/">"""

style = src[src.index("<style>"):src.index("</style>")]
style = re.sub(r"\n/\* language switch and pilot offer.*", "", style, flags=re.S)  # idempotent

# ---------- guide card: shows the free guide's pages instead of a bare link ----------
GUIDE = {
 "hu": dict(href="/kit/hu/", imgs=["/kit/hu/assets/r2-landing.png", "/kit/hu/assets/r2-messages.png", "/kit/hu/assets/r1-cover.png"],
   eyebrow="Ingyenes · 2027", title="2027-es Taglétszám-növelő Csomag: két rövid riport",
   bullets=["Mit kérdeznek a budapestiek, mielőtt edzőtermet választanak", "A 6 pont, ahol az érdeklődők elvesznek, és a javításuk", "10 azonnal küldhető üzenet és 5 napos utánkövetési terv"],
   note="A riportok angol nyelvűek.", btn="Kérem a csomagot", alt="A riport oldalai"),
 "et": dict(href="/kit/et/", imgs=["/kit/et/assets/lk-6.png", "/kit/et/assets/lk-14.png", "/kit/et/assets/lk-1.png"],
   eyebrow="Tasuta juhend · 2027", title="6 põhjust, miks huvilised sinu klubisse ei jõua, ja kuidas seda parandada",
   bullets=["6 kohta, kus huviline kaob juba enne esimest trenni", "10 valmis sõnumit ja viie päeva plaan", "Eesti numbrid: 437 klubi ja stuudio kodulehed"],
   note="", btn="Saan juhendi tasuta", alt="Juhendi leheküljed"),
 "en": dict(href="/kit/en/", imgs=["/kit/en/assets/g-landing.png", "/kit/en/assets/g-messages.png", "/kit/en/assets/g-cover.png"],
   eyebrow="Free guide · 2027", title="6 reasons people skip your gym, and how to fix them",
   bullets=["The 6 places gyms lose interested people, each with a fix", "10 ready-to-send messages and a 5-day follow-up plan", "Built on 249 expert videos from the US and Europe"],
   note="", btn="Get the free guide", alt="Pages from the guide"),
}

GUIDE_CSS = """
.founder { grid-template-columns: 280px minmax(0, 1fr); gap: 36px; align-items: stretch; padding-top: 0; }
.founder img { width: 100%; height: calc(100% - 24px); max-height: 340px; object-fit: contain; object-position: center bottom; align-self: end; }
.founder > div { padding: 34px 0; align-self: center; }
.founder h2 { margin: 0 0 14px; font-size: clamp(1.7rem, 3.2vw, 2.3rem); line-height: 1.1; letter-spacing: -.02em; color: var(--paper); }
.founder h2::after { content: ""; display: block; width: 44px; height: 4px; border-radius: 4px; background: var(--signal); margin-top: 14px; }
.founder .catch-p { margin: 0; font-size: 1.08rem; line-height: 1.65; color: var(--text); max-width: 64ch; text-wrap: pretty; }
.founder .who { margin-top: 18px; }
.founder .passion { margin: 6px 0 0; font-size: .95rem; color: var(--slate); }
.founder .passion a { display: inline; margin: 0; }
@media (max-width: 560px) { .founder { grid-template-columns: 1fr; gap: 0; padding-top: 22px; } .founder img { width: 220px; height: auto; min-height: 0; margin: 0 auto; } .founder > div { padding: 18px 0 26px; } }
.catch { margin-top: 26px; padding: 28px 30px; }
.catch h3 { margin: 0 0 10px; font-size: 1.3rem; color: var(--paper); }
.catch p { margin: 0; color: var(--text); line-height: 1.65; max-width: 68ch; text-wrap: pretty; }
.catch .sig { display: flex; align-items: center; gap: 10px; margin-top: 16px; font-size: .9rem; color: var(--slate); }
.catch .sig img { width: 40px; height: 40px; border-radius: 50%; object-fit: cover; background: rgba(148,163,184,.15); }
.catch .sig b { color: var(--paper); font-weight: 600; }
.guide { display: grid; grid-template-columns: 240px minmax(0, 1fr); gap: 36px; align-items: center; margin-top: 22px; padding: 30px 32px; text-decoration: none; color: inherit; transition: border-color .2s, transform .2s; }
.guide:hover { border-color: rgba(198,244,50,.55); transform: translateY(-2px); }
.guide .pages { position: relative; height: 236px; }
.guide .pages img { position: absolute; top: 14px; width: 150px; height: auto; aspect-ratio: 579 / 819; border-radius: 6px; border: 1px solid rgba(255,255,255,.14); box-shadow: 0 16px 34px rgba(0,0,0,.5); transition: transform .3s ease; }
.guide .pages img:nth-child(1) { left: 0; transform: rotate(-9deg); }
.guide .pages img:nth-child(2) { left: 84px; transform: rotate(8deg); }
.guide .pages img:nth-child(3) { left: 40px; top: 0; transform: rotate(-1deg); }
.guide:hover .pages img:nth-child(1) { transform: rotate(-13deg) translateX(-8px); }
.guide:hover .pages img:nth-child(2) { transform: rotate(12deg) translateX(8px); }
.guide .g-eyebrow { display: block; font-size: .78rem; letter-spacing: .14em; text-transform: uppercase; color: var(--signal); font-weight: 600; margin-bottom: 8px; }
.guide h3 { margin: 0 0 14px; font-size: 1.45rem; line-height: 1.2; color: var(--paper); text-wrap: balance; }
.guide ul { list-style: none; margin: 0 0 18px; padding: 0; display: grid; gap: 8px; }
.guide li { position: relative; padding-left: 26px; color: var(--text); font-size: .98rem; line-height: 1.45; }
.guide li::before { content: "✓"; position: absolute; left: 0; top: 0; color: var(--signal); font-weight: 700; }
.guide .g-note { margin: -8px 0 16px; font-size: .85rem; color: var(--slate); }
.guide .g-btn { display: inline-block; background: var(--signal); color: #0B1220; font-weight: 600; padding: 11px 20px; border-radius: 999px; }
@media (max-width: 640px) {
  .guide { grid-template-columns: 1fr; gap: 22px; padding: 24px 20px; }
  .guide .pages { width: 240px; height: 220px; margin: 0 auto; }
  .guide h3 { font-size: 1.25rem; }
  .guide .g-btn { display: block; text-align: center; }
}
"""


FOUNDER = {
 "hu": dict(eyebrow="Ki áll mögötte", alt="Hain Särg, a Gym Lead Lab alapítója", who="<b>Hain Särg</b>, alapító, Gym Lead Lab",
            passion="Ez nekem szívügyem.", href="/mission/", link="Olvasd el, miért kezdtem bele ebbe a projektbe →"),
 "et": dict(eyebrow="Kes me oleme", alt="Hain Särg, Gym Lead Labi asutaja", who="<b>Hain Särg</b>, Gym Lead Labi asutaja",
            passion="See on mulle südameasi.", href="/mission/?lang=et", link="Loe, miks ma selle projektiga alustasin →"),
 "en": dict(eyebrow="Who's behind it", alt="Hain Särg, founder of Gym Lead Lab", who="<b>Hain Särg</b>, founder, Gym Lead Lab",
            passion="This is a passion project of mine.", href="/mission/?lang=en", link="Read why I started this project →"),
}


def founder_section(l):
    f = FOUNDER[l]
    h, para, _ = OFFER[l]["catch"]
    return f"""<!-- FOUNDER:START (generated by tools/build_pages.py) -->
    <section class="sec founder-sec" aria-labelledby="founder-title">
      <div class="card founder">
        <img src="/mission/hain-portrait.png" width="250" height="298" alt="{f['alt']}" loading="lazy">
        <div>
          <h2 id="founder-title">{html.escape(h)}</h2>
          <p class="catch-p">{html.escape(para)}</p>
          <p class="who">{f['who']}</p>
          <p class="passion">{f['passion']} <a href="{f['href']}">{f['link']}</a></p>
        </div>
      </div>
    </section>
    <!-- FOUNDER:END -->"""


# Shown last, after the offer, the founder and the final call to action:
# prospects first learn what we do, then get the guide as the softer option.
GUIDE_SEC = {
    "hu": ("csomag", "Még nem szeretnél beszélni?", "Kezdd az ingyenes csomaggal"),
    "et": ("juhend", "Pole veel valmis rääkima?", "Alusta tasuta juhendist"),
    "en": ("guide", "Not ready to talk yet?", "Start with the free guide"),
}


def place_guide(html, l):
    """Remove any guide block and put it right after the final call-to-action section."""
    html = re.sub(r"\s*<!-- GUIDE:START.*?<!-- GUIDE:END -->", "", html, flags=re.S)
    i = html.index('<section class="sec last"')
    j = html.index("</section>", i) + len("</section>")
    return html[:j] + "\n\n    " + guide_card(l) + html[j:]


def guide_card(l):
    g = GUIDE[l]
    imgs = "".join(f'<img src="{u}" width="150" height="212" alt="" loading="lazy">' for u in g["imgs"])
    lis = "".join(f"<li>{b}</li>" for b in g["bullets"])
    note = f'<p class="g-note">{g["note"]}</p>' if g["note"] else ""
    sid, eyebrow, h2 = GUIDE_SEC[l]
    return (f'<!-- GUIDE:START (generated by tools/build_pages.py) -->\n'
            f'    <section class="sec" id="{sid}" aria-labelledby="{sid}-title">\n'
            f'      <p class="eyebrow">{eyebrow}</p>\n'
            f'      <h2 id="{sid}-title">{h2}</h2>\n'
            f'      <a class="card guide" href="{g["href"]}">\n'
            f'        <div class="pages" role="img" aria-label="{g["alt"]}">{imgs}</div>\n'
            f'        <div><span class="g-eyebrow">{g["eyebrow"]}</span><h3>{g["title"]}</h3><ul>{lis}</ul>{note}<span class="g-btn">{g["btn"]} →</span></div>\n'
            f'      </a>\n'
            f'    </section>\n'
            f'    <!-- GUIDE:END -->')


# ---------- guide popup on the homepages ----------
# The popup loads the guide page's own form (/kit/xx/?embed=1), so there is one form to maintain.
GMODAL = {
 "hu": dict(close="Bezárás", title="Ingyenes 2027-es csomag", nudge_h="Még nem jelentkeznél?",
            nudge_p="Kérd el ingyen a 2027-es csomagot: két rövid riport arról, hol vesznek el az érdeklődők.", nudge_btn="Kérem a csomagot"),
 "et": dict(close="Sulge", title="Tasuta juhend", nudge_h="Pole veel valmis kandideerima?",
            nudge_p="Võta tasuta juhend: 6 põhjust, miks huvilised sinu klubisse ei jõua.", nudge_btn="Saan juhendi"),
 "en": dict(close="Close", title="Free 2027 guide", nudge_h="Not ready to apply yet?",
            nudge_p="Get the free guide: 6 reasons people skip your gym, and how to fix them.", nudge_btn="Get the guide"),
}

GMODAL_CSS = """
.gm { width: min(540px, calc(100vw - 24px)); height: min(660px, calc(100dvh - 24px)); padding: 0; border: 0; border-radius: 22px; background: #fff; box-shadow: 0 30px 80px rgba(0,0,0,.6); overflow: hidden; }
.gm[open] { display: flex; flex-direction: column; }
.gm-head { display: flex; gap: 14px; align-items: center; padding: 16px 60px 16px 20px; background: #0B1220; border-bottom: 1px solid rgba(148,163,184,.2); }
.gm-head img { width: 46px; height: auto; border-radius: 3px; border: 1px solid rgba(255,255,255,.15); flex: none; }
.gm-head small { display: block; font-size: .72rem; letter-spacing: .12em; text-transform: uppercase; color: var(--signal); font-weight: 600; }
.gm-head b { display: block; color: #fff; font-size: .98rem; line-height: 1.3; font-weight: 600; }
.gm::backdrop { background: rgba(4,8,16,.72); backdrop-filter: blur(3px); }
.gm iframe { width: 100%; flex: 1; border: 0; display: block; background: #fff; }
.gm .gm-x { position: absolute; top: 10px; right: 10px; z-index: 2; width: 36px; height: 36px; border-radius: 50%; border: 1px solid rgba(148,163,184,.35); background: rgba(18,26,43,.9); color: #E6ECF5; font-size: 20px; line-height: 1; cursor: pointer; }
.gm .gm-x:focus-visible { outline: 2px solid var(--signal); outline-offset: 2px; }
.gnudge { position: fixed; right: 18px; bottom: 18px; z-index: 70; width: min(340px, calc(100vw - 24px)); display: grid; grid-template-columns: 64px 1fr; gap: 14px; align-items: center; padding: 14px 16px; border-radius: 18px; background: #121A2B; border: 1px solid rgba(198,244,50,.35); box-shadow: 0 18px 50px rgba(0,0,0,.55); transform: translateY(140%); transition: transform .35s ease; }
.gnudge.on { transform: none; }
.gnudge img { width: 64px; height: auto; border-radius: 4px; border: 1px solid rgba(255,255,255,.14); }
.gnudge b { display: block; color: var(--paper); font-size: .98rem; margin-bottom: 2px; }
.gnudge p { margin: 0 0 8px; color: var(--slate); font-size: .85rem; line-height: 1.4; }
.gnudge .gn-btn { display: inline-block; background: var(--signal); color: #0B1220; font-weight: 600; font-size: .88rem; padding: 7px 14px; border-radius: 999px; text-decoration: none; }
.gnudge .gn-x { position: absolute; top: 6px; right: 8px; background: none; border: 0; color: var(--slate); font-size: 18px; cursor: pointer; padding: 4px; }
@media (max-width: 560px) { .gnudge { right: 12px; bottom: 12px; } }
@media (prefers-reduced-motion: reduce) { .gnudge { transition: none; } }
"""


# ---------- floating "book a call" button on the homepages ----------
# Opens a small card (founder, what the call is, the no-upfront line, the next
# five weekdays); "pick a time" and the day chips open the Google booking page
# in a new tab, so nothing from Google loads until the visitor clicks.
CAL_PAGE = "https://calendar.google.com/calendar/appointments/schedules/AcZssZ2iPp1fPHte90Xb-Nz9QLS_embHkGckCNi7suOZLlF20Fsg_YhO8lh2vAaoGCkLjhE0U7kTKeIC"


# ---------- second application form in the final call-to-action ----------
# Same fields as the hero form (email, phone, optional gym name, consent), all
# on one screen, so people who read the whole page can apply where they are.
# A small link under it opens the Google booking page for people who prefer
# to pick a time themselves.
BFORM = {
    "hu": dict(source="gymleadlab.eu/ homepage bottom form", email="Az e-mail-címed", phone="A telefonszámod",
               club="Edzőterem vagy stúdió neve (nem kötelező)", btn="Jelentkezem", sending="Küldés…",
               bad_email="Ez az e-mail-cím nem tűnik helyesnek.",
               bad_phone="Adj meg egy telefonszámot, lehetőleg országkóddal (pl. +36 30 123 4567).",
               need_consent="Pipáld ki a négyzetet, hogy felhívhassunk.",
               done_b="Köszönjük, megkaptuk!", done_s="Hamarosan hívunk.",
               err="Valami hiba történt. Próbáld újra, vagy írj a hain.sarg@gmail.com címre.",
               book="Inkább te választanál időpontot? Foglalj 15 perces hívást →"),
    "et": dict(source="gymleadlab.eu/et/ homepage bottom form", email="E-posti aadress", phone="Telefoninumber",
               club="Klubi või stuudio nimi (kui soovid)", btn="Soovin pakkumist", sending="Saadan…",
               bad_email="Selline e-posti aadress ei tundu õige.",
               bad_phone="Lisa number koos suunakoodiga, näiteks +372 5123 4567.",
               need_consent="Märgi linnuke, et võime sulle helistada.",
               done_b="Aitäh, jõudis kohale!", done_s="Helistame lähiajal.",
               err="Midagi läks viltu. Proovi uuesti või kirjuta hain.sarg@gmail.com.",
               book="Tahad ise aja valida? Broneeri 15-minutiline kõne →"),
    "en": dict(source="gymleadlab.eu/en/ homepage bottom form", email="Your email address", phone="Your phone number",
               club="Gym or studio name (optional)", btn="Apply", sending="Sending…",
               bad_email="Please check your email address.",
               bad_phone="Please enter a phone number we can reach you on, ideally with the country code.",
               need_consent="Please tick the box so we can call you.",
               done_b="Thanks, got it!", done_s="We'll call you soon.",
               err="Something went wrong. Please try again, or email hain.sarg@gmail.com.",
               book="Rather pick a time yourself? Book a 15-minute call →"),
}

BFORM_CSS = """
/* second application form in the final call-to-action (tools/build_pages.py) */
.bform { width: 100%; max-width: 520px; display: grid; gap: 10px; margin-top: 6px; text-align: left; }
.bform .row { width: 100%; }
.bform .row input { width: 100%; }
.bform .bf-btn { width: 100%; padding: 14px 20px; font-size: 1rem; }
.bform .msg { text-align: center; }
.bf-book { margin: 4px 0 0; text-align: center; font-size: .88rem; color: var(--slate); }
.bf-book a { color: var(--text); }
"""


def bottom_form(l):
    b = BFORM[l]
    T = json.dumps({k: b[k] for k in ("btn", "sending", "bad_email", "bad_phone", "need_consent", "err")}, ensure_ascii=False)
    return f"""<!-- BFORM:START (generated by tools/build_pages.py) -->
      <form class="bform" id="bform" novalidate>
        <div class="row"><label class="sr" for="b_email">{b['email']}</label><input id="b_email" name="email" type="email" placeholder="{b['email']}" autocomplete="email" required></div>
        <div class="row"><label class="sr" for="b_phone">{b['phone']}</label><input id="b_phone" name="phone" type="tel" placeholder="{b['phone']}" autocomplete="tel" inputmode="tel" required></div>
        <div class="row"><label class="sr" for="b_club">{b['club']}</label><input id="b_club" name="club" type="text" placeholder="{b['club']}" autocomplete="organization" maxlength="100"></div>
        <label class="consent" for="b_consent"><input id="b_consent" name="consent" type="checkbox" value="yes" required><span id="b_consent_text"></span></label>
        <input type="hidden" name="lang" value="{l}">
        <input type="hidden" name="source" value="{b['source']}">
        <input type="hidden" name="consent_wording">
        <input type="hidden" name="consent_time">
        <input type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px">
        <button type="submit" class="bf-btn">{b['btn']}</button>
        <p class="msg" id="b_msg" role="status" aria-live="polite"></p>
        <p class="bf-book"><a href="{CAL_PAGE}?hl={l}" target="_blank" rel="noopener">{b['book']}</a></p>
      </form>
      <div class="done" id="b_done" hidden><b>{b['done_b']}</b><span>{b['done_s']}</span></div>
      <script>
      (function () {{
        var T = {T};
        var f = document.getElementById('bform'), msg = document.getElementById('b_msg');
        var top = document.getElementById('consent-text');
        document.getElementById('b_consent_text').innerHTML = top ? top.innerHTML : '';
        f.addEventListener('submit', function (e) {{
          e.preventDefault();
          var email = f.email.value.trim(), phone = f.phone.value.trim();
          if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{{2,}}$/.test(email)) {{ msg.textContent = T.bad_email; f.email.focus(); return; }}
          if (phone.replace(/\\D/g, '').length < 7) {{ msg.textContent = T.bad_phone; f.phone.focus(); return; }}
          if (!f.consent.checked) {{ msg.textContent = T.need_consent; return; }}
          msg.textContent = '';
          f.consent_wording.value = document.getElementById('b_consent_text').textContent.trim();
          f.consent_time.value = new Date().toISOString();
          var btn = f.querySelector('.bf-btn'); btn.disabled = true; btn.textContent = T.sending;
          fetch(CONFIG.endpoint, {{ method: 'POST', body: new FormData(f), headers: {{ Accept: 'application/json' }} }})
            .then(function (r) {{ if (!r.ok) throw new Error(r.status); f.hidden = true; document.getElementById('b_done').hidden = false; }})
            .catch(function () {{ btn.disabled = false; btn.textContent = T.btn; msg.textContent = T.err; }});
        }});
      }})();
      </script>
      <!-- BFORM:END -->"""


def guide_modal(l):
    g, m = GUIDE[l], GMODAL[l]
    return f"""<!-- GMODAL:START (generated by tools/build_pages.py) -->
<dialog class="gm" id="gm" aria-label="{m['title']}"><button class="gm-x" type="button" aria-label="{m['close']}">×</button><div class="gm-head"><img src="{g['imgs'][2]}" alt="" width="46" height="65"><div><small>{g['eyebrow']}</small><b>{g['title']}</b></div></div><iframe title="{m['title']}" loading="lazy"></iframe></dialog>
<div class="gnudge" id="gnudge" role="complementary" aria-label="{m['title']}" hidden><button class="gn-x" type="button" aria-label="{m['close']}">×</button><img src="{g['imgs'][2]}" alt="" width="64" height="90"><div><b>{m['nudge_h']}</b><p>{m['nudge_p']}</p><a class="gn-btn" href="{g['href']}">{m['nudge_btn']} →</a></div></div>
<script>
(function () {{
  var dlg = document.getElementById('gm'), frame = dlg && dlg.querySelector('iframe'), nudge = document.getElementById('gnudge');
  var KIT = '{g['href']}', ss = window.sessionStorage;
  if (!dlg || typeof dlg.showModal !== 'function') return; /* old browsers: links simply open the guide page */
  function open(e) {{
    if (e) e.preventDefault();
    if (!frame.src) frame.src = KIT + '?embed=1';
    hideNudge(); dlg.showModal();
    try {{ ss.setItem('gll-nudge', '1'); }} catch (x) {{}}
  }}
  function hideNudge() {{ nudge.classList.remove('on'); setTimeout(function () {{ nudge.hidden = true; }}, 400); }}
  document.querySelectorAll('a[href="' + KIT + '"]').forEach(function (a) {{ a.addEventListener('click', open); }});
  dlg.querySelector('.gm-x').addEventListener('click', function () {{ dlg.close(); }});
  dlg.addEventListener('click', function (e) {{ if (e.target === dlg) dlg.close(); }});
  /* one gentle nudge per visit: after the offer has been seen, only if the visitor has not started applying */
  var seen = false; try {{ seen = !!ss.getItem('gll-nudge'); }} catch (x) {{}}
  var started = false;
  document.addEventListener('focusin', function (e) {{ if (e.target.closest && e.target.closest('main form')) started = true; }});
  var target = document.querySelector('.founder-sec');
  if (!seen && target && 'IntersectionObserver' in window) {{
    var io = new IntersectionObserver(function (es) {{
      if (!es[0].isIntersecting) return;
      io.disconnect();
      if (started || dlg.open) return;
      nudge.hidden = false; requestAnimationFrame(function () {{ nudge.classList.add('on'); }});
      try {{ ss.setItem('gll-nudge', '1'); }} catch (x) {{}}
    }}, {{ threshold: 0.4 }});
    io.observe(target);
  }}
  nudge.querySelector('.gn-x').addEventListener('click', hideNudge);
}})();
</script>
<!-- GMODAL:END -->"""


# ---------- embed mode for the guide pages (used by the homepage popup) ----------
EMBED_HEAD = """<!-- EMBED:START -->
<script>if (/[?&]embed=1/.test(location.search)) document.documentElement.classList.add('embed');</script>
<style>
html.embed, html.embed body { background: #fff; }
html.embed .bg, html.embed header, html.embed footer, html.embed #privacy, html.embed .big-mission, html.embed .cookie,
html.embed main > section:not(.hero), html.embed main > :not(section), html.embed .hero .wrap > :not(#get) { display: none !important; }
html.embed .hero { padding: 0 !important; min-height: 0 !important; }
html.embed .hero .wrap { display: block !important; max-width: none !important; padding: 0 !important; }
html.embed #get { margin: 0 !important; border-radius: 0 !important; box-shadow: none !important; min-height: 100vh; padding-top: 22px; }
</style>
<!-- EMBED:END -->"""


def put_embed(path, home_offer):
    t = (ROOT / path).read_text(encoding="utf-8")
    t = re.sub(r"(\\n)?\n?<!-- EMBED:START -->.*?<!-- EMBED:END -->(\\n)?", "", t, flags=re.S)
    t = re.sub(r"(\\n)?\n?<!-- EMBEDJS:START -->.*?<!-- EMBEDJS:END -->(\\n)?", "", t, flags=re.S)
    t = t.replace("</head>", EMBED_HEAD + "\n</head>", 1)
    js = """<!-- EMBEDJS:START -->
<script>
if (document.documentElement.classList.contains('embed')) {
  var src = document.querySelector('#kit input[name=source]'); if (src) src.value += ' · homepage popup';
  document.querySelectorAll('#get a[href^="#"]').forEach(function (a) {
    var h = a.getAttribute('href');
    a.href = h === '#privacy' ? location.pathname + '#privacy' : 'HOME_OFFER';
    a.target = '_top';
  });
}
</script>
<!-- EMBEDJS:END -->""".replace("HOME_OFFER", home_offer)
    t = t.replace("</body>", js + "\n</body>", 1)
    (ROOT / path).write_text(t, encoding="utf-8")


STYLE = style + EXTRA_CSS + SWITCH_CSS + GUIDE_CSS + GMODAL_CSS + BFORM_CSS + OFFERB_CSS + "\n</style>"

# ---------- Hungarian page: in-place updates ----------
hu = src.replace(src[src.index("<style>"):src.index("</style>") + 8], STYLE)
hu = re.sub(r'<link rel="alternate" hreflang="hu"[^\n]*\n<link rel="alternate" hreflang="x-default"[^\n]*', ALTS, hu)
hu = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n)+<link rel="alternate" hreflang="x-default"[^\n]*', ALTS, hu)
hu = re.sub(r'\n[ \t]*<(?:span class="langs"|details class="gll-lang")[^\n]*', "", hu)
hu = hu.replace('</nav>\n  </header>', "  " + langs("hu") + '\n    </nav>\n  </header>', 1)
block = offer_section("hu", "ajanlat")
if "<!-- OFFER:START" in hu:
    hu = re.sub(r"<!-- OFFER:START.*?<!-- OFFER:END -->", block, hu, flags=re.S)
else:
    hu = hu.replace('    <section class="sec" aria-labelledby="alapito-title">', "    " + block + '\n\n    <section class="sec" aria-labelledby="alapito-title">', 1)
hu = re.sub(r'<!-- BFORM:START.*?<!-- BFORM:END -->', lambda m: bottom_form("hu"), hu, flags=re.S)
hu = hu.replace('<a class="cta" href="#top" id="to-form">Jelentkezem</a>', bottom_form("hu"), 1)
hu = place_guide(hu, "hu")
if "<!-- FOUNDER:START" in hu:
    hu = re.sub(r"<!-- FOUNDER:START.*?<!-- FOUNDER:END -->", founder_section("hu"), hu, flags=re.S)
else:
    hu = re.sub(r'<section class="sec" aria-labelledby="alapito-title">.*?</section>', founder_section("hu"), hu, count=1, flags=re.S)
hu = re.sub(r"\n?<!-- GMODAL:START.*?<!-- GMODAL:END -->", "", hu, flags=re.S)
hu = hu.replace("</body>", guide_modal("hu") + "\n</body>", 1)
HU.write_text(hu, encoding="utf-8")

# ---------- Estonian and English pages ----------
P = {
 "et": dict(
  path="et", title="Rohkem liikmeid spordiklubile | Gym Lead Lab",
  desc="Aitame Eesti spordiklubidel ja stuudiotel huvilistest liikmeid teha. Viis esimest klubi ei maksa meile ette midagi: arve tuleb alles siis, kui uus liige on liitunud.",
  locale="et_EE", nav_cta=("/kit/et/", "Tasuta juhend 2027", "Juhend"),
  mission=("/mission/?lang=et", "Meist"), f_href="/mission/?lang=et", offer_id="pakkumine",
  status="Otsime viit klubi või stuudiot, kellega alustada", h1='Rohkem liikmeid. <span>Tasu ainult tulemuse eest.</span>',
  pitch="Spordiklubidele, jõusaalidele ja treeningstuudiotele: aitame huvilistest liikmeid teha. Ette ei maksa midagi, tasud alles siis, kui uus liige on liitunud.",
  email_label="E-post", email_ph="E-posti aadress", btn1="Soovin pakkumist",
  club_ph="Klubi või stuudio nimi (kui soovid)", phone_label="Telefoninumber", phone_ph="Telefoninumber", btn2="Saada",
  consent='Gym Lead Lab võib minuga ühendust võtta telefoni või e-posti teel. Rohkem infot <a href="#privacy">privaatsustingimustes</a>. Nõusoleku saan alati tagasi võtta.',
  done_b="Aitäh, jõudis kohale!", done_s="Helistame lähiajal.",
  fine='Enne e-post, siis telefon. Helistame ja vaatame koos, kas meist on sulle abi. Mingit kohustust see ei tekita. <a href="#privacy">Privaatsus</a>',
  r_id="uuring", r_eyebrow="Gym Lead Labi uuring · Eesti", r_h2="Käisime läbi Eesti spordiklubide kodulehed",
  r_big="Proovitrenni pakub vaid 14% kodulehtedest. Teistel peab uus inimene ise välja mõtlema, kuidas alustada.",
  r_stats=[("437", "klubi ja stuudiot üle Eesti, 623 asukohta"), ("42%", "kodulehtedest hinda ei leia")], how="Kuidas me seda mõõtsime?",
  r_method="Detsembris 2026 koostasime äriregistri ja Google Mapsi avalike andmete põhjal nimekirja Eesti spordiklubidest, treeningstuudiotest ja personaaltreeneritest. Kodulehe leidsime 248 ettevõttel 437-st. Neist 226 käisime läbi ja panime kirja, kas seal on hinnad, tunniplaan, proovitrenn ja online-broneerimine. Klubide nimesid ega tulemusi me ei avalda.",
  kit=("/kit/et/", "Tasuta juhend: 6 põhjust, miks huvilised sinu klubisse ei jõua, ja kuidas seda parandada →"),
  h_eyebrow="Kuidas käib", h_id="kuidas", h_h2="Meile maksad alles siis, kui uus liige on liitunud.",
  steps=[("Lühike kõne", "Viisteist minutit. Vaatame koos su klubi ja numbrid üle ning näitame, kus huvilisi kõige rohkem kaotsi läheb. Kohustusi ei teki."),
         ("Teeme töö ära", "Päringuleht, proovitrenni pakkumine ja reklaamid meie reklaamirahaga. Helistame huvilistele ja broneerime neile aja sinu klubisse. Sina võtad nad vastu."),
         ("Arve tuleb tulemuse pealt", "Iga uue liikme eest maksad kahe kuu liikmetasu. Pole uusi liikmeid, pole ka arvet.")],
  f_eyebrow="Kes me oleme", f_alt="Hain Särg, Gym Lead Labi asutaja",
  f_quote="„Kaheksa aastat olen müünud ja müügimeeskondi juhtinud. Nüüd õpetan sama spordiklubidele.”",
  f_who="<b>Hain Särg</b>, Gym Lead Labi asutaja", f_facts="8 aastat müügis · üle 15 000 müügivestluse · üle 2100 müügi silmast silma",
  f_link="Miks ma Gym Lead Labi tegin →",
  q_id="kkk", q_eyebrow="Korduma kippuvad küsimused", q_h2="Enne kui kirjutad",
  faq=[("Mis on Gym Lead Lab?", "Aitame spordiklubidel ja stuudiotel liikmeid juurde saada. Paneme püsti süsteemi, mis võtab huvilisega kohe ühendust, ja teeme Instagrami ja Facebooki reklaamid. Firma taga on Eesti OÜ Eulers."),
       ("Palju see maksab?", 'Esimesed 90 päeva pole liitumis- ega kuutasu ning reklaamiraha maksame meie. Iga uue liikme eest maksad kahe kuu liikmetasu. Pärast 90 päeva otsustad ise, kas jätkad. <a href="/et/tingimused/">Kõik tingimused</a>.'),
       ("Kas pean lepingu sõlmima?", "Pikka lepingut pole. Tingimused paneme enne algust kirja. Lõpetada võid igal ajal ning huviliste nimekiri jääb sulle."),
       ("Mis saab pärast seda, kui kontaktid jätsin?", "Helistame. Umbes veerand tunniga selgub, kas saame su klubi aidata. Kui saame, räägime tingimustest. Kui mitte, ütleme seda otse.")],
  last_h2="Tahad klubisse rohkem liikmeid?", last_lead="Jäta e-post ja number, helistame sulle.", last_cta="Soovin pakkumist",
  mission_line="Trenni alustamist ei peaks keegi kartma.",
  privacy_h="Privaatsustingimused",
  privacy="""<p>Gym Lead Labi taga on OÜ Eulers (registrikood 14942836, Mäe tn 2a, Elva). Kontakt: hain.sarg@gmail.com</p>
      <h3>Mis andmeid kogume?</h3>
      <p>E-posti aadressi, telefoninumbri, klubi nime (kui selle annad) ja selle, millega ja millal nõustusid. Muud mitte. Nende abil võtame sinuga ühendust ja räägime, kas saame su klubi aidata. Andmeid töötleme sinu nõusolekul. Kui tahad nõusoleku tagasi võtta, kirjuta hain.sarg@gmail.com. Andmeid ei müü ega anna me kellelegi edasi.</p>
      <h3>Kus andmed asuvad?</h3>
      <p>Andmed salvestab vormiteenus, mille kaudu kontaktid meieni jõuavad. Lehe fondid laaditakse Google Fontsist, seega näeb Google su IP-aadressi. Analüütika- ja reklaamiküpsiseid siin lehel pole.</p>
      <h3>Kui kaua andmeid hoiame ja mis õigused sul on?</h3>
      <p>Kui sa meie kliendiks ei saa, kustutame andmed hiljemalt 24 kuud pärast viimast suhtlust. Igal ajal võid küsida, mis andmed meil sinu kohta on, ja paluda neid parandada või kustutada: kirjuta hain.sarg@gmail.com. Kaebusega saad pöörduda Andmekaitse Inspektsiooni (www.aki.ee).</p>""",
  back="← Tagasi", foot_left="© 2026 Gym Lead Lab · OÜ Eulers",
  foot_links='<a href="/kit/et/">Tasuta juhend</a> · <a href="/mission/?lang=et">Meist</a> · <a href="#privacy">Privaatsus</a>',
  js=dict(step2='Veel üks samm. E-post: <b></b> · <button type="button" class="linkbtn" id="back">muuda</button>',
          bad_email="Selline e-posti aadress ei tundu õige.",
          bad_phone="Lisa number koos suunakoodiga, näiteks +372 5123 4567.",
          no_consent="Tee kasti linnuke, siis saame sulle helistada.",
          offline="Vorm pole veel ühendatud, nii et midagi ei saadetud. Proovi hiljem uuesti.",
          sending="Saadan…", error="Midagi läks viltu ja andmed ei jõudnud meieni. Proovi uuesti või kirjuta hain.sarg@gmail.com."),
  area="Estonia", service="Tulemuspõhine liikmete juurdetoomine spordiklubidele"),
 "en": dict(
  path="en", title="More members for your gym | Gym Lead Lab",
  desc="For independent gyms and studios: we set up how you answer and follow up every enquiry, so more of them become members. The first 5 gyms in each country pay nothing upfront, only two months' fee for each new member.",
  locale="en_GB", nav_cta=("/kit/en/", "Free 2027 guide", "Guide"),
  mission=("/mission/?lang=en", "Our mission"), offer_id="offer",
  status="Looking for our first 5 gyms and studios", h1='Want more members <span>in your gym?</span>',
  pitch="For gyms, fitness clubs and studios: we help turn enquiries into members. Nothing upfront, you pay only when a new member joins.",
  email_label="Email address", email_ph="Your email address", btn1="Apply",
  club_ph="Gym or studio name (optional)", phone_label="Phone number", phone_ph="Your phone number", btn2="Send",
  consent='I agree that Gym Lead Lab may contact me by phone and email about my application, as described in the <a href="#privacy">privacy notice</a>. I can withdraw my consent at any time.',
  done_b="Thanks, we've got it!", done_s="We'll call you soon to talk about how we can help.",
  fine='Two quick steps: email, then phone. We call you and talk, with no obligation, about whether we can help. <a href="#privacy">Privacy</a>',
  r_id="guide", r_eyebrow="Free guide for 2027", r_h2="What the fastest-growing gyms do differently",
  kit=("/kit/en/", ""),
  h_eyebrow="How it works", h_id="how", h_h2="You pay us only when a new member joins",
  steps=[("A 15-minute call", "We look at your gym and your numbers together and show you where you lose the most interested people. No obligation."),
         ("We do the work", "A lead page and trial offer, and ads paid from our budget. We call your leads and book their visits. You welcome them."),
         ("You pay only for new members", "For each new member, you pay two months of their membership fee. No new members, no invoice.")],
  f_eyebrow="Who's behind it", f_alt="Hain Särg, founder of Gym Lead Lab",
  f_quote="“I've spent 8 years selling face to face and leading sales teams. Now I help gyms do the same.”",
  f_who="<b>Hain Särg</b>, founder, Gym Lead Lab", f_facts="8 years in sales · 15,000+ sales conversations · 2,100+ sales made face to face",
  f_link="Why I started Gym Lead Lab →",
  q_id="faq", q_eyebrow="Questions", q_h2="Before you apply",
  faq=[("What is Gym Lead Lab?", "Gym Lead Lab helps independent gyms and studios get more members. We build the system that answers new enquiries fast and make your Instagram and Facebook ads. The company is run by OÜ Eulers in Estonia."),
       ("How much does it cost?", 'In the pilot, €0 upfront and €0 a month, and we pay the ad budget. For each new member you pay two months of their membership fee. After 90 days you decide whether to continue. <a href="/en/terms/">Full terms</a>.'),
       ("Is there a contract?", "No long-term contract. We put the terms in writing before we start. You can stop any time, and your lead list stays yours."),
       ("Do you work outside Estonia and Hungary?", "The pilot starts in Estonia and Hungary, with 5 spots in each. If your gym is elsewhere in Europe, apply anyway: we'll tell you honestly whether we can help."),
       ("What happens after I apply?", "We call you and spend about 15 minutes working out whether we can help your gym. If we can, we explain the terms. If not, we'll tell you honestly.")],
  last_h2="Want more members in your gym?", last_lead="Leave your email and phone number, and we'll call you.", last_cta="Apply",
  mission_line="No one should be afraid to start.",
  privacy_h="Privacy notice",
  privacy="""<p>Gym Lead Lab is run by OÜ Eulers (registry code 14942836, Mäe tn 2a, Elva, Estonia). Contact: hain.sarg@gmail.com</p>
      <h3>What data do we collect?</h3>
      <p>Only the email address, phone number and gym name (if you give it) you give us, and what you agreed to and when. We use them to contact you by phone and email and talk about whether we can help your gym. The legal basis is your consent, which you can withdraw at any time by emailing hain.sarg@gmail.com. We never sell or share your details.</p>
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
        {"@type": "Service", "name": p["service"], "provider": {"@id": "https://gymleadlab.eu/#org"}, "areaServed": p["area"], "description": p["desc"]}]}
    nav = f'<a class="navcta" href="{p["nav_cta"][0]}"><span class="long">{p["nav_cta"][1]}</span><span class="short">{p["nav_cta"][2]}</span></a>' if p.get("nav_cta") else ""
    stats = "\n        ".join(f'<div class="card"><b>{n}</b><span>{t}</span></div>' for n, t in p.get("r_stats", []))
    steps = "\n        ".join(f'<li class="card"><h3>{a}</h3><p>{b}</p></li>' for a, b in p["steps"])
    big_num, big_rest = p.get("r_num", "14%"), p.get("r_big")
    proof = (f'<div class="card big">\n        <span class="num">{big_num}</span>\n        <p>{big_rest}</p>\n      </div>\n      <div class="stats">\n        {stats}\n      </div>\n      ') if big_rest else ""
    if p.get("r_method"):
        how = f'<details class="how"><summary>{p["how"]}</summary><p class="method">{p["r_method"]}</p></details>\n      '
    elif p.get("r_more"):
        how = f'<p class="method"><a href="{p["r_more"][0]}">{p["r_more"][1]}</a></p>\n      '
    else:
        how = ""
    # the research block is only shown when there is research (EN has none: its guide sits at the bottom)
    research = (f'    <section class="sec" id="{p["r_id"]}" aria-labelledby="{p["r_id"]}-title">\n'
                f'      <p class="eyebrow">{p["r_eyebrow"]}</p>\n'
                f'      <h2 id="{p["r_id"]}-title">{p["r_h2"]}</h2>\n'
                f'      {proof}\n'
                f'      {how}\n'
                f'    </section>\n') if (proof or how) else ""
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
            <label class="sr" for="club">{p['club_ph']}</label>
            <input id="club" name="club" type="text" placeholder="{p['club_ph']}" autocomplete="organization" maxlength="100">
          </div>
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
{research}
    <section class="sec" id="{p['h_id']}" aria-labelledby="{p['h_id']}-title">
      <p class="eyebrow">{p['h_eyebrow']}</p>
      <h2 id="{p['h_id']}-title">{p['h_h2']}</h2>
      <ol class="steps">
        {steps}
      </ol>
    </section>

    {offer_section(l, p['offer_id'])}

    {founder_section(l)}

    <section class="sec last" aria-labelledby="last-title">
      <h2 id="last-title">{p['last_h2']}</h2>
      <p class="lead">{p['last_lead']}</p>
      {bottom_form(l)}
    </section>

    {guide_card(l)}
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

{guide_modal(l)}
</body>
</html>
"""


TERMS = {
 "hu": dict(path="feltetelek", home="/", offer="/#ajanlat", title="Alapító edzőtermi pilot: feltételek | Gym Lead Lab",
  desc="Az alapító edzőtermi pilot teljes feltételei: mit építünk, mit fizetsz, ki számít új tagnak, és mi történik 90 nap után.",
  h1="Alapító edzőtermi pilot: feltételek", nav="Főoldal", back="← Vissza az ajánlathoz", foot="© 2026 Gym Lead Lab · OÜ Eulers, Észtország",
  who=("Kinek szól?", "Független edzőtermeknek, stúdióknak és személyi edzőknek. Magyarországon 5 hely van. Nem neked szól, ha franchise vagy, és a marketinget a központ intézi, vagy ha a termed már most is tele van. Láncoknak külön ajánlatot adunk."),
  pay=("Mit fizetsz?", "90 napig nincs beállítási és havidíj, a hirdetési keretet pedig mi fizetjük. Minden új tagért két havi tagdíjat fizetsz. Havonta egyszer számlázunk: minden hónap végén az abban a hónapban csatlakozott új tagokért. Nincs új tag, nincs számla."),
  member=("Ki számít új tagnak?", "Aki a mi hirdetéseinken keresztül érkezett, és 60 napon belül fizetős bérletet vagy csomagot vásárolt. Az ingyenes vagy kedvezményes próba sosem számít. Az új tagokat te jelölöd a rendszerben."),
  fee=("Mit jelent a két havi díj?", ["Havi bérlet: annak a bérletnek két havi ára, amellyel a tag csatlakozik.",
       "Alkalmas bérlet vagy csomag (jóga, pilates, csoportos órák): az első teljes árú csomag árának kétszerese, legfeljebb a havi korlátlan bérleted kéthavi ára.",
       "Személyi edzés: az ügyfél csomagjából két hónapnyi edzés ára.",
       "Éves vagy szezonális bérlet: az ár két hónapra eső része."]),
  contract=("Szerződés és kilépés", "Nincs hosszú távú szerződés. A feltételeket indulás előtt írásba foglaljuk. Bármikor kiszállhatsz, és az érdeklődők listája nálad marad. A 45. napon együtt megnézzük a számokat: ha addig nem jöttek érdeklődők, bármelyikünk idő előtt lezárhatja a pilotot. A forintösszegek tájékoztató jellegűek.")),
 "et": dict(path="et/tingimused", home="/et/", offer="/et/#pakkumine", title="Viis esimest klubi: tingimused | Gym Lead Lab",
  desc="Kõik tingimused: mis me ära teeme, mis see maksab, kes on uus liige ja mis saab pärast 90 päeva.",
  h1="Viis esimest klubi: tingimused", nav="Avaleht", back="← Tagasi pakkumise juurde", foot="© 2026 Gym Lead Lab · OÜ Eulers",
  who=("Kellele?", "Iseseisvatele spordiklubidele, stuudiotele ja personaaltreeneritele. Eestis on viis kohta. Ei sobi frantsiisidele, kelle turundust tehakse keskselt, ega klubidele, mis on juba täis. Kettidele teeme eraldi pakkumise."),
  pay=("Mis see maksab?", "Esimesed 90 päeva pole liitumis- ega kuutasu ning reklaamiraha maksame meie. Iga uue liikme eest maksad meile kahe kuu liikmetasu. Arve tuleb kord kuus: kuu lõpus nende uute liikmete eest, kes sel kuul liitusid. Pole uusi liikmeid, pole ka arvet."),
  member=("Kes on uus liige?", "Inimene, kes tuli meie reklaamide kaudu ja ostis 60 päeva jooksul tasulise kuukaardi või paketi. Tasuta või soodushinnaga proovitrenn ei loe kunagi. Liitunud märgid süsteemis ise."),
  fee=("Mis on kahe kuu tasu?", ["Kuukaart: selle kuukaardi kahe kuu hind, millega liige liitub.",
       "Kordade kaart või pakett (jooga, pilates, rühmatrennid): esimese täishinnaga paketi hind kahekordselt, kuid mitte rohkem kui sinu piiramatu kuukaardi kahe kuu hind.",
       "Personaaltreening: kahe kuu jagu trenne paketist, mille klient ostab.",
       "Aasta- või hooajakaart: selle hinnast kahe kuu osa."]),
  contract=("Leping ja lõpetamine", "Pikka lepingut pole. Tingimused paneme enne algust kirja. Lõpetada võid igal ajal ning huviliste nimekiri jääb sulle. 45. päeval vaatame numbrid koos üle: kui selleks ajaks pole huvilisi tulnud, võib kumbki pool koostöö varem lõpetada. Hinnad on ilma käibemaksuta.")),
 "en": dict(path="en/terms", home="/en/", offer="/en/#offer", title="Founding Gym Pilot: terms | Gym Lead Lab",
  desc="The full terms of the Founding Gym Pilot: what we build, what you pay, who counts as a new member and what happens after 90 days.",
  h1="Founding Gym Pilot: terms", nav="Home", back="← Back to the offer", foot="© 2026 Gym Lead Lab · OÜ Eulers, Estonia",
  who=("Who it's for", "Independent gyms, studios and personal trainers. There are 5 spots in Estonia and 5 in Hungary. It's not a fit for franchises whose marketing is run centrally, or for gyms that are already full. Chains get a separate proposal."),
  pay=("What you pay", "No setup or monthly fee for 90 days, and we pay the ad budget. For each new member, you pay us two months of their membership fee. We invoice once a month: at the end of each month, for the new members who joined that month. No new members, no invoice."),
  member=("Who counts as a new member", "Someone who came through our ads and bought a paid membership or package within 60 days. Free or discounted trials never count. You mark who joined in the system."),
  fee=("What two months' fee means", ["Monthly membership: two months of the plan they join on.",
       "Class packs or drop-ins (yoga, Pilates, group classes): twice the first full-price pack they buy after the intro offer, capped at two months of your unlimited price.",
       "Personal training: two months' worth of sessions from the package the client buys.",
       "Annual or term plans: two months' share of the price."]),
  contract=("Contract and stopping", "No long-term contract. We put the terms in writing before we start. You can stop any time, and your lead list stays yours. On day 45 we look at the numbers together: if no leads have come in by then, either of us can end the pilot early. Prices exclude VAT.")),
}

def terms_page(l):
    t, o = TERMS[l], OFFER[l]
    url = f"https://gymleadlab.eu/{t['path']}/"
    ul = lambda xs: "<ul>" + "".join(f"<li>{html.escape(x)}</li>" for x in xs) + "</ul>"
    alts = "\n".join(f'<link rel="alternate" hreflang="{k}" href="https://gymleadlab.eu/{v["path"]}/">' for k, v in TERMS.items())
    sw = switcher(l, {k: f"/{v['path']}/" for k, v in TERMS.items()})
    sec = lambda h, body: f"<h3>{html.escape(h)}</h3>{body}"
    body = "".join([
        sec(t["who"][0], f"<p>{html.escape(t['who'][1])}</p>"),
        sec(o["build_h"], ul(o["build"])),
        sec(t["pay"][0], f"<p>{html.escape(t['pay'][1])}</p>"),
        sec(t["member"][0], f"<p>{html.escape(t['member'][1])}</p>"),
        sec(t["fee"][0], ul(t["fee"][1])),
        sec(o["ask_h"], ul(o.get("terms_ask", o["ask"]))),
        sec(o["after_h"], f"<p>{html.escape(o['after_p'])}</p>"),
        sec(t["contract"][0], f"<p>{html.escape(t['contract'][1])}</p>")])
    return f"""<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{url}">
{alts}
<meta name="theme-color" content="#0B0F1A">
<link rel="icon" type="image/png" href="/icon.png">
</head>
<body>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Sora:wght@700;800&display=swap">
{STYLE}
<div class="bg" aria-hidden="true"><div class="glow blue"></div><div class="glow lime"></div><div class="lines"></div></div>
<div class="shell">
  <header class="top">
    <a class="lockup" href="{t['home']}" aria-label="Gym Lead Lab">Gym Lead<span class="tag"><span>Lab</span></span></a>
    <nav class="nav" aria-label="Menu">
      <a class="navlink opt" href="{t['home']}">{t['nav']}</a>
      {sw}
    </nav>
  </header>
  <main class="legal">
    <p class="eyebrow">Gym Lead Lab</p>
    <h1>{t['h1']}</h1>
    {body}
    <a class="back" href="{t['offer']}">{t['back']}</a>
  </main>
  <footer class="foot"><span>{t['foot']}</span><span><a href="{t['home']}">gymleadlab.eu</a></span></footer>
</div>
</body>
</html>
"""

for l in TERMS:
    d = ROOT / TERMS[l]["path"]
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(terms_page(l), encoding="utf-8")

for l in ("et", "en"):
    d = ROOT / P[l]["path"]
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(page(l), encoding="utf-8")
def put_switch(path, cur, hrefs, data_set=False, where=None):
    f = ROOT / path
    t = f.read_text(encoding="utf-8")
    css = '<style id="gll-lang-css">\n' + SWITCH_CSS + '\n</style>\n'
    t = re.sub(r'<style id="gll-lang-css">.*?</style>\n', "", t, flags=re.S)
    t = t.replace("</head>", css + "</head>", 1)
    t = re.sub(r'<details class="gll-lang">.*?</details><script>if\(!window.__gllLang\).*?</script>', "", t, flags=re.S)
    t = where(t, switcher(cur, hrefs, data_set))
    f.write_text(t, encoding="utf-8")

KIT = {"hu": "/kit/hu/", "et": "/kit/et/", "en": "/kit/en/"}
put_switch("kit/hu/index.html", "hu", KIT, where=lambda t, sw: t.replace('<span class="hdr-r">', '<span class="hdr-r">' + sw, 1))
put_switch("kit/et/index.html", "et", KIT, where=lambda t, sw: t.replace('<span class="hdr-r">', '<span class="hdr-r">' + sw, 1))
from kit_form import simplify as _kit_simplify
for _p, _l in (("kit/hu/index.html", "hu"), ("kit/et/index.html", "et"), ("kit/en/index.html", "en")):
    _f = ROOT / _p; _s = _f.read_text(encoding="utf-8"); _o = _kit_simplify(_s, _l)
    if _o != _s: _f.write_text(_o, encoding="utf-8")
put_embed("kit/hu/index.html", "/#ajanlat")
put_embed("kit/et/index.html", "/et/#pakkumine")
put_embed("kit/en/index.html", "/en/#offer")
put_switch("kit/en/index.html", "en", KIT, where=lambda t, sw: t.replace('<span class="hdr-r">', '<span class="hdr-r">' + sw, 1))
def mission_where(t, sw):
    t = re.sub(r'<nav class="lang" aria-label="[^"]*">.*?</nav>', '<nav class="lang-wrap" aria-label="Nyelv / Keel / Language"></nav>', t, flags=re.S)
    return t.replace('<nav class="lang-wrap" aria-label="Nyelv / Keel / Language"></nav>', '<nav class="lang-wrap" aria-label="Nyelv / Keel / Language">' + sw + '</nav>', 1)
put_switch("mission/index.html", "hu", {"hu": "?lang=hu", "et": "?lang=et", "en": "?lang=en"}, data_set=True, where=mission_where)

print("built hu (updated), et, en, terms pages, switcher on mission and guide pages")

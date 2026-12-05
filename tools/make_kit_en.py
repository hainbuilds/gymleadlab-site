"""Build kit/en/index.html (the English, Europe-wide guide page) from lead-magnet/landing.html.

The source page offers the two Budapest reports. This page offers one guide: the Europe edition of
"6 reasons people skip your gym" (lead-magnet/en/). Run this, then tools/build_pages.py, which adds
the language switcher.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "..", "lead-magnet", "landing.html")
OUT = os.path.join(ROOT, "kit", "en", "index.html")

s = open(SRC, encoding="utf-8").read()


def rep(a, b, count=1):
    global s
    n = s.count(a)
    assert n == count, f"expected {count}x, found {n}x: {a[:80]}"
    s = s.replace(a, b)


PDF = "6-reasons-people-skip-your-gym.pdf"

# head
rep("<title>2027 Membership Growth Kit | Gym Lead Lab</title>",
    "<title>Free 2027 gym growth guide | Gym Lead Lab</title>")
rep('content="Two short reports for gym and studio owners: what people in Budapest want to know before they join, and where gyms lose them after they enquire. Free."',
    'content="A free guide for gym and studio owners: what fast-growing gyms in the US and Europe do differently, where gyms lose interested people, and the messages to send. Built on 249 expert videos and 5 published studies."')
rep('<meta property="og:title" content="Get your 2027 Membership Growth Kit">',
    '<meta property="og:title" content="Free 2027 gym growth guide">')
rep('content="Free for Budapest gyms and studios: two short reports with step-by-step fixes and messages you can send today."',
    'content="What fast-growing gyms in the US and Europe do differently: 6 leaks, how to fix each one, and messages you can send today."')
rep('content="https://gymleadlab.eu/kit/assets/og-kit.png"', 'content="https://gymleadlab.eu/kit/en/assets/g-cover.png"')
rep('<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n', "")
rep('<meta property="og:url" content="https://gymleadlab.eu/kit/">',
    '<meta property="og:url" content="https://gymleadlab.eu/kit/en/">\n<link rel="canonical" href="https://gymleadlab.eu/kit/en/">')
rep('<meta name="twitter:card" content="summary_large_image">', '<meta name="twitter:card" content="summary">')
rep(".previews figcaption {", ".creds b { white-space: nowrap; }\n.previews figcaption {")

# header
rep('<span class="hdr-r"><a class="lang" href="landing-hu.html" lang="hu">HU</a><a class="cta-link" href="#get">Get the 2027 kit</a></span>',
    '<span class="hdr-r"><a class="cta-link" href="#get">Get the free guide</a></span>')

# hero
rep('<h1>Get your 2027 <em>Membership Growth Kit</em></h1>', '<h1>Your free <em>2027 gym growth guide</em></h1>')
rep('<p class="lede">Plan your 2027 now. Two free reports with our recommendations for growing your gym or studio in Budapest next year: step-by-step fixes and messages you can send today.</p>',
    '<p class="lede">What fast-growing gyms in the US and Europe do differently, in one short guide: where gyms lose interested people, how to fix each leak, and what to do before 2027.</p>')
rep('<li><span><b>What people in Budapest ask</b> before they choose a gym, and how to answer it in your ads</span></li>',
    '<li><span><b>Built on 249 expert videos</b> from 14 gym-growth companies in the US and Europe, plus 5 published studies</span></li>')
rep('<div class="proof"><b>92%</b><span>of Budapest gym websites we tested take 3+ seconds to load on a phone. Is yours one of them?</span></div>',
    '<div class="proof"><b>9 in 10</b><span>gym websites we speed-tested take 3+ seconds to load on a phone. Is yours one of them?</span></div>')

# form
rep('value="2027 Membership Growth Kit landing page"', 'value="2027 guide page (EN, Europe)"')
rep("<h3>Where should we send your kit?</h3>", "<h3>Where should we send your guide?</h3>")
rep("Two reports, about 15 minutes of reading in total.", "One short guide, about 10 minutes of reading.")
rep('placeholder="you@yourgym.hu"', 'placeholder="you@yourgym.com"')
rep('<p class="help">The first 5 gyms in each country pay nothing upfront: we run the ads, pay the ad budget and call every lead. You only pay two months\' fee for each new member. Leave your number and we\'ll call you to talk it through. Optional.</p>',
    '<p class="help">We\'re starting with 5 gyms in Estonia and 5 in Hungary. They pay nothing upfront: we pay the ads and call every lead, and they pay two months\' fee per new member. Elsewhere in Europe? Leave your number anyway and we\'ll tell you honestly whether we can help. Optional.</p>')
rep('value="+36 " placeholder="+36 30 123 4567"', 'value="" placeholder="With country code, e.g. +44 7700 900123"')
rep("Skip, just send the kit", "Skip, just send the guide")
rep('<button type="submit" class="btn" id="submit">Get our 2027 Membership Growth Kit</button>',
    '<button type="submit" class="btn" id="submit">Send me the guide</button>')
rep("<h3>Your kit is ready 🎉</h3>", "<h3>Your guide is ready 🎉</h3>")
rep('<p class="help" id="done-msg">Download both reports below.</p>', '<p class="help" id="done-msg">Download it below.</p>')
rep('''          <a href="5-questions-before-choosing-a-gym.pdf" download>5 questions people ask before they choose a gym <span>PDF ↓</span></a>
          <a href="6-reasons-people-skip-your-gym.pdf" download>6 reasons people skip your gym <span>PDF ↓</span></a>''',
    f'''          <a href="{PDF}" download>6 reasons people skip your gym <span>PDF ↓</span></a>''')
rep('<p class="fine">Start with the first one. It takes about 5 minutes.</p>',
    '<p class="fine">Start with “The short version” on page 2. It takes 2 minutes.</p>')
rep("<b>Open to the first 5 gyms in each country</b>", "<b>Pilot open in Estonia and Hungary</b>")

# calculator: euros instead of forints
rep('<input type="range" id="r_price" min="8000" max="60000" step="1000" value="20000">',
    '<input type="range" id="r_price" min="20" max="200" step="5" value="50">')
import re
s, n = re.subn(r"const huf = n => .*?' Ft';", "const huf = n => '€' + Math.round(n).toLocaleString('en-GB');", s)
assert n == 1, "huf"
rep("  if (n == 2 && !form.phone.value) form.phone.value = '+36 ';\n", "")

rep("/* the field starts with +36: on its own that counts as no number */\nfunction phoneValue() { const v = form.phone.value.trim(); return /^\\+?36$/.test(v.replace(/\\s/g, '')) ? '' : v; }",
    "function phoneValue() { return form.phone.value.trim(); }")

rep("Download both reports below. We'll give you a call soon.", "Download your guide below. We'll give you a call soon.")
rep("'Download both reports below.'", "'Download your guide below.'")

# look inside
rep('''    <figure><img src="assets/r1-cover.png" alt="Cover of the report 5 questions people ask before they choose a gym"><figcaption>Report 1 · What people ask</figcaption></figure>
    <figure><img src="assets/r1-move.png" alt="Page: advertise to people who live nearby"><figcaption>6 moves to win new members</figcaption></figure>
    <figure><img src="assets/r2-landing.png" alt="Page comparing a typical gym homepage with a page that books visits"><figcaption>Report 2 · Examples you can copy</figcaption></figure>
    <figure><img src="assets/r2-messages.png" alt="Page of ready-to-send text messages"><figcaption>Messages you can send today</figcaption></figure>''',
    '''    <figure><img src="assets/g-cover.png" alt="Cover of the guide 6 reasons people skip your gym" loading="lazy"><figcaption>The 6 leaks, at a glance</figcaption></figure>
    <figure><img src="assets/g-offer.png" alt="Page: an offer before and after, naming one result and a start date" loading="lazy"><figcaption>Offers that sell</figcaption></figure>
    <figure><img src="assets/g-landing.png" alt="Page comparing a typical gym homepage with a page that books visits" loading="lazy"><figcaption>Examples you can copy</figcaption></figure>
    <figure><img src="assets/g-messages.png" alt="Page of ready-to-send text messages" loading="lazy"><figcaption>Messages you can send today</figcaption></figure>''')

# research
rep('<p class="sub">Every tip is backed by real conversations, published studies or proven results from gyms in the US and Europe. <a href="research.html">See the full research →</a></p>',
    '<p class="sub">Every tip is backed by published studies or results that gyms in the US and Europe report. <a href="/kit/hu/research.html">See the full research →</a></p>')
rep('''    <div><b class="k">213</b><h3>Budapest websites tested</h3><p>We speed-tested the websites of 213 Budapest gyms in a standard phone test.</p></div>
    <div><b class="k">21</b><h3>Budapest conversations</h3><p>Real questions from people choosing a gym, coach or class in the city.</p></div>
    <div><b class="k">249</b><h3>Expert videos analysed</h3><p>What works for gyms in the US and Europe, from 14 leading gym-growth companies.</p></div>
    <div><b class="k">5</b><h3>Published studies</h3><p>Including a survey of 753 Hungarian gym-goers and a 13,000-person European study.</p></div>''',
    '''    <div><b class="k">249</b><h3>Expert videos analysed</h3><p>What works for gyms in the US and Europe, from 14 gym-growth companies.</p></div>
    <div><b class="k">7</b><h3>Countries</h3><p>The US, the UK, Ireland, Germany, the Netherlands, Spain and Italy.</p></div>
    <div><b class="k">5</b><h3>Published studies</h3><p>Including a 13,000-person European study.</p></div>
    <div><b class="k">213</b><h3>Websites speed-tested</h3><p>Gym websites we tested ourselves in a standard phone test.</p></div>''')

# pilot
rep("<h2>The first 5 gyms in each country: <em>€0 upfront</em>, you pay us only for new members</h2>",
    "<h2>Starting in Estonia and Hungary: <em>€0 upfront</em>, you pay us only for new members</h2>")
rep("<p class=\"sub\">We run the ads, pay the ad budget, call every lead and book their visit.",
    "<p class=\"sub\">We're piloting with 5 gyms in Estonia and 5 in Hungary. Other countries: <a href=\"/en/\">join the waitlist</a>, and we'll email you when we open there. We run the ads, pay the ad budget, call every lead and book their visit.")
rep('<div class="eyebrow">Founding Gym Pilot · 5 spots per country</div>', '<div class="eyebrow">Founding Gym Pilot · Estonia and Hungary</div>')
rep('<a class="btn" href="#get">Claim a spot →</a>', '<a class="btn" href="/en/">Join the waitlist →</a>')

# FAQ
rep("<details><summary>Is the kit really free?</summary><p>Yes. You get both reports straight away,",
    "<details><summary>Is the guide really free?</summary><p>Yes. You get it straight away,")
rep("<p>Independent gyms, studios, personal trainers, boxing and martial arts gyms, yoga and Pilates studios in Budapest. The reports point out where the advice differs for small studios and bigger gyms.</p>",
    "<p>Independent gyms, studios, personal trainers, boxing and martial arts gyms, yoga and Pilates studios, wherever you are.</p>")
rep("We use your email to send the kit,", "We use your email to send the guide,")

# last call, privacy, footer
rep("<h2>Get our free <em>2027 Membership Growth Kit</em></h2>\n  <a class=\"btn\" href=\"#get\">Get our 2027 Membership Growth Kit →</a>",
    "<h2>Get your free <em>2027 gym growth guide</em></h2>\n  <a class=\"btn\" href=\"#get\">Send me the guide →</a>")
rep("You can also complain to the Hungarian data protection authority (NAIH, www.naih.hu) or the Estonian one (www.aki.ee).",
    "You can also complain to the data protection authority in your country, or to the Estonian one (www.aki.ee).")
rep('<span><a href="research.html">Research</a> · <a href="#faq">FAQ</a>',
    '<span><a href="/en/">Home</a> · <a href="/kit/hu/research.html">Research</a> · <a href="#faq">FAQ</a>')

# ?for=studio / ?for=gym variants
rep("status: 'Free for studio owners in Budapest'", "status: 'Free for studio owners'")
rep("lede: 'For PT, small-group, pilates, yoga, CrossFit and EMS studios in Budapest. Two free reports: what people",
    "lede: 'For PT, small-group, pilates, yoga, CrossFit and EMS studios. One free guide: what people")
rep("status: 'Free for gym and fitness club owners in Budapest'", "status: 'Free for gym and fitness club owners'")
rep("lede: 'For gyms and fitness clubs in Budapest. Two free reports: what people", "lede: 'For gyms and fitness clubs. One free guide: what people")

CHECK = ("Budapest", "Hungarian", "+36", "Ft'", "kit is", "both reports")
for word in CHECK: assert word not in s, word

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(s)
print("wrote", OUT)

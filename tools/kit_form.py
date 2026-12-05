"""One-step guide form for the /kit/ pages.

The guide is a free, low-commitment download, so its form asks only for an
optional first name and an email (plus an unticked tips checkbox). Asking
about the pilot happens afterwards: the thank-you screen shows an optional
"want a call?" box with a phone field, sent as its own submission.

simplify(html, lang) turns the old 4-step form (email, role, size, phone,
consents) into that shape. It is idempotent: a page without the old role
step is returned unchanged. build_pages.py runs it on every kit page.
"""
import json
import re

L = {
    "et": dict(
        lang_name="Estonian",
        call_h="Tahad ühte viiest kohast?",
        call_p="Reklaamid teeme ja reklaamiraha maksame meie, helistame ka igale huvilisele. Sina maksad ainult uute liikmete eest: kahe kuu liikmetasu.",
        phone_label="Telefoninumber",
        call_btn="Helistage mulle",
        call_fine="Numbrit kasutame ainult selle kõne jaoks.",
        call_done="Aitäh! Helistame lähiajal.",
        sending="Saadan…",
    ),
    "hu": dict(
        lang_name="Hungarian",
        call_h="Szeretnél egyet az 5 helyből?",
        call_p="A hirdetéseket mi futtatjuk és fizetjük, és minden érdeklődőt felhívunk. Te csak az új tagokért fizetsz: tagonként két havi tagdíjat.",
        phone_label="Telefonszám",
        call_btn="Hívjatok fel",
        call_fine="A számodat csak erre a hívásra használjuk.",
        call_done="Köszönjük! Hamarosan hívunk.",
        sending="Küldés…",
    ),
    "en": dict(
        lang_name="English",
        call_h="Want Gym Lead Lab in your country?",
        call_p="We run and pay for the ads, call every lead, and you only pay for new members. We're piloting in Estonia and Hungary first. Leave your number and we'll tell you when we open in your country.",
        phone_label="Your phone number",
        call_btn="Add me to the waitlist",
        call_fine="We'll use your number only for this.",
        call_done="Thanks! You're on the waitlist.",
        tag="waitlist",
        sending="Sending…",
    ),
}

CSS = """
/* one-step guide form + optional call box (tools/kit_form.py) */
#get .step[data-step="1"] .check { margin-top: 14px; }
#get .step[data-step="1"] .fine { margin: 6px 0 14px; }
.callbox { margin-top: 20px; padding: 18px; border-radius: 14px; background: #f4f6fb; border: 1px solid #e2e8f0; }
.callbox > b { display: block; font-size: 17px; margin-bottom: 6px; }
.callbox .help { margin: 0 0 12px; }
.callbox .btn { margin-top: 10px; }
.callbox .fine { margin: 10px 0 0; }
"""


def _one(pattern, text, what):
    m = re.search(pattern, text, re.S)
    assert m, f"kit_form: {what} not found"
    return m


def simplify(t, lang):
    if 'data-step="role"' not in t:
        return t
    s = L[lang]

    form_m = _one(r'<div class="steps" aria-hidden="true">.*?</div>\s*<form id="kit" novalidate>(.*?)</form>', t, "form")
    body = form_m.group(1)
    hidden = "".join(
        ln + "\n" for ln in body[:body.index('<div class="step')].split("\n")
        if ln.strip().startswith("<input") and 'id="role"' not in ln and 'id="members"' not in ln
    )
    step1 = _one(r'<div class="step on" data-step="1">(.*?)\n      </div>\n', body, "step 1").group(1)
    step3 = _one(r'<div class="step" data-step="3">(.*?)\n      </div>\n', body, "step 3").group(1)
    done = _one(r'<div class="step done" data-step="4">(.*?)\n      </div>\n', body, "done step").group(1)
    phone_in = _one(r'<input type="tel" id="phone"[^>]*>', body, "phone input").group(0)
    prefix = re.search(r'value="([^"]*)"', phone_in).group(1)

    consent_email = _one(r'<label class="check"><input type="checkbox" name="consent_email".*?</label>', step3, "tips checkbox").group(0)
    privacy = _one(r'<p class="fine" style="margin-top:0">(.*?)</p>', step3, "privacy line").group(1)
    submit = _one(r'<button type="submit"[^>]*>.*?</button>', step3, "submit button").group(0)

    step1 = re.sub(r'\s*<div class="err" id="err1"></div>\s*<button type="button" class="btn" data-next="2">.*?</button>', "", step1, flags=re.S)
    step1 += (
        f"\n        {consent_email}"
        f'\n        <p class="fine">{privacy}</p>'
        '\n        <div class="err" id="err1"></div>'
        f"\n        {submit}"
    )

    more = _one(r'<div class="founding-mini">.*?(<a href="[^"]*">.*?</a>)</div>', done, "offer link").group(1)
    callbox = (
        '<div class="callbox" id="callbox">\n'
        f'          <b>{s["call_h"]}</b>\n'
        f'          <p class="help">{s["call_p"]} {more}</p>\n'
        f'          <label class="f" for="phone">{s["phone_label"]}</label>\n'
        f"          {phone_in}\n"
        '          <div class="err" id="err2"></div>\n'
        f'          <button type="button" class="btn" id="callme">{s["call_btn"]}</button>\n'
        f'          <p class="fine">{s["call_fine"]}</p>\n'
        "        </div>"
    )
    done = re.sub(r'<div class="founding-mini">.*?</div>', lambda m: callbox, done, flags=re.S)

    new_form = (
        '<form id="kit" novalidate>\n'
        + hidden
        + '\n      <div class="step on" data-step="1">' + step1 + "\n      </div>\n"
        + '\n      <div class="step done" data-step="4">' + done + "\n      </div>\n"
        + "    </form>"
    )
    t = t[:form_m.start()] + new_form + t[form_m.end():]

    # script: everything from `const form = ...` up to the booking-calendar comment
    js = t
    a = js.index("const form = document.getElementById('kit');")
    cal = js.index("const CAL_URL", a)
    b = js.rindex("\n/*", a, cal) + 1
    old = js[a:b]
    err_email = _one(r"getElementById\('err1'\)\.textContent = ('[^']*'|\"[^\"]*\")", old, "email error").group(1)
    err_phone = _one(r"getElementById\('err2'\)\.textContent = ('[^']*'|\"[^\"]*\")", old, "phone error").group(1)
    err_any = _one(r"getElementById\('err3'\)\.textContent = ('[^']*'|\"[^\"]*\")", old, "send error").group(1)
    submit_label = re.search(r">(.*?)</button>", submit).group(1)
    digits = re.sub(r"\D", "", prefix)

    new_js = f"""const form = document.getElementById('kit');
const PREFIX = '{digits}';
function show(n) {{
  form.querySelectorAll('.step').forEach(s => s.classList.toggle('on', s.dataset.step == n));
}}
function validEmail(v) {{ return /^[^\\s@]+@[^\\s@]+\\.[^\\s@]{{2,}}$/.test(v); }}
function validPhone(v) {{ return v.replace(/\\D/g, '').length >= 7; }}
/* the phone field may start with the country code: on its own that counts as no number */
function phoneValue() {{ const v = form.phone.value.trim(); return PREFIX && v.replace(/\\D/g, '') === PREFIX ? '' : v; }}

form.addEventListener('submit', e => {{
  e.preventDefault();
  if (!validEmail(form.email.value.trim())) {{ document.getElementById('err1').textContent = {err_email}; form.email.focus(); return; }}
  document.getElementById('err1').textContent = '';
  form.first_name.value = form.first_name.value.trim();
  document.getElementById('consent_time').value = new Date().toISOString();
  document.getElementById('consent_text').value = (form.consent_email.checked ? 'Agreed to: email tips | Shown in {s["lang_name"]}: ' + form.consent_email.parentNode.textContent.trim() : 'Guide only, no marketing consent');
  const fd = new FormData(form); fd.delete('phone');
  const btn = document.getElementById('submit');
  btn.disabled = true; btn.textContent = {json.dumps(s['sending'], ensure_ascii=False)};
  fetch(CONFIG.endpoint, {{ method: 'POST', body: fd, headers: {{ Accept: 'application/json' }} }})
    .then(r => {{ if (!r.ok) throw new Error(r.status); show(4); trackLead(); }})
    .catch(() => {{ btn.disabled = false; btn.textContent = {json.dumps(submit_label, ensure_ascii=False)}; document.getElementById('err1').textContent = {err_any}; }});
}});

/* optional call request from the thank-you screen, sent as its own submission */
const callBtn = document.getElementById('callme');
callBtn.addEventListener('click', () => {{
  const v = phoneValue();
  if (!v || !validPhone(v)) {{ document.getElementById('err2').textContent = {err_phone}; form.phone.focus(); return; }}
  document.getElementById('err2').textContent = '';
  const fd = new FormData(form);
  fd.set('phone', v);
  fd.set('source', form.source.value + ' · {s.get("tag", "call request")}');
  fd.set('consent_phone', 'yes');
  fd.set('consent_time', new Date().toISOString());
  fd.set('consent_text', 'Asked to be contacted about the pilot: entered a phone number and clicked "' + callBtn.textContent + '"');
  const label = callBtn.textContent;
  callBtn.disabled = true; callBtn.textContent = {json.dumps(s['sending'], ensure_ascii=False)};
  fetch(CONFIG.endpoint, {{ method: 'POST', body: fd, headers: {{ Accept: 'application/json' }} }})
    .then(r => {{ if (!r.ok) throw new Error(r.status); document.getElementById('callbox').innerHTML = {json.dumps('<b>' + s['call_done'] + '</b>', ensure_ascii=False)}; }})
    .catch(() => {{ callBtn.disabled = false; callBtn.textContent = label; document.getElementById('err2').textContent = {err_any}; }});
}});
form.addEventListener('keydown', e => {{
  if (e.key === 'Enter' && e.target.id === 'phone') {{ e.preventDefault(); callBtn.click(); }}
}});
"""
    t = t[:a] + new_js + "\n" + t[b:]

    i = t.index("</style>")
    t = t[:i] + CSS + t[i:]
    return t


if __name__ == "__main__":
    import sys
    for path, lang in zip(sys.argv[1::2], sys.argv[2::2]):
        src = open(path, encoding="utf-8").read()
        out = simplify(src, lang)
        open(path, "w", encoding="utf-8").write(out)
        print(("simplified " if out != src else "unchanged ") + path)

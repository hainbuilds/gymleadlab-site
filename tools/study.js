(function () {
  const bar = document.querySelector('.progress'), root = document.documentElement;
  function prog() { const h = root.scrollHeight - innerHeight; bar.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, scrollY / h) : 0) + ')'; }
  addEventListener('scroll', prog, { passive: true }); addEventListener('resize', prog); prog();
  if ('IntersectionObserver' in window) {
    root.classList.add('js');
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .25 });
    document.querySelectorAll('.viz').forEach((v) => io.observe(v));
  }
  const $ = (id) => document.getElementById(id);
  const eur = (n) => Math.round(n).toLocaleString('et-EE') + ' €';
  const num = (n) => n.toFixed(1).replace('.0', '').replace('.', ',');
  function calc() {
    const enq = +$('r_enq').value, show = +$('r_show').value / 100, join = +$('r_join').value / 100, price = +$('r_price').value, stay = +$('r_stay').value;
    $('v_enq').textContent = enq; $('v_show').textContent = Math.round(show * 100) + '%'; $('v_join').textContent = Math.round(join * 100) + '%';
    $('v_price').textContent = eur(price); $('v_stay').textContent = stay;
    const now = enq * show * join, target = enq * Math.max(show, .4) * Math.max(join, .7), missed = Math.max(0, target - now);
    $('o_members').textContent = missed < 10 ? num(missed) : Math.round(missed);
    $('o_label').textContent = missed === 0 ? 'Oled juba sihil. Tubli!' : 'uut liiget kuus';
    $('o_now').textContent = num(now); $('o_target').textContent = num(target); $('o_value').textContent = eur(missed * 12 * price * stay);
  }
  ['r_enq', 'r_show', 'r_join', 'r_price', 'r_stay'].forEach((id) => $(id).addEventListener('input', calc));
  calc();

  /* both forms: the thank-you part is shown only after the form service has accepted the entry */
  const okMail = (v) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim());
  const okSite = (v) => /^(https?:\/\/)?[^\s\/@]+\.[^\s\/@]{2,}(\/\S*)?$/i.test(v.trim()) || /^@[\w.]{2,}$/.test(v.trim());
  function wire(id, msgId, doneId, without) {
    const form = $(id), msg = $(msgId), btn = form.querySelector('button');
    const bad = (field, text) => { msg.textContent = text; field.setAttribute('aria-invalid', 'true'); field.focus(); };
    form.addEventListener('input', (e) => e.target.removeAttribute('aria-invalid'));
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      if (form.website && !okSite(form.website.value)) return bad(form.website, 'Lisa klubi kodulehe, Instagrami või Facebooki link.');
      if (!okMail(form.email.value)) return bad(form.email, 'Selline e-posti aadress ei tundu õige.');
      form.consent_time.value = new Date().toISOString();
      form.consent_text.value = form.consent_email && form.consent_email.checked ? 'Agreed to: email tips | Shown in Estonian: ' + form.consent_email.parentNode.textContent.trim() : without;
      btn.disabled = true; msg.textContent = 'Saadan…';
      fetch('https://formspree.io/f/xljbynza', { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
        .then((r) => { if (!r.ok) throw new Error(r.status); form.hidden = true; $(doneId).hidden = false; $(doneId).focus(); })
        .catch(() => { btn.disabled = false; msg.textContent = 'Midagi läks viltu. Proovi uuesti või kirjuta hain.sarg@gmail.com.'; });
    });
  }
  wire('review', 'r_msg', 'r_done', 'Club review only, no marketing consent');
  wire('guide', 'g_msg', 'g_done', 'Guide only, no marketing consent');
})();

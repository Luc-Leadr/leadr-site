document.addEventListener('DOMContentLoaded', function () {
  var L = (document.documentElement.lang || 'fr').slice(0, 2);
  var M = {
    fr: { req: 'Merci de compléter les champs obligatoires et de cocher la case de consentement.', wip: 'Le formulaire est en cours d\'activation. Écrivez-nous directement à ', sending: 'Envoi en cours', ok: 'Merci. Votre demande est bien arrivée, nous revenons vers vous très vite.', ko: 'L\'envoi n\'a pas abouti. Écrivez-nous directement à ', btn: 'Envoyer ma demande', sim: 'Simulation\u00a0: aucun email n\'est parti.' },
    de: { req: 'Bitte füllen Sie die Pflichtfelder aus und bestätigen Sie die Einwilligung.', wip: 'Das Formular wird gerade aktiviert. Schreiben Sie uns direkt an ', sending: 'Wird gesendet', ok: 'Vielen Dank. Ihre Anfrage ist bei uns eingegangen, wir melden uns rasch.', ko: 'Das Senden hat nicht geklappt. Schreiben Sie uns direkt an ', btn: 'Anfrage senden', sim: 'Simulation: Es wurde keine E-Mail gesendet.' },
    en: { req: 'Please complete the required fields and tick the consent box.', wip: 'The form is being activated. Please write to us directly at ', sending: 'Sending', ok: 'Thank you. Your request has arrived, we will get back to you shortly.', ko: 'Sending failed. Please write to us directly at ', btn: 'Send my request', sim: 'Simulation: no email was sent.' }
  }[L] || {};
  var mail = '<a href="mailto:lrohmer@leadr.ch">lrohmer@leadr.ch</a>.';
  var bar = document.querySelector('.mbar');
  if (bar && !document.querySelector('.form')) {
    var onS = function () { var on = window.scrollY > 640; bar.classList.toggle('show', on); bar.setAttribute('aria-hidden', on ? 'false' : 'true'); bar.querySelectorAll('a').forEach(function (a) { a.tabIndex = on ? 0 : -1; }); };
    window.addEventListener('scroll', onS, { passive: true }); onS();
  }
  var t = document.querySelector('.nav-toggle'), n = document.getElementById('nav');
  if (t && n) t.addEventListener('click', function () {
    var o = n.classList.toggle('open'); t.setAttribute('aria-expanded', o ? 'true' : 'false');
  });
  var dd = document.querySelector('.has-dd'), db = dd && dd.querySelector('.dd-btn');
  if (dd && db) {
    var close = function () { dd.classList.remove('open'); db.setAttribute('aria-expanded', 'false'); };
    db.addEventListener('click', function (ev) { ev.stopPropagation(); var o = dd.classList.toggle('open'); db.setAttribute('aria-expanded', o ? 'true' : 'false'); });
    document.addEventListener('click', function (ev) { if (!dd.contains(ev.target)) close(); });
    document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') { close(); db.blur(); } });
  }
  var f = document.querySelector('.form');
  if (!f) return;
  // Form.taxi : connexion PRODUCTION sur le site public, connexion TEST ailleurs et seulement avec ?envoi=reel. Sinon, simulation.
  var live = /^(www\.)?leadr\.ch$/.test(location.hostname), real = !live && /[?&]envoi=reel(&|$)/.test(location.search);
  var url = live ? 'https://form.taxi/s/7pn3vdp2' : 'https://form.taxi/s/gjvxvgdb';
  f.querySelector('button[type=submit]').disabled = false;
  f.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var msg = f.querySelector('.form-msg');
    msg.className = 'form-msg'; msg.textContent = '';
    if (!f.checkValidity()) { msg.classList.add('err'); msg.textContent = M.req; f.reportValidity(); return; }
    if (f.elements._gotcha.value) { msg.classList.add('err'); msg.innerHTML = M.ko + mail; return; }   // piège à robots
    if (!live && !real) { f.reset(); msg.textContent = M.sim; return; }
    var b = f.querySelector('button[type=submit]'), d = new FormData(f); b.disabled = true; b.textContent = M.sending;
    d.set('_subject', (live ? '[LEADR WEB]' : '[LEADR WEB TEST]') + ' Nouvelle demande entrante'); d.set('_replyto', d.get('email'));
    fetch(url, { method: 'POST', body: d, headers: { 'Accept': 'application/json' } })
      .then(function (r) { if (r.status !== 200) throw 0; return r.json(); }).then(function (x) { if (!x || (String(x.success) !== 'true' && x.success !== 1)) throw 0; f.reset(); msg.textContent = M.ok; })
      .catch(function () { msg.classList.add('err'); msg.innerHTML = M.ko + mail; })
      .finally(function () { b.disabled = false; b.textContent = M.btn; });
  });
});

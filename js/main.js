document.addEventListener('DOMContentLoaded', function () {
  var L = (document.documentElement.lang || 'fr').slice(0, 2);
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
  contactForm(document.querySelector('.form'), L);
});

/* Formulaires de contact et de prédiagnostic (v2.44). Contrat des champs : document « Formulaire leadr.ch et protocole de test ».
   Code public : ne jamais y placer de clé, de secret ni d'adresse d'un système interne. */
function contactForm(f, L) {
  if (!f) return;
  var EMAIL = 'lrohmer@leadr.ch', TIMEOUT = 20000, ENDPOINT = 'https://formsubmit.co/ajax/' + EMAIL;   // absente du HTML : aucun envoi possible sans ce script
  var M = {
    fr: { missing: 'Il manque\u00a0: ', bad: 'L\'adresse email semble incorrecte. Vérifiez-la, puis renvoyez votre demande.', consent: 'votre accord sur l\'utilisation des informations',
      sending: 'Envoi en cours', okT: 'Merci, votre demande est envoyée.', okP: 'Nous la lisons, puis nous revenons vers vous.', ref: 'Référence de votre demande\u00a0: ', book: 'Choisir un créneau', again: 'Envoyer une autre demande',
      off: 'Vous semblez hors connexion. Vérifiez votre accès à internet, puis réessayez.', slow: 'La confirmation tarde à arriver. Votre demande est peut-être déjà partie. Vous pouvez réessayer, nous repérons les doublons.', ko: 'Votre demande n\'a pas pu être envoyée. Réessayez dans un instant.',
      kept: 'Vos informations restent dans le formulaire. Vous pouvez aussi nous écrire à ', simT: 'Simulation\u00a0: aucun email n\'est parti.', simP: 'Voici ce que Leadr recevrait depuis www.leadr.ch.' },
    de: { missing: 'Es fehlt noch: ', bad: 'Die E-Mail-Adresse scheint nicht zu stimmen. Bitte prüfen Sie sie und senden Sie Ihre Anfrage erneut.', consent: 'Ihre Einwilligung zur Verwendung der Angaben',
      sending: 'Wird gesendet', okT: 'Vielen Dank, Ihre Anfrage ist gesendet.', okP: 'Wir lesen sie und melden uns dann bei Ihnen.', ref: 'Referenz Ihrer Anfrage: ', book: 'Termin wählen', again: 'Weitere Anfrage senden',
      off: 'Sie scheinen offline zu sein. Bitte prüfen Sie Ihre Internetverbindung und versuchen Sie es erneut.', slow: 'Die Bestätigung lässt auf sich warten. Ihre Anfrage ist vielleicht schon unterwegs. Sie können es erneut versuchen, doppelte Anfragen erkennen wir.', ko: 'Ihre Anfrage konnte nicht gesendet werden. Bitte versuchen Sie es gleich noch einmal.',
      kept: 'Ihre Angaben bleiben im Formular erhalten. Sie können uns auch schreiben: ', simT: 'Simulation: Es wurde keine E-Mail gesendet.', simP: 'Das würde Leadr von www.leadr.ch erhalten.' },
    en: { missing: 'Still missing: ', bad: 'The email address looks incorrect. Please check it and send your request again.', consent: 'your agreement on how the information is used',
      sending: 'Sending', okT: 'Thank you, your request has been sent.', okP: 'We will read it and get back to you.', ref: 'Your request reference: ', book: 'Choose a time', again: 'Send another request',
      off: 'You appear to be offline. Please check your internet connection and try again.', slow: 'The confirmation is taking a while. Your request may already have been sent. You can try again, we spot duplicates.', ko: 'Your request could not be sent. Please try again in a moment.',
      kept: 'Your details are still in the form. You can also write to us at ', simT: 'Simulation: no email was sent.', simP: 'This is what Leadr would receive from www.leadr.ch.' }
  };
  M = M[L] || M.fr;
  var live = /^(www\.)?leadr\.ch$/.test(location.hostname);                    // site public
  var realTest = !live && /[?&]envoi=reel(&|$)/.test(location.search);         // vrai envoi depuis une adresse de test, à demander exprès
  var box = f.querySelector('.form-msg'), btn = f.querySelector('button[type=submit]'), label = btn.textContent;
  var ref = '', tries = 0, busy = false;
  f.noValidate = true; btn.disabled = false;                                   // le bouton est inactif dans le HTML

  function el(tag, text, cls) { var e = document.createElement(tag); if (text) e.textContent = text; if (cls) e.className = cls; return e; }
  function show(cls, nodes) { box.className = 'form-msg ' + cls; box.textContent = ''; nodes.forEach(function (n) { box.appendChild(n); }); if (nodes.length) box.focus({ preventScroll: cls === 'ok' }); }
  function newRef() {                                                          // LW-AAAAMMJJ-XXXXXX, sans caractères ambigus
    var abc = '23456789ABCDEFGHJKMNPQRSTVWXYZ', out = '', n = new Uint32Array(6); crypto.getRandomValues(n);
    n.forEach(function (x) { out += abc[x % abc.length]; });
    return 'LW-' + new Date().toISOString().slice(0, 10).replace(/-/g, '') + '-' + out;
  }
  function print(s) {                                                          // empreinte courte, indice de doublon et non preuve : même email, même entreprise, même message
    s = s.toLowerCase().replace(/\s+/g, ' ').trim(); var a = 0xdeadbeef, b = 0x41c6ce57;
    for (var i = 0; i < s.length; i++) { var c = s.charCodeAt(i); a = Math.imul(a ^ c, 2654435761); b = Math.imul(b ^ c, 1597334677); }
    a = Math.imul(a ^ (a >>> 16), 2246822507) ^ Math.imul(b ^ (b >>> 13), 3266489909); b = Math.imul(b ^ (b >>> 16), 2246822507) ^ Math.imul(a ^ (a >>> 13), 3266489909);
    return ('0000000' + (b >>> 0).toString(16)).slice(-8) + ('0000000' + (a >>> 0).toString(16)).slice(-8);
  }
  function origin() {                                                          // chemin seul : jamais les paramètres de l'adresse
    try { var u = new URL(document.referrer); if (u.origin === location.origin) return u.pathname; } catch (e) { /* pas de page précédente */ }
    return 'accès direct ou externe';
  }
  function name(i) {
    if (i.type === 'checkbox') return M.consent;
    if (i.type === 'radio') return i.closest('fieldset').querySelector('legend').textContent;
    var c = i.closest('label').cloneNode(true); c.querySelectorAll('.opt,input,textarea,select').forEach(function (x) { x.remove(); }); return c.textContent.trim();
  }
  function payload() {
    var d = new FormData(f), v = function (n) { return String(d.get(n) || '').trim(); }, p = [];
    var add = function (k, x) { if (x) p.push([k, x]); };
    var prod = live ? 'production' : 'test';
    add('_subject', (live ? '[LEADR WEB]' : '[LEADR WEB TEST]') + ' ' + v('_subject') + ' ' + ref);
    ['_template', '_captcha'].forEach(function (k) { add(k, v(k)); });
    p.push(['_honey', String(d.get('_honey') || '')]);
    add('reference', ref); add('date_soumission', new Date().toISOString().replace(/\.\d+Z$/, 'Z')); add('langue', v('langue'));
    add('type_demande', v('type_demande')); add('page_formulaire', location.pathname); add('page_origine', origin());
    ['nom', 'entreprise', 'email', 'fonction', 'telephone', 'pays', 'taille', 'marche_vise', 'nature_projet', 'message', 'consentement'].forEach(function (k) { add(k, v(k)); });
    var pd = [];                                                               // prédiagnostic : réponses jointes, absentes du formulaire de contact
    f.querySelectorAll('[name^="pd_"]').forEach(function (i) { add(i.name, i.value); pd.push(i.value); });
    add('empreinte', print(v('email') + '|' + v('entreprise') + '|' + v('message') + (pd.length ? '|' + pd.join('|') : ''))); add('tentative', String(tries)); add('environnement', prod); add('format', v('format'));
    return p;
  }
  function done(p) {
    var ok = p ? M.simT : M.okT, n = [el('strong', ok, 'form-ok-t'), el('p', p ? M.simP : M.okP)], r = el('p', M.ref); r.appendChild(el('strong', ref)); n.push(r);
    if (p) { var t = el('dl', '', 'form-sim'); p.forEach(function (x) { if (x[0] === '_subject' || x[0].charAt(0) !== '_') { t.appendChild(el('dt', x[0])); t.appendChild(el('dd', x[1])); } }); n.push(t); }
    var act = el('div', '', 'actions'), cal = document.querySelector('.choice-main a');
    if (cal) { var c = el('a', M.book, 'btn btn-red'); c.href = cal.href; c.target = '_blank'; c.rel = 'noopener'; act.appendChild(c); }
    var again = el('button', M.again, 'btn btn-line'); again.type = 'button'; var shown = Date.now();
    again.addEventListener('click', function () { if (Date.now() - shown < 600) return;   // second clic d'un double clic sur Envoyer
      f.classList.remove('is-sent'); show('', []); f.elements.nom.focus(); });
    act.appendChild(again); n.push(act);
    f.reset(); f.classList.add('is-sent'); show('ok', n); box.scrollIntoView({ block: 'start', behavior: 'instant' }); ref = ''; tries = 0;
  }
  function fail(text) {
    var k = el('p', M.kept), a = el('a', EMAIL); a.href = 'mailto:' + EMAIL; k.appendChild(a); k.appendChild(document.createTextNode('.'));
    var r = el('p', M.ref); r.appendChild(el('strong', ref)); show('err', [el('p', text), k, r]);
  }
  f.addEventListener('input', function (ev) { if (ev.target.name) f.querySelectorAll('[name="' + ev.target.name + '"]').forEach(function (x) { x.removeAttribute('aria-invalid'); }); });
  f.addEventListener('submit', function (ev) {
    ev.preventDefault();
    if (busy) return;                                                          // double clic
    ['nom', 'entreprise', 'message'].forEach(function (k) { if (!f.elements[k].value.trim()) f.elements[k].value = ''; });
    var bad = [].filter.call(f.elements, function (i) { return i.willValidate && !i.checkValidity(); });
    if (bad.length) {
      var names = []; bad.forEach(function (i) { i.setAttribute('aria-invalid', 'true'); if (!i.validity.typeMismatch) { var t = name(i); if (names.indexOf(t) < 0) names.push(t); } });
      show('err', [el('p', names.length ? M.missing + names.join(', ') + '.' : M.bad)]); bad[0].focus(); return;
    }
    if (f.elements._honey.value) { ref = ref || newRef(); fail(M.ko); return; }   // piège à robots : FormSubmit ignorerait l'envoi sans prévenir
    ref = ref || newRef(); tries++;                                            // un nouvel essai garde la même référence
    var p = payload();
    if (!live && !realTest) { done(p); return; }
    if (navigator.onLine === false) { fail(M.off); return; }
    busy = true; btn.disabled = true; btn.textContent = M.sending; show('', []);
    var body = new FormData(); p.forEach(function (x) { body.append(x[0], x[1]); });
    var ctl = new AbortController(), timer = setTimeout(function () { ctl.abort(); }, TIMEOUT);
    fetch(ENDPOINT, { method: 'POST', body: body, headers: { 'Accept': 'application/json' }, signal: ctl.signal })
      .then(function (r) { if (!r.ok) throw new Error('http'); return r.json(); })
      .then(function (d) { if (!d || String(d.success) !== 'true') throw new Error('refus'); done(); })
      .catch(function (e) { fail(e.name === 'AbortError' ? M.slow : M.ko); })
      .finally(function () { clearTimeout(timer); busy = false; btn.disabled = false; btn.textContent = label; });
  });
}

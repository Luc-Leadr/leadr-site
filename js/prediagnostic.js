/* Prédiagnostic international (v2.43). Questions, points et arguments : _source/v243.py, lus dans #pd-data.
   Tout se passe dans le navigateur. L'envoi volontaire est géré par contactForm (main.js). */
document.addEventListener('DOMContentLoaded', function () {
  var data = document.getElementById('pd-data'), quiz = document.querySelector('.pd-quiz');
  if (!data || !quiz) return;
  var D = JSON.parse(data.textContent), $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var steps = $$('.pd-step', quiz), res = $('.pd-res'), after = $('.pd-after'), send = $('.pd-form'), open = $('.pd-open'), err = $('.pd-err'), next = $('.pd-next'), form = $('.pd-form .form');
  var at = 0, T = steps.length;
  quiz.classList.add('on');

  function picks(n) { return $$('input:checked', steps[n]).filter(function (i) { return !i.closest('.pd-o').hidden; }); }
  function code(id) { var n = D.q.map(function (q) { return q.id; }).indexOf(id); return picks(n).map(function (i) { return i.value; }); }
  function filter() {                                              // le marché de départ n'est pas proposé comme marché cible
    var from = code('pd_pays_origine')[0];
    $$('[data-hide]', quiz).forEach(function (i) { var h = i.dataset.hide.split(' ').indexOf(from) >= 0; i.closest('.pd-o').hidden = h; if (h) i.checked = false; });
  }
  function show(n, focus, push) {
    at = n; err.textContent = ''; var end = n >= T;
    quiz.hidden = end; res.hidden = !end; after.hidden = !end;
    if (push) try { history.pushState({ pd: n }, ''); } catch (e) { /* aperçu sans historique */ }
    if (end) { result(); if (focus) { $('.pd-name').focus({ preventScroll: true }); $('#questionnaire').scrollIntoView({ behavior: 'instant' }); } return; }
    steps.forEach(function (s, i) { s.hidden = i !== n; });
    $('.pd-count').textContent = D.ui.step.replace('{n}', n + 1).replace('{t}', T);
    $('.pd-bar i').style.width = ((n + 1) / T * 100) + '%';
    $('.pd-back').hidden = n === 0; next.textContent = n === T - 1 ? D.ui.end : D.ui.next;
    if (focus) { $('legend', steps[n]).focus({ preventScroll: true }); if (quiz.getBoundingClientRect().top < 96) $('#questionnaire').scrollIntoView({ behavior: 'instant' }); }
  }
  function go() {
    if (!picks(at).length) { err.textContent = D.q[at].max > 1 ? D.ui.many : D.ui.one; return; }
    if (at === 0) filter();
    show(at + 1, true, true);
  }
  quiz.addEventListener('submit', function (e) { e.preventDefault(); go(); });
  quiz.addEventListener('change', function (e) {
    var i = e.target, max = D.q[at].max; err.textContent = '';
    if (max === 1 || !i.checked) return;
    if (i.value === 'b0') $$('input:checked', steps[at]).forEach(function (x) { if (x !== i) x.checked = false; });
    else { var none = $('input[value=b0]', steps[at]); if (none) none.checked = false; }
    if (picks(at).length > max) { i.checked = false; err.textContent = D.ui.max.replace('{m}', max); }
  });
  // choix unique au doigt ou à la souris : passage direct à la suite. Au clavier, le bouton Continuer reste nécessaire.
  $$('.pd-o', quiz).forEach(function (l) {
    l.addEventListener('click', function (e) { if (e.target.tagName === 'INPUT' || !e.detail || D.q[at].max > 1) return; var n = at; setTimeout(function () { if (at === n && picks(n).length) go(); }, 220); });
  });
  $('.pd-back').addEventListener('click', function () { show(at - 1, true, true); });
  $('.pd-edit').addEventListener('click', function () { fresh(); show(0, true, true); });
  $('.pd-reset').addEventListener('click', function () { quiz.reset(); filter(); form.reset(); fresh(); send.hidden = true; open.setAttribute('aria-expanded', 'false'); show(0, true, true); });
  window.addEventListener('popstate', function (e) {
    var n = e.state && typeof e.state.pd === 'number' ? e.state.pd : 0, k = 0;
    while (k < n && picks(k).length) k++;                          // jamais au-delà de la première question sans réponse
    show(k, true, false);
  });

  function score() {
    var s = { D: 0, A: 0, C: 0, R: 0, I: 0 }, why = [];
    D.q.forEach(function (q) { code(q.id).forEach(function (k) { var o = q.o[k]; Object.keys(o.w).forEach(function (a) { s[a] += o.w[a]; if (o.r[a]) why.push({ a: a, p: o.w[a], t: o.r[a] }); }); }); });
    // une structure locale n'est proposée en premier que si des clients, un partenaire ou une filiale existent déjà
    if (['p0', 'p1'].indexOf(code('pd_presence_locale')[0]) >= 0 && code('pd_experience')[0] !== 'e3') s.I = Math.min(s.I, Math.max(s.D, s.A, s.C, s.R) - 1);
    var rank = ['D', 'A', 'C', 'R', 'I'].sort(function (x, y) { return s[y] - s[x]; });    // égalité : l'ordre du tableau, le plus prudent d'abord
    return { rank: rank, s: s, why: why };
  }
  function dir() {
    var f = code('pd_pays_origine')[0], t = code('pd_marche_cible')[0], ch = ['t_ro', 't_al', 't_ch'].indexOf(t) >= 0, swiss = f === 'ro' || f === 'al';
    if (ch && f === 'fr') return ['ch', 'France vers Suisse'];
    if (ch && swiss) return ['reg', 'Entre régions suisses'];
    if (ch) return ['ch', 'Autre pays vers Suisse'];
    if (t === 't_fr') return ['fr', swiss ? 'Suisse vers France' : 'À définir'];
    return ['nd', 'À définir'];
  }
  function list(ul, items) { ul.textContent = ''; items.forEach(function (t) { var li = document.createElement('li'); li.textContent = t; ul.appendChild(li); }); }
  function fill() {                                                // champs transmis, toujours recalculés à partir des réponses en cours
    var r = score(), a = r.rank[0];
    D.q.forEach(function (q, n) { form.elements[q.id].value = picks(n).map(function (i) { return i.dataset.v; }).join(' | '); });
    form.elements.marche_vise.value = dir()[1];
    form.elements.nature_projet.value = { D: 'Développement commercial', C: 'Développement commercial', R: 'Recherche de distributeur', A: 'Marketing externalisé', I: 'Implantation ou relocalisation' }[a];
    form.elements.pd_orientation.value = D.app[a].val; form.elements.pd_orientation_2.value = D.app[r.rank[1]].val;
  }
  function fresh() { form.classList.remove('is-sent'); var m = $('.form-msg[role]', form); m.className = 'form-msg'; m.textContent = ''; }   // efface la confirmation précédente
  // à chaque envoi, avant main.js : réponses complètes et recalculées, sinon retour à la question manquante
  document.addEventListener('submit', function (e) {
    if (e.target !== form) return;
    for (var k = 0; k < T; k++) if (!picks(k).length) { e.preventDefault(); e.stopPropagation(); show(k, true, true); err.textContent = D.q[k].max > 1 ? D.ui.many : D.ui.one; return; }
    fill();
  }, true);
  function result() {
    var r = score(), a = r.rank[0], b = r.rank[1], A = D.app[a], B = D.app[b], d = dir();
    $('.pd-name').textContent = A.name; $('.pd-desc').textContent = A.desc; $('.pd-first').textContent = A.step;
    $('.pd-link').textContent = A.link; $('.pd-link').href = A.to[d[0]];
    $('.pd-name2').textContent = B.name; $('.pd-desc2').textContent = B.desc; $('.pd-link2').textContent = B.link; $('.pd-link2').href = B.to[d[0]];
    var why = r.why.filter(function (w) { return w.a === a; }).sort(function (x, y) { return y.p - x.p; }).map(function (w) { return w.t; });
    var close = r.s[a] - r.s[b] <= 1 ? [D.ui.close.replace('{a}', A.name).replace('{b}', B.name)] : [];
    list($('.pd-why'), why.slice(0, close.length ? 2 : 3).concat(close));
    var warn = D.warn.filter(function (w) { return Object.keys(w.c).every(function (q) { return code(q).some(function (k) { return w.c[q].indexOf(k) >= 0; }); }); }).slice(0, 2).map(function (w) { return w.t; });
    list($('.pd-warn'), warn.concat(D.base));
    var dl = $('.pd-recap dl'); dl.textContent = '';
    D.q.forEach(function (q, n) {
      var x = document.createElement('dt'), y = document.createElement('dd'); x.textContent = q.short;
      y.textContent = code(q.id).map(function (k) { return q.o[k].lab; }).join(', '); dl.appendChild(x); dl.appendChild(y);
    });
    fill();
  }
  open.addEventListener('click', function () { send.hidden = false; open.setAttribute('aria-expanded', 'true'); send.scrollIntoView({ block: 'start' }); form.elements.nom.focus({ preventScroll: true }); });

  // arrivée depuis l'accueil avec un pays déjà choisi
  var start = location.hash ? document.getElementById(location.hash.slice(1)) : null;
  try { history.replaceState({ pd: 0 }, ''); } catch (e) { /* aperçu sans historique */ }
  if (start && start.name === 'q1') { start.checked = true; filter(); show(1, false, true); $('#questionnaire').scrollIntoView({ behavior: 'instant' }); } else show(0, false, false);
});

# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.40 (31 déc. 2026)
# Chargé à la fin de build.py, après v239.py (exec).
# 1. Accueil : nouveau texte d'introduction, deux boutons (rendez-vous ou projet par écrit).
# 2. Accueil : tableau « Ce qui nous distingue » (apporteur d'affaires, cabinet de conseil, prospection de masse, Leadr).
# 3. Appels finaux de toutes les pages : second bouton vers le formulaire.
# 4. Contact : choix entre rendez-vous et formulaire, formulaire simplifié (cinq champs, consentement, précisions facultatives).
# 5. Cas clients : formulations limitées à ce qui est établi, règle de lecture affichée.

TODAY = '2026-12-31'

_head_v239 = head
def head(title, desc, slug):
    return _head_v239(title, desc, slug).replace('?v=2.39', '?v=2.40')

def _sub(slug, old, new):
    """Remplace un passage dans une page, en vérifiant qu'il existe une seule fois."""
    b = PAGES[slug]['body']
    hits = [k for k, x in enumerate(b) if old in x]
    assert len(hits) == 1 and b[hits[0]].count(old) == 1, (slug, len(hits), old[:80])
    b[hits[0]] = b[hits[0]].replace(old, new)

FORM_LABEL = {'fr': 'Présenter mon projet', 'de': 'Projekt beschreiben', 'en': 'Tell us about your project'}
N(FORM_LABEL['fr'], FORM_LABEL['de'], FORM_LABEL['en'])

# ---------------------------------------------------------------- 1. ouverture de l'accueil
_sub('index.html',
     'Leadr est votre antenne sur le marché visé. Nous vous renseignons, nous vous aidons à adapter votre offre aux règles locales et nous vous présentons aux bonnes personnes.',
     N("Leadr devient votre équipe de développement commercial sur le marché visé. Nous validons votre potentiel, identifions les décideurs et développons vos opportunités sur le terrain, sans que vous ayez à recruter localement.",
       'Leadr wird Ihr Vertriebsteam im Zielmarkt. Wir prüfen Ihr Marktpotenzial, ermitteln die richtigen Entscheidungsträger und bauen Ihr Geschäft vor Ort auf, ohne dass Sie dort eigenes Personal einstellen müssen.',
       'Leadr becomes your business development team in the target market. We assess your potential, identify the decision-makers and build your business on the ground, without you having to hire locally.'))
_sub('index.html', '<a class="btn btn-line btn-lg" href="#exemples">Voir des exemples</a></div>',
     '<a class="btn btn-line btn-lg" href="contact.html#formulaire">' + FORM_LABEL['fr'] + '</a></div>')
_sub('index.html', '<p class="micro">Appel de prise de contact sans engagement, réservé en deux clics.</p>',
     '<p class="micro">' + N('Un appel sans engagement, réservé en deux clics, ou quelques lignes par écrit : à vous de choisir.',
                             'Ein unverbindliches Gespräch, mit zwei Klicks gebucht, oder ein paar Zeilen schriftlich: Sie haben die Wahl.',
                             'A no-obligation call, booked in two clicks, or a few lines in writing: the choice is yours.')
     + '</p>\n    <p class="hero-ex"><a href="#exemples">Voir des exemples</a></p>')

# ---------------------------------------------------------------- 2. ce qui nous distingue
_CMP_COLS = [
    N("Apporteur d'affaires", 'Geschäftsvermittler', 'Business introducer'),
    N('Cabinet de conseil traditionnel', 'Klassische Unternehmensberatung', 'Traditional consultancy'),
    N('Agence de prospection de masse', 'Agentur für Massenakquise', 'Mass prospecting agency'),
    'Leadr']
_CMP_ROWS = [
    (N('Ce que vous recevez', 'Was Sie erhalten', 'What you receive'),
     N('Un contact.', 'Einen Kontakt.', 'A contact.'),
     N('Une étude et des recommandations.', 'Eine Studie und Empfehlungen.', 'A study and recommendations.'),
     N("Un volume d'appels et de messages.", 'Eine grosse Zahl an Anrufen und Nachrichten.', 'A volume of calls and messages.'),
     N('Une équipe de développement commercial sur le marché visé.', 'Ein Vertriebsteam im Zielmarkt.', 'A business development team in the target market.')),
    (N('Avant le premier contact', 'Vor dem ersten Kontakt', 'Before the first contact'),
     N('Votre offre est présentée telle quelle.', 'Ihr Angebot wird unverändert vorgestellt.', 'Your offer is presented as it stands.'),
     N('Le marché est analysé en détail.', 'Der Markt wird eingehend analysiert.', 'The market is analysed in detail.'),
     N('Un fichier et un script sont préparés.', 'Adressliste und Gesprächsleitfaden werden erstellt.', 'A contact list and a script are prepared.'),
     N('Les règles et les usages sont vérifiés, votre offre est adaptée.', 'Vorschriften und Gepflogenheiten werden geprüft, Ihr Angebot wird angepasst.', 'Rules and business practices are checked, and your offer is adapted.')),
    (N("L'accès aux décideurs", 'Zugang zu Entscheidungsträgern', 'Access to decision-makers'),
     N("Selon son carnet d'adresses.", 'Je nach persönlichem Netzwerk.', 'Depends on their address book.'),
     N('Rarement compris dans la mission.', 'Selten Teil des Mandats.', 'Rarely part of the assignment.'),
     N('En grand nombre, avec un message standard.', 'In grosser Zahl, mit einer Standardnachricht.', 'In large numbers, with a standard message.'),
     N('Quelques décideurs bien choisis, une approche préparée pour chacun.', 'Wenige, gut ausgewählte Personen, jede Ansprache einzeln vorbereitet.', 'A few well-chosen people, with an approach prepared for each.')),
    (N('Après le premier contact', 'Nach dem ersten Kontakt', 'After the first contact'),
     N('La suite vous revient.', 'Alles Weitere liegt bei Ihnen.', 'The rest is up to you.'),
     N('La mise en œuvre vous revient.', 'Die Umsetzung liegt bei Ihnen.', 'Implementation is up to you.'),
     N("Le suivi s'arrête souvent au rendez-vous obtenu.", 'Die Begleitung endet oft mit dem vereinbarten Termin.', 'Support often ends once the meeting is booked.'),
     N("Le même interlocuteur suit votre dossier jusqu'à vos premiers clients.", 'Dieselbe Ansprechperson begleitet Ihr Projekt bis zu Ihren ersten Kunden.', 'The same contact follows your project through to your first clients.')),
]
def _cmp():
    us = lambda c: ' class="cmp-us"' if c == 'Leadr' else ''
    th = ''.join(f'<th scope="col"{us(c)}>{c}</th>' for c in _CMP_COLS)
    trs = ''
    for r in _CMP_ROWS:
        tds = ''.join(f'<td{us(c)}><span class="cmp-l" aria-hidden="true">{c}</span><span>{v}</span></td>'
                      for c, v in zip(_CMP_COLS, r[1:]))
        trs += f'<tr><th scope="row">{r[0]}</th>{tds}</tr>'
    return ('<section class="sec sec-white" id="difference"><div class="wrap">\n  <p class="kicker">'
            + N('Ce qui nous distingue', 'Was uns unterscheidet', 'What sets us apart') + '</p><h2 class="w-narrow">'
            + N("Un partenaire opérationnel, de l'analyse au terrain.", 'Ein operativer Partner, von der Analyse bis zur Umsetzung vor Ort.', 'A hands-on partner, from analysis to work on the ground.')
            + '</h2>\n  <p class="intro">'
            + N("Chacun de ces métiers répond à un besoin. Leadr réunit l'analyse, la préparation et l'action commerciale sur place.",
                'Jeder dieser Anbieter deckt einen Bedarf ab. Leadr vereint Analyse, Vorbereitung und Vertriebsarbeit vor Ort.',
                'Each of these providers meets a need. Leadr brings together analysis, preparation and sales work on the ground.')
            + f'</p>\n  <table class="cmp"><thead><tr><td></td>{th}</tr></thead><tbody>{trs}</tbody></table>\n  <p class="micro">'
            + N("Comparaison des pratiques les plus courantes, qui varient d'un prestataire à l'autre.",
                'Vergleich der gängigsten Arbeitsweisen, die je nach Anbieter variieren.',
                'A comparison of the most common practices, which vary from one provider to another.')
            + '</p>\n</div></section>')
_b = PAGES['index.html']['body']
_i = next(k for k, x in enumerate(_b) if 'sec-alps' in x)
_b.insert(_i + 1, _cmp())

# ---------------------------------------------------------------- 3. second bouton dans tous les appels finaux
_CTA_RE = re.compile(r'(<div class="cta-act"><a class="btn btn-red btn-lg"[^>]*>[^<]*</a>)')
_finish_v239 = finish
def finish(doc, slug, lg):
    d = _finish_v239(doc, slug, lg)
    href, extra = rel('contact.html', lg, '#formulaire')
    return _CTA_RE.sub(lambda m: m.group(1) + f'<a class="btn btn-line btn-lg btn-form" href="{href}"{extra}>{FORM_LABEL[lg]}</a>', d)

# ce bouton commun ne change pas la date des pages dans le sitemap
_main_hash_v239 = _main_hash
def _main_hash(doc):
    return _main_hash_v239(re.sub(r'<a class="btn btn-line btn-lg btn-form"[^>]*>[^<]*</a>', '', doc))

# ---------------------------------------------------------------- 4. contact
_b = PAGES['contact.html']['body']
assert 'Vous préférez écrire ? Le formulaire est juste en dessous.' in _b[0]
_b[0] = ('<section class="hero hero-sm"><div class="wrap">\n  <div class="hero-txt"><p class="kicker">Contact</p><h1>Prenons rendez-vous.</h1><p class="lead">'
         + N('Deux façons de commencer : parlons de vive voix, ou présentez votre projet par écrit.',
             'Zwei Wege für den Einstieg: Sprechen wir miteinander, oder beschreiben Sie Ihr Projekt schriftlich.',
             'Two ways to start: talk to us, or tell us about your project in writing.')
         + '</p></div>\n  <div class="choice"><div class="choice-c choice-main"><h2>'
         + N('Prendre rendez-vous en ligne', 'Termin online buchen', 'Book a call online') + '</h2><p>'
         + N("Choisissez un créneau dans l'agenda de Luc Rohmer, CEO de Leadr, pour un premier appel sans engagement.",
             'Wählen Sie einen Termin im Kalender von Luc Rohmer, CEO von Leadr, für ein erstes unverbindliches Gespräch.',
             'Choose a time in the calendar of Luc Rohmer, CEO of Leadr, for a first no-obligation call.')
         + f'</p><a class="btn btn-red btn-lg" href="{BOOK}" target="_blank" rel="noopener">Choisir un créneau</a></div>'
         + '<div class="choice-c"><h2>' + N('Présenter votre projet par écrit', 'Ihr Projekt schriftlich beschreiben', 'Describe your project in writing') + '</h2><p>'
         + N('Décrivez votre projet en quelques lignes. Nous le lisons, puis nous revenons vers vous pour en parler.',
             'Beschreiben Sie Ihr Projekt in ein paar Zeilen. Wir lesen Ihre Nachricht und melden uns dann bei Ihnen.',
             'Describe your project in a few lines. We read your message, then get back to you to discuss it.')
         + '</p><a class="btn btn-line btn-lg" href="#formulaire">' + N('Remplir le formulaire', 'Formular ausfüllen', 'Fill in the form') + '</a></div></div>\n</div></section>')

_i = next(k for k, x in enumerate(_b) if '<form class="form"' in x)
_f = _b[_i]
_s0 = _f.index('<div class="f2"><label>Nom et prénom')
_s1 = _f.index('<fieldset>'); _s2 = _f.index('</fieldset>') + len('</fieldset>')
_s3 = _f.index('<label><span>Votre message'); _s4 = _f.index('<label class="consent">')
_opt = _f[_s0:_s1] + _f[_s2:_s3]
def _field(name):
    m = re.search(r'<label>(?:(?!</label>).)*name="' + name + r'".*?</label>', _opt, flags=re.S)
    assert m, name
    return m.group(0)
_req_ = {n: _field(n) for n in ('nom', 'entreprise', 'email')}
_fac = {n: _field(n).replace(' required', '') for n in ('fonction', 'telephone', 'pays', 'taille')}
_fac['telephone'] = _fac['telephone'].replace('<span>Téléphone <span class="opt">(facultatif)</span></span>', N('Téléphone', 'Telefon', 'Phone'))
_f = (_f[:_s0] + '<p class="form-req">'
      + N('Cinq informations suffisent. Les précisions sont facultatives.', 'Fünf Angaben genügen. Weitere Details sind freiwillig.', 'Five details are enough. Anything further is optional.') + '</p>\n    '
      + f'<div class="f2">{_req_["nom"]}\n    {_req_["entreprise"]}</div>\n    {_req_["email"]}\n    '
      + _f[_s1:_s2] + '\n    ' + _f[_s3:_s4]
      + '<details class="form-more"><summary>' + N('Ajouter des précisions (facultatif)', 'Weitere Angaben machen (freiwillig)', 'Add more details (optional)') + '</summary><div class="form-more-in">\n    '
      + f'<div class="f2">{_fac["fonction"]}\n    {_fac["telephone"]}</div>\n    <div class="f2">{_fac["pays"]}\n    {_fac["taille"]}</div></div></details>\n    '
      + _f[_s4:])
_b[_i] = _f

# ---------------------------------------------------------------- 5. cas clients
_sub('cas-clients.html', "à partir de la question qui a tout déclenché, avec les résultats obtenus.",
     "à partir de la question qui a tout déclenché.")
_tr("Nos clients nous confient des projets stratégiques. Aucun nom d'entreprise n'est publié : chaque situation est présentée par secteur, à partir de la question qui a tout déclenché.",
    'Unsere Kunden vertrauen uns strategische Projekte an. Wir veröffentlichen keine Firmennamen: Jede Situation wird nach Branche vorgestellt, ausgehend von der Frage, die alles ausgelöst hat.',
    'Our clients entrust us with strategic projects. No company names are published: each situation is presented by sector, starting from the question that set everything in motion.')
_sub('cas-clients.html', '<div class="cases"><article',
     '<p class="case-rule"><strong>' + N('Comment lire ces cas.', 'So lesen Sie diese Beispiele.', 'How to read these cases.') + '</strong> <span>'
     + N("Nous décrivons la demande, le travail et ce qu'il a produit. Quand une étape reste à franchir, nous l'écrivons, au lieu de l'annoncer comme un résultat.",
         'Wir beschreiben die Anfrage, die Arbeit und was daraus entstanden ist. Steht ein Schritt noch aus, schreiben wir das, statt ihn als Ergebnis auszugeben.',
         'We describe the request, the work and what it produced. When a step is still to come, we say so instead of presenting it as a result.')
     + '</span></p><div class="cases"><article')
# mise en relation : interlocuteurs retenus et approche préparée, la prise de contact vient ensuite
_sub('cas-clients.html', "Cinq décideurs identifiés et approchés directement, plutôt que des centaines d'appels.",
     N("Cinq interlocuteurs prioritaires retenus, plutôt que des centaines d'appels. La prise de contact se fait ensuite avec le client, quand il est prêt.",
       'Fünf vorrangige Ansprechpersonen ausgewählt, statt Hunderter Anrufe. Die Kontaktaufnahme erfolgt danach gemeinsam mit dem Kunden, sobald er bereit ist.',
       'Five priority contacts selected, instead of hundreds of calls. Contact is then made together with the client, when the client is ready.'))
_sub('index.html', 'Cinq décideurs identifiés et approchés directement.',
     N('Cinq interlocuteurs prioritaires retenus, avec une approche préparée pour chacun.',
       'Fünf vorrangige Ansprechpersonen ausgewählt, mit einer vorbereiteten Ansprache für jede.',
       'Five priority contacts selected, with an approach prepared for each.'))
# équipement industriel : même résultat sur l'accueil et sur la page détaillée
_sub('index.html', 'Un périmètre ramené de 26 à 4 cantons, et une offre conforme dès le premier rendez-vous.',
     N("Un périmètre ramené de 26 à 4 cantons prioritaires, et les adaptations de l'offre listées à l'avance.",
       'Zielgebiet von 26 auf 4 Schwerpunktkantone eingegrenzt, nötige Anpassungen des Angebots im Voraus aufgelistet.',
       'Scope narrowed from 26 to 4 priority cantons, with the changes needed to the offer listed in advance.'))
# chantiers : la démarche, sans annoncer de résultat obtenu
_c3 = [
    ('cas-clients.html',
     "<dt>Ce que nous avons fait</dt><dd>Clarification des règles applicables aux prestataires étrangers, comparaison des options possibles (optimiser le fonctionnement actuel, s'associer à un partenaire local ou créer une structure), puis recommandation argumentée.</dd>",
     N('Notre démarche', 'Unser Vorgehen', 'Our approach'),
     N("Clarifier les règles applicables aux prestataires étrangers, comparer les options possibles (optimiser le fonctionnement actuel, s'associer à un partenaire local ou créer une structure), puis remettre une recommandation argumentée.",
       'Die Regeln für ausländische Dienstleister klären, die möglichen Wege vergleichen (bestehende Abläufe optimieren, mit einem lokalen Partner zusammenarbeiten oder eine Struktur gründen) und dann eine begründete Empfehlung abgeben.',
       'Clarify the rules for foreign service providers, compare the possible options (optimise current operations, partner with a local company or set up an entity), then provide a reasoned recommendation.')),
    ('cas-clients.html',
     "<dt>Le résultat</dt><dd>Une décision prise sur des faits, au bon moment, sans créer de structure avant que l'activité ne la justifie.</dd>",
     N("L'objectif", 'Das Ziel', 'The aim'),
     N("Décider sur des faits, au bon moment, sans créer de structure avant que l'activité ne la justifie.",
       'Auf Basis von Fakten und zum richtigen Zeitpunkt entscheiden, ohne vorschnell eine eigene Struktur zu gründen.',
       'Decide on the facts, at the right time, without setting up an entity before the business warrants it.')),
    ('index.html',
     "<dt>Ce que nous avons fait</dt><dd>Règles clarifiées, options comparées : optimiser, s'associer, créer une structure.</dd>",
     'Notre démarche',
     N("Clarifier les règles, puis comparer les options : optimiser, s'associer, créer une structure.",
       'Regeln klären, dann die Optionen vergleichen: optimieren, kooperieren oder eine eigene Struktur gründen.',
       'Clarify the rules, then compare the options: optimise the current set-up, partner locally or set up an entity.')),
]
for _s, _o, _t, _d in _c3: _sub(_s, _o, f'<dt>{_t}</dt><dd>{_d}</dd>')
_sub('index.html', '<span>Résultat</span>Une décision prise sur des faits, au bon moment.',
     "<span>L'objectif</span>" + N('Décider sur des faits, au bon moment.', 'Auf Basis von Fakten entscheiden, zum richtigen Zeitpunkt.', 'Decide on the facts, at the right time.'))
_sub('index.html', '<p class="kicker">Exemples de missions</p>',
     '<p class="kicker">' + N('Exemples concrets', 'Konkrete Beispiele', 'Real examples') + '</p>')
# question « Les cas présentés sont-ils réels ? » : page et données structurées
_q_old = "Oui. Chaque cas est tiré d'une mission réelle. Le nom de l'entreprise n'est jamais publié, et les détails qui permettraient de la reconnaître sont retirés."
_q_new = N("Oui. Chaque cas part d'une demande réelle. Le nom de l'entreprise n'est jamais publié, et les détails qui permettraient de la reconnaître sont retirés.",
           'Ja. Jedes Beispiel geht auf eine echte Anfrage zurück. Der Name des Unternehmens wird nie veröffentlicht, und Angaben, die es erkennbar machen würden, werden weggelassen.',
           'Yes. Each case starts from a real request. The company name is never published, and any detail that could identify it is removed.')
_b = PAGES['cas-clients.html']['body']; _n = 0
for _k, _x in enumerate(_b):
    if _q_old in _x: _b[_k] = _x.replace(_q_old, _q_new); _n += 1
assert _n == 2, _n

# mêmes cas sur « Vers la Suisse » et « Vers la France » : mêmes formulations
_sub('vers-la-suisse.html', "Une offre adaptée en amont, conforme dès le premier rendez-vous, et un plan d'approche canton par canton.",
     N("Les adaptations de l'offre listées à l'avance, quatre cantons prioritaires et un plan d'approche canton par canton.",
       'Die nötigen Anpassungen des Angebots im Voraus aufgelistet, vier Schwerpunktkantone und ein Vorgehensplan Kanton für Kanton.',
       'The changes needed to the offer listed in advance, four priority cantons and a canton-by-canton approach plan.'))
for _s, _o, _t, _d in _c3[:2]: _sub('vers-la-suisse.html', _o, f'<dt>{_t}</dt><dd>{_d}</dd>')
_sub('vers-la-france.html', "Cinq contacts justes plutôt que des centaines d'appels, et des premières rencontres avec de vrais décideurs.",
     "Cinq interlocuteurs prioritaires retenus, plutôt que des centaines d'appels. La prise de contact se fait ensuite avec le client, quand il est prêt.")

# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.36 (2 déc. 2026)
# Chargé à la fin de build.py, après v235.py (exec).
# 1. Deux guides pour les entreprises étrangères, écrits directement dans leur langue :
#    /en/selling-in-switzerland.html (toute entreprise étrangère) et /de/vertrieb-schweiz.html (fabricants allemands).
#    Nouvelle direction de guides « intl » : rattachée à la page internationale, affichée seulement dans la langue du guide,
#    jamais sur le site français.
# 2. Guide français TVA et douane : la hausse de TVA a été rejetée le 29 nov. 2026 (texte, date de mise à jour).

TODAY = '2026-12-02'

_head_v235 = head
def head(title, desc, slug):
    return _head_v235(title, desc, slug).replace('?v=2.35', '?v=2.36')

# ---------------------------------------------------------------- textes des pages de guide en anglais
ART_TXT['en'] = dict(kind='Guide 2026', by='By', ceo='CEO of Leadr', upd='Updated on', toc='Contents',
                     cta=('Your project deserves a frank opinion.',
                          'A first meeting, in English, French or German, to see how this guide applies to your situation.'))
PILLAR['intl'] = HUB
PILLAR_LABEL['intl'] = {'fr': 'Entreprises internationales', 'de': 'Internationale Unternehmen', 'en': 'International companies'}

NEW_ARTICLES = [
    dict(slug='selling-in-switzerland.html', md='selling-in-switzerland.md', lang='en', dir='intl',
         title='Selling in Switzerland from abroad: a guide for manufacturers · Leadr',
         h1='Selling in Switzerland from abroad: a guide for manufacturers',
         desc='How to sell in Switzerland from abroad: routes to market, customs, Swiss VAT and tax representative, product rules and Swiss distributors. A guide by Leadr.',
         card={'fr': 'Selling in Switzerland from abroad', 'de': 'Selling in Switzerland from abroad', 'en': 'Selling in Switzerland from abroad'},
         short={'fr': 'Le guide en anglais pour les entreprises étrangères.',
                'de': 'Unser Leitfaden auf Englisch für ausländische Unternehmen.',
                'en': 'Routes to market, customs, VAT, product rules and Swiss distributors: our guide for companies from abroad.'},
         pub=TODAY, mod=TODAY, date='2 December 2026', og='og-guide-selling-switzerland.png'),
    dict(slug='vertrieb-schweiz.html', md='vertrieb-schweiz.md', lang='de', dir='intl',
         title='Vertrieb in der Schweiz: Leitfaden für deutsche Hersteller · Leadr',
         h1='Vertrieb in der Schweiz: Leitfaden für deutsche Hersteller',
         desc='Vertrieb in der Schweiz für deutsche Hersteller: Vertriebswege, Zoll, Mehrwertsteuer und Steuervertreter, Entsendung, Vertriebspartner und Kartellrecht.',
         card={'fr': 'Vertrieb in der Schweiz', 'de': 'Vertrieb in der Schweiz', 'en': 'Vertrieb in der Schweiz'},
         short={'fr': 'Le guide en allemand pour les fabricants allemands.',
                'de': 'Vertriebswege, Zoll, Mehrwertsteuer, Entsendung und Vertriebspartner: der Leitfaden für deutsche Hersteller.',
                'en': 'Our guide in German for manufacturers from Germany.'},
         pub=TODAY, mod=TODAY, date='2. Dezember 2026', og='og-guide-vertrieb-schweiz.png'),
]
for _a in NEW_ARTICLES:
    ARTICLES.append(_a)
    ART[_a['slug']] = _a
    PAGES[_a['slug']] = dict(title=_a['title'], desc=_a['desc'], body=_article_html(_a), og=_a['og'],
                             only=_a['lang'], de_slug=_a['slug'])
    BC_LABEL[_a['slug']] = _a['card'][_a['lang']]
    PARENT[_a['slug']] = HUB
SWITCH['selling-in-switzerland.html'] = {'fr': 'vers-la-suisse.html', 'de': 'vertrieb-schweiz.html'}
SWITCH['vertrieb-schweiz.html'] = {'fr': 'vers-la-suisse.html', 'en': 'selling-in-switzerland.html'}

# ---------------------------------------------------------------- blocs de guides : les guides « intl » seulement dans leur langue
def _guide_items(lg, dirs, exclude=None):
    d = set(dirs)
    if lg != 'fr' and ('ch' in d or 'intl' in d): d.add('intl')
    items = [a for a in ARTICLES if a['dir'] in d and a['slug'] != exclude and not (a['dir'] == 'intl' and a['lang'] != lg)]
    items.sort(key=lambda a: (a['lang'] != lg, a['dir'] != 'intl', ARTICLES.index(a)))
    return items

GUIDE_CTX['ch'][1]['de'] = ('Leitfäden 2026', 'In der Schweiz verkaufen: unsere Leitfäden.', 'Zur Vertiefung: unsere ausführlichen Leitfäden.')
GUIDE_CTX['ch'][1]['en'] = ('2026 guides', 'Selling in Switzerland: our guides.', 'For more detail: our in-depth guides.')

# ---------------------------------------------------------------- page internationale : lien vers le guide de sa langue
_b = PAGES[HUB]['body']
_i = next(k for k, x in enumerate(_b) if "Proche de l'Union européenne" in x)
_lnk = (X('<p class="link-line"><a href="selling-in-switzerland.html">' + N("Notre guide complet : vendre en Suisse depuis l'étranger",
                                                                          'Our full guide: selling in Switzerland from abroad (in English)',
                                                                          'Our full guide: selling in Switzerland from abroad') + '</a></p>', ('en',))
        + X('<p class="link-line"><a href="vertrieb-schweiz.html">' + N('Notre guide complet pour les fabricants allemands',
                                                                       'Unser ausführlicher Leitfaden: Vertrieb in der Schweiz für deutsche Hersteller',
                                                                       'Our full guide for manufacturers from Germany (in German)') + '</a></p>', ('de',)))
_x = _b[_i]
_k = _x.rfind('</div>\n</div></section>')
_b[_i] = _x[:_k] + _lnk + _x[_k:]
assert _lnk in _b[_i]

# ---------------------------------------------------------------- guide français TVA et douane : date de mise à jour
_a = ART['vendre-en-suisse-tva-douane.html']
_a['mod'] = TODAY; _a['date'] = '2 décembre 2026'
PAGES[_a['slug']]['body'] = _article_html(_a)

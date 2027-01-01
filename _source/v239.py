# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.39 (2 déc. 2026)
# Chargé à la fin de build.py, après v238.py (exec).
# Accueil anglais et allemand : quatre directions au lieu de trois. La quatrième, « depuis l'étranger vers la Suisse »,
# remplace la ligne « Based outside France? » sous les cartes. Le site français garde ses trois directions.

TODAY = '2026-12-02'

_head_v238 = head
def head(title, desc, slug):
    return _head_v238(title, desc, slug).replace('?v=2.38', '?v=2.39')

_b = PAGES['index.html']['body']
_i = next(k for k, x in enumerate(_b) if 'class="dirs2"' in x)
_x = _b[_i]
# 1. la ligne « Based outside France? » disparaît (la quatrième carte la remplace)
assert _HOME_LINE in _x
_x = _x.replace('\n  ' + _HOME_LINE, '', 1)
# 2. quatrième carte, en anglais et en allemand seulement
_card = X(f'<a class="dir2 dir2-intl" href="{HUB}"><span class="route"><b>'
          + N("De l'étranger", 'Ausland', 'Abroad') + '</b><i aria-hidden="true">→</i><b>CH</b></span><h3>'
          + N("D'autres pays vers la Suisse", 'Aus anderen Ländern in die Schweiz', 'From other countries to Switzerland') + '</h3><p>'
          + N("Allemagne, reste de l'Europe ou plus loin : distributeurs, premiers clients et règles suisses, en anglais, en français ou en allemand.",
              'Deutschland, übriges Europa oder Übersee: Vertriebspartner, erste Kunden und Schweizer Regeln, auf Deutsch, Englisch oder Französisch.',
              'Germany, the rest of Europe or further afield: distribution partners, first clients and Swiss rules, in English, French or German.')
          + '</p><span class="more">Voir cette direction</span></a>')
_j = _x.index('class="dirs2"')
_k = _x.index('</a></div>', _j) + len('</a>')
_x = _x[:_k] + _card + _x[_k:]
_b[_i] = _x

# 3. « Trois directions » devient « quatre » en anglais et en allemand (titre de section et bandeau de chiffres)
_tr('Trois directions', 'Vier Richtungen', 'Four directions')
_tr('Vers la Suisse, vers la France, entre régions linguistiques',
    'In die Schweiz aus Frankreich und dem Ausland, nach Frankreich, zwischen den Sprachregionen',
    'Into Switzerland from France and abroad, into France, across language regions')
_tr("Oui. Les quatre formats s'appliquent aux trois directions : de la France vers la Suisse, de la Suisse vers la France, et d'une région linguistique suisse à l'autre.",
    'Ja. Die vier Formen gelten für jede Richtung: in die Schweiz aus Frankreich oder einem anderen Land, von der Schweiz nach Frankreich und von einer Schweizer Sprachregion in die andere.',
    'Yes. The four formats apply in every direction: into Switzerland from France or another country, from Switzerland to France, and from one Swiss language region to the other.')
for _l, _o, _n in (('de', 'in allen drei Richtungen dieselben', 'in jeder Richtung dieselben'),
                   ('en', 'the same in all three directions', 'the same in every direction')):
    _h = [k for k, v in TR[_l].items() if isinstance(v, str) and _o in v]
    assert _h, _o
    for k in _h: TR[_l][k] = TR[_l][k].replace(_o, _n)

# 4. pied de page : le lien passe de « Services » à « Directions »
_svc = X(f'<li><a href="{HUB}">' + N('Entreprises étrangères', 'Unternehmen aus dem Ausland', 'Companies from abroad') + '</a></li>')
assert _svc in FOOT
FOOT = FOOT.replace(_svc, '', 1)
_dir_li = '<li><a href="entre-regions-suisses.html">Entre régions suisses</a></li>'
assert _dir_li in FOOT
FOOT = FOOT.replace(_dir_li, _dir_li + X(f'<li><a href="{HUB}">' + N("Depuis l'étranger", 'Aus dem Ausland', 'From abroad') + '</a></li>'), 1)

# ---------------------------------------------------------------- cohérence avec l'offre internationale (EN, DE)
# Passages génériques qui ne parlaient qu'aux entreprises françaises. Les pages propres à une direction
# (Vers la Suisse, Vers la France, distributeur France, cas clients réels) restent telles quelles.
def _rep(lg, old, new):
    h = [k for k, v in TR[lg].items() if isinstance(v, str) and old in v]
    assert h, (lg, old)
    for k in h: TR[lg][k] = TR[lg][k].replace(old, new)

INTL_FIX = {
 'en': [
  # accueil : description pour Google et surtitre
  ('Leadr, a Swiss company based in Basel, supports SMEs in Switzerland and France: targeted prospecting, introductions and market entry.',
   'Leadr, a Swiss company in Basel, helps SMEs from France, Germany and beyond enter the Swiss market, and Swiss SMEs grow in France.'),
  ('France, French-speaking Switzerland, German-speaking Switzerland', 'Switzerland, France and beyond'),
  # pied de page et données structurées
  ("Your team on the ground in France and Switzerland, and across Switzerland's language regions.",
   'Your team on the ground in Switzerland and France, wherever your company is based.'),
  # Qui sommes-nous
  ('We help French and Swiss companies grow in a new market,', 'We help companies from France, Switzerland and other countries grow in a new market,'),
  ('business development, support and introductions between France and Switzerland.',
   'business development, support and introductions in Switzerland and France, for French, Swiss and international companies.'),
  # marketing externalisé
  ('for French companies targeting Switzerland and for Swiss companies', 'for companies from France or elsewhere targeting Switzerland, and for Swiss companies'),
  ('For companies based in France, invoices are issued without Swiss VAT.', 'For companies based outside Switzerland, invoices are generally issued without Swiss VAT.'),
  # formats et méthode
  ('They apply to Switzerland, to France and to both Swiss language regions.',
   'They apply to companies entering Switzerland from France or elsewhere, to Swiss companies targeting France, and between Swiss language regions.'),
  ('Do these formats also apply to France and between Swiss regions?', 'Do these formats apply in every direction?'),
  ('Is the method the same for France and Switzerland?', 'Is the method the same in every direction?'),
  # Repères
  ('2026 guides for French SMEs: setting up a company in Switzerland, outsourced sales prospecting, outsourced marketing, and key facts about the Swiss market.',
   '2026 guides and key facts about the Swiss and French markets: selling in Switzerland from abroad, setting up a company, prospecting and marketing.'),
 ],
 'de': [
  ('Leadr, Schweizer Unternehmen in Basel, begleitet KMU in der Schweiz und in Frankreich: gezielte Kundengewinnung, Kontakte, Markteintritt.',
   'Leadr, Schweizer Unternehmen in Basel, begleitet KMU aus Frankreich, Deutschland und anderen Ländern in den Schweizer Markt und Schweizer KMU nach Frankreich.'),
  ('Frankreich, Romandie, Deutschschweiz', 'Schweiz, Frankreich, international'),
  ('Ihr verlängerter Arm zwischen Frankreich und der Schweiz und über die Sprachgrenze hinweg.',
   'Ihr verlängerter Arm in der Schweiz und in Frankreich, woher Ihr Unternehmen auch kommt.'),
  ('Wir helfen französischen und Schweizer Unternehmen, in einem neuen Markt zu wachsen,',
   'Wir helfen Unternehmen aus Frankreich, der Schweiz und anderen Ländern, in einem neuen Markt zu wachsen,'),
  ('Kundengewinnung, Begleitung und gezielte Kontakte zwischen Frankreich und der Schweiz.',
   'Kundengewinnung, Begleitung und gezielte Kontakte in der Schweiz und in Frankreich, für französische, Schweizer und internationale Unternehmen.'),
  ('für französische Unternehmen, die in die Schweiz wollen, ebenso wie für Schweizer Unternehmen',
   'für Unternehmen aus Frankreich oder anderen Ländern, die in die Schweiz wollen, ebenso wie für Schweizer Unternehmen'),
  ('Für Unternehmen mit Sitz in Frankreich wird die Rechnung ohne Schweizer Mehrwertsteuer ausgestellt.',
   'Für Unternehmen mit Sitz ausserhalb der Schweiz wird die Rechnung in der Regel ohne Schweizer Mehrwertsteuer ausgestellt.'),
  ('Sie gelten für die Schweiz, für Frankreich und für beide Schweizer Sprachregionen.',
   'Sie gelten für Unternehmen, die aus Frankreich oder einem anderen Land in die Schweiz kommen, für Schweizer Unternehmen mit Ziel Frankreich und zwischen den Schweizer Sprachregionen.'),
  ('Gelten diese Formen auch für Frankreich und zwischen den Schweizer Sprachregionen?', 'Gelten diese Formen für jede Richtung?'),
  ('Gilt die Methode für Frankreich und die Schweiz gleichermassen?', 'Gilt die Methode für jede Richtung gleichermassen?'),
  ('Leitfäden 2026 für französische KMU: Firmengründung in der Schweiz, ausgelagerter Vertrieb, ausgelagertes Marketing und die wichtigsten Eckdaten zum Schweizer Markt.',
   'Leitfäden 2026 und Eckdaten zum Schweizer und französischen Markt: Vertrieb in der Schweiz, Firmengründung, Kundengewinnung und Marketing.'),
 ],
}
for _l, _lst in INTL_FIX.items():
    for _o, _n in _lst: _rep(_l, _o, _n)

# description de l'organisation (données structurées, EN et DE)
_tr("Société suisse, antenne des entreprises françaises et suisses sur leur nouveau marché : renseignement, adaptation de l'offre, mise en relation ciblée.",
    'Schweizer Unternehmen, verlängerter Arm französischer, Schweizer und internationaler Unternehmen in ihrem neuen Markt: Informationen, Anpassung des Angebots, gezielte Kontakte.',
    'Swiss company acting as the on-the-ground team for French, Swiss and international companies in their new market: information, adapting the offer, targeted introductions.')

# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.35 (2 déc. 2026)
# Chargé à la fin de build.py, après v234.py (exec).
# Objectif : mieux accueillir les entreprises étrangères (hors France) qui cherchent des partenaires,
# des distributeurs ou des clients en Suisse. Le site français ne change pas de positionnement.
# 1. Page « Entering the Swiss market from abroad » / « Markteintritt Schweiz » (anglais et allemand seulement),
#    reliée depuis l'accueil, « Vers la Suisse », la page distributeur Suisse et le pied de page (EN, DE).
# 2. Formulaire de contact : pays de l'entreprise, choix « Trouver un distributeur », langues et fuseau horaire,
#    objet du message selon la langue du site.
# 3. Confiance : société suisse et numéro IDE sur la page distributeur (EN, DE), FAQ pour les entreprises étrangères,
#    langues de travail dans les données structurées, version anglaise par défaut (x-default).
# Mécanisme : un bloc <!--X:de,en--> ... <!--/X--> n'apparaît que dans les langues indiquées.

TODAY = '2026-12-02'


def N(fr, de, en):
    """Nouveau texte : traduction allemande et anglaise écrite directement dans TR (signale tout conflit)."""
    for k in {fr, _nb(fr)}:
        for l, v in (('de', de), ('en', en)):
            old = TR[l].get(k)
            if old is not None and old != v:
                print('ATTENTION : clé déjà traduite autrement', l, '|', k[:70], '|', old[:70])
            TR[l][k] = v
    return fr


def X(html_, langs=('de', 'en')):
    return f'<!--X:{",".join(langs)}-->{html_}<!--/X-->'


# ---------------------------------------------------------------- mécanique : pages en anglais et en allemand seulement
_avail_v231 = avail
def avail(slug):
    p = PAGES.get(slug, {})
    if p.get('langs'): return list(p['langs'])
    return _avail_v231(slug)

_ps_v231 = ps
def ps(slug, lg):
    if lg == 'en' and PAGES.get(slug, {}).get('en_slug'): return PAGES[slug]['en_slug']
    return _ps_v231(slug, lg)

_SUBJ_OLD = 'value="Nouvelle demande depuis leadr.ch"'
_SUBJ = {'de': 'value="Nouvelle demande depuis leadr.ch (version allemande)"',
         'en': 'value="Nouvelle demande depuis leadr.ch (version anglaise)"'}

_localize_v231 = localize
def localize(doc, lg, slug):
    d = _localize_v231(doc, lg, slug)
    d = re.sub(r'<!--X:([a-z,]+)-->(.*?)<!--/X-->', lambda m: m.group(2) if lg in m.group(1).split(',') else '', d, flags=re.S)
    av = avail(slug)
    if 'en' in av:   # version anglaise par défaut pour les visiteurs d'autres langues
        d = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]*">',
                   f'<link rel="alternate" hreflang="x-default" href="{url(slug, "en")}">', d, count=1)
    if lg in _SUBJ:
        d = d.replace(_SUBJ_OLD, _SUBJ[lg])
    return d

_page_404_v234 = page_404
def page_404():
    return re.sub(r'<!--X:[a-z,]+-->.*?<!--/X-->', '', _page_404_v234(), flags=re.S)

_head_v234 = head
def head(title, desc, slug):
    return _head_v234(title, desc, slug).replace('?v=2.34', '?v=2.35')

# ---------------------------------------------------------------- données structurées : langues de travail
_org = json.loads(ORG_LD)
_org.update({"knowsLanguage": ["fr", "de", "en"],
             "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "email": EMAIL, "telephone": "+41 76 650 42 64",
                              "availableLanguage": ["French", "German", "English"]}})
ORG_LD = json.dumps(_org, ensure_ascii=False)

# ---------------------------------------------------------------- textes communs
HUB = 'international.html'
HUB_LABEL = N("Entrer sur le marché suisse depuis l'étranger",
              'Markteintritt Schweiz für Unternehmen aus dem Ausland',
              'Entering the Swiss market from abroad')
K_INTL = N('Entreprises internationales', 'Internationale Unternehmen', 'International companies')

W_CO = (N('Une société suisse', 'Ein Schweizer Unternehmen', 'A Swiss company'),
        N('Leadr GmbH, Sternengasse 6, 4051 Bâle, inscrite au registre du commerce du canton de Bâle-Ville sous le numéro IDE CHE-252.536.958.',
          'Leadr GmbH, Sternengasse 6, 4051 Basel, eingetragen im Handelsregister des Kantons Basel-Stadt, UID CHE-252.536.958.',
          'Leadr GmbH, Sternengasse 6, 4051 Basel, registered in the commercial register of the canton of Basel-Stadt, UID CHE-252.536.958.'))
W_LANG = (N('Trois langues de travail', 'Drei Arbeitssprachen', 'Three working languages'),
          N('Nous travaillons en anglais, en français et en allemand, avec vous comme avec vos interlocuteurs en Suisse.',
            'Wir arbeiten auf Deutsch, Englisch und Französisch, mit Ihnen ebenso wie mit Ihren Ansprechpersonen in der Schweiz.',
            'We work in English, French and German, with you and with your contacts in Switzerland.'))
W_REMOTE = (N('À distance et sur place', 'Per Video und vor Ort', 'Remote and on site'),
            N('Nos échanges avec vous se font en visioconférence. Les rencontres avec vos distributeurs et vos clients ont lieu en Suisse chaque fois que cela fait une différence.',
              'Die Zusammenarbeit mit Ihnen läuft per Videokonferenz. Treffen mit Ihren Vertriebspartnern und Kunden finden in der Schweiz statt, wann immer das einen Unterschied macht.',
              'We work with you by video call. Meetings with your distributors and clients take place in Switzerland whenever that makes a difference.'))
W_TZ = (N('Un rendez-vous à votre heure', 'Termine in Ihrer Zeitzone', 'A meeting in your time zone'),
        N("L'agenda en ligne affiche les créneaux disponibles dans votre propre fuseau horaire.",
          'Unser Online-Kalender zeigt die freien Termine in Ihrer eigenen Zeitzone an.',
          'Our online calendar shows available time slots in your own time zone.'))

# ---------------------------------------------------------------- 1. page pivot (EN, DE)
FAQ_INTL = [
    (N('Faut-il une société suisse pour vendre en Suisse ?',
       'Braucht es eine Schweizer Gesellschaft, um in der Schweiz zu verkaufen?',
       'Do we need a Swiss company to sell in Switzerland?'),
     N("Non, pas pour commencer. Beaucoup de fabricants vendent par un distributeur suisse ou livrent directement depuis leur pays. Une société suisse se justifie quand vos volumes ou le besoin de service sur place le demandent. Nous vous aidons à prendre cette décision sur des faits.",
       'Nein, nicht für den Anfang. Viele Hersteller verkaufen über einen Schweizer Vertriebspartner oder liefern direkt aus ihrem Heimatland. Eine Schweizer Gesellschaft lohnt sich, sobald Ihr Volumen oder der Bedarf an Service vor Ort es verlangen. Wir helfen Ihnen, diese Entscheidung auf Fakten zu stützen.',
       'No, not to start with. Many manufacturers sell through a Swiss distributor or deliver directly from their home country. A Swiss entity makes sense once your volumes or the need for local service call for it. We help you make that decision based on facts.')),
    (N('Comment fonctionnent la douane et la TVA ?',
       'Wie funktionieren Zoll und Mehrwertsteuer?',
       'How do customs and VAT work?'),
     N("La Suisse ne fait pas partie de l'union douanière européenne. Les marchandises sont déclarées à l'importation et la TVA suisse s'applique. Depuis le 1er janvier 2024, la Suisse ne prélève plus de droits de douane sur la plupart des produits industriels. Si vous vendez par un distributeur suisse, c'est en général lui qui importe. Si vous vendez directement à des clients suisses, une inscription à la TVA suisse peut être nécessaire, avec un représentant fiscal en Suisse pour une entreprise étrangère.",
       'Die Schweiz gehört nicht zur Zollunion der EU. Waren werden bei der Einfuhr angemeldet, und es fällt die Schweizer Einfuhrsteuer an. Seit dem 1. Januar 2024 erhebt die Schweiz auf die meisten Industrieprodukte keine Zölle mehr. Verkaufen Sie über einen Schweizer Vertriebspartner, übernimmt in der Regel dieser die Einfuhr. Verkaufen Sie direkt an Schweizer Kunden, kann eine Registrierung für die Schweizer Mehrwertsteuer nötig sein, für ausländische Unternehmen mit einer Steuervertretung in der Schweiz.',
       'Switzerland is not part of the EU customs union. Goods are declared on import and Swiss import VAT is charged. Since 1 January 2024, Switzerland no longer levies customs duties on most industrial products. If you sell through a Swiss distributor, the distributor usually handles the import. If you sell directly to Swiss customers, you may need to register for Swiss VAT, which for a foreign company requires a tax representative in Switzerland.')),
    (N("Un produit conforme aux règles européennes peut-il être vendu en Suisse ?",
       'Dürfen Produkte, die den EU-Vorschriften entsprechen, in der Schweiz verkauft werden?',
       'Can products that comply with EU rules be sold in Switzerland?'),
     N("Dans beaucoup de cas, oui : les prescriptions techniques suisses sont largement alignées sur celles de l'Union européenne, et un accord avec l'Union couvre la reconnaissance mutuelle des évaluations de conformité pour de nombreuses catégories de produits. Il existe toutefois des exceptions, par exemple les dispositifs médicaux, et certaines exigences sont propres à la Suisse ou à un canton. Nous vérifions ce qui s'applique à vos produits avant que vous vendiez.",
       'In vielen Fällen ja: Die technischen Vorschriften der Schweiz sind weitgehend an jene der EU angeglichen, und ein Abkommen mit der EU regelt für zahlreiche Produktkategorien die gegenseitige Anerkennung von Konformitätsbewertungen. Es gibt jedoch Ausnahmen, etwa bei Medizinprodukten, und manche Anforderungen gelten nur in der Schweiz oder in einzelnen Kantonen. Wir prüfen, was für Ihre Produkte gilt, bevor Sie verkaufen.',
       'In many cases, yes. Swiss technical rules are largely aligned with EU rules, and an agreement with the EU covers the mutual recognition of conformity assessments for many product categories. There are exceptions, however, such as medical devices, and some requirements are specific to Switzerland or to individual cantons. We check what applies to your products before you sell.')),
    (N('Dans quelles langues prévoir vos documents ?',
       'In welchen Sprachen braucht es Ihre Unterlagen?',
       'Which languages do our documents need to be in?'),
     N("Les acheteurs suisses attendent des documents dans leur langue : l'allemand en Suisse alémanique, le français en Suisse romande. Les consignes de sécurité et les modes d'emploi doivent en général être fournis dans la langue officielle de la région où le produit est vendu. Nous vous aidons à adapter vos supports pour qu'ils semblent écrits sur place.",
       'Schweizer Einkäufer erwarten Unterlagen in ihrer Sprache: Deutsch in der Deutschschweiz, Französisch in der Romandie. Sicherheitshinweise und Gebrauchsanleitungen müssen in der Regel in der Amtssprache der Region vorliegen, in der das Produkt verkauft wird. Wir helfen Ihnen, Ihre Unterlagen so anzupassen, dass sie wie vor Ort geschrieben wirken.',
       'Swiss buyers expect documents in their own language: German in German-speaking Switzerland, French in French-speaking Switzerland. Safety information and instructions for use generally have to be provided in the official language of the region where the product is sold. We help you adapt your materials so that they read as if written locally.')),
    (N("Travaillez-vous avec des entreprises hors d'Europe ?",
       'Arbeiten Sie auch mit Unternehmen ausserhalb Europas?',
       'Do you work with companies from outside Europe?'),
     N("Oui. Nous travaillons avec des entreprises de tous pays, en anglais, en français ou en allemand. Nos échanges se font en visioconférence, et les rencontres ont lieu en Suisse chaque fois que cela fait une différence.",
       'Ja. Wir arbeiten mit Unternehmen aus allen Ländern, auf Deutsch, Englisch oder Französisch. Die Zusammenarbeit läuft per Videokonferenz, und Treffen in der Schweiz finden statt, wann immer sie einen Unterschied machen.',
       'Yes. We work with companies from any country, in English, French or German. We work with you by video call, and meetings take place in Switzerland whenever that makes a difference.')),
]

PAGES[HUB] = dict(
    langs=('de', 'en'), de_slug='markteintritt-schweiz.html', en_slug='swiss-market-entry.html',
    title=N("Entrer sur le marché suisse depuis l'étranger : distributeurs, clients, règles · Leadr",
            'Markteintritt Schweiz für ausländische Unternehmen: Vertrieb, Kunden, Regeln · Leadr',
            'Entering the Swiss market from abroad: distributors, clients, rules · Leadr'),
    desc=N("Société suisse basée à Bâle, Leadr accompagne les entreprises étrangères sur le marché suisse : distributeurs, premiers clients, règles locales.",
           'Schweizer Unternehmen in Basel: Wir begleiten ausländische Firmen in den Schweizer Markt, mit Vertriebspartnern, ersten Kunden und lokalen Regeln.',
           'A Swiss company in Basel helping foreign firms enter the Swiss market: distribution partners, first clients and local rules, in English, French or German.'),
    body=[
        hero(K_INTL,
             N("Entrer sur le marché suisse depuis l'étranger.",
               'Markteintritt in die Schweiz für Unternehmen aus dem Ausland.',
               'Entering the Swiss market from abroad.'),
             N("Votre entreprise est basée en Allemagne, ailleurs en Europe ou plus loin, et la Suisse est votre prochain marché. Leadr GmbH, société suisse basée à Bâle, trouve vos distributeurs et vos premiers clients, vérifie les règles qui s'appliquent à vos produits et vous présente aux bons décideurs, en anglais, en français ou en allemand.",
               'Ihr Unternehmen hat seinen Sitz in Deutschland, im übrigen Europa oder in Übersee, und die Schweiz ist Ihr nächster Markt. Die Leadr GmbH, ein Schweizer Unternehmen mit Sitz in Basel, findet Ihre Vertriebspartner und ersten Kunden, prüft, welche Regeln für Ihre Produkte gelten, und bringt Sie mit den richtigen Entscheidungsträgern zusammen, auf Deutsch, Englisch oder Französisch.',
               'Your company is based in Germany, elsewhere in Europe or further afield, and Switzerland is your next market. Leadr GmbH, a Swiss company based in Basel, finds your distribution partners and first clients, checks which rules apply to your products and introduces you to the right decision-makers, in English, French or German.'),
             [('contact.html', 'Prendre rendez-vous'),
              ('#accompagnement', N('Voir notre accompagnement', 'Unsere Begleitung ansehen', 'See how we help'))]),
        rows(N('Ce qui change en Suisse', 'Was in der Schweiz anders ist', 'What is different in Switzerland'),
             N("Proche de l'Union européenne, mais pas dedans.", 'Nah an der Europäischen Union, aber nicht Teil davon.', 'Close to the European Union, but not part of it.'), [
            (N("Hors de l'union douanière européenne", 'Ausserhalb der EU-Zollunion', 'Outside the EU customs union'),
             N("Les marchandises sont déclarées à la frontière et la TVA suisse s'applique à l'importation. Depuis le 1er janvier 2024, la Suisse ne prélève plus de droits de douane sur la plupart des produits industriels.",
               'Waren werden an der Grenze angemeldet, und bei der Einfuhr fällt die Schweizer Mehrwertsteuer an. Seit dem 1. Januar 2024 erhebt die Schweiz auf die meisten Industrieprodukte keine Zölle mehr.',
               'Goods are declared at the border and Swiss VAT applies on import. Since 1 January 2024, Switzerland no longer levies customs duties on most industrial products.')),
            (N('Trois régions linguistiques', 'Drei Sprachregionen', 'Three language regions'),
             N("Allemand, français et italien : trois langues et trois façons d'acheter. Une offre qui convainc à Zurich ne convainc pas forcément à Lausanne.",
               'Deutsch, Französisch und Italienisch: drei Sprachen und drei Arten, einzukaufen. Ein Angebot, das in Zürich überzeugt, überzeugt nicht automatisch in Lausanne.',
               'German, French and Italian: three languages and three ways of buying. An offer that convinces in Zurich does not necessarily convince in Lausanne.')),
            (N('Vingt-six cantons', '26 Kantone', '26 cantons'),
             N("Certaines règles, autorisations et marchés publics dépendent du canton autant que de la Confédération.",
               'Manche Regeln, Bewilligungen und öffentlichen Ausschreibungen hängen ebenso vom Kanton ab wie vom Bund.',
               'Some rules, permits and public tenders depend on the canton as much as on federal law.')),
            (N('Des acheteurs exigeants et fidèles', 'Anspruchsvolle und treue Einkäufer', 'Demanding, loyal buyers'),
             N("Les acheteurs suisses prennent leur temps, s'appuient sur des preuves et des références locales, puis restent fidèles longtemps. Un partenaire sur place fait souvent la différence.",
               'Schweizer Einkäufer lassen sich Zeit, achten auf Nachweise und lokale Referenzen und bleiben danach lange treu. Ein Partner vor Ort macht oft den Unterschied.',
               'Swiss buyers take their time, rely on proof and local references, then stay loyal for years. A partner on the ground often makes the difference.')),
            (N('Des prix lus en francs suisses', 'Preise in Schweizer Franken', 'Prices in Swiss francs'),
             N("Vos prix sont lus en CHF et comparés à ceux des fournisseurs déjà installés dans le pays.",
               'Ihre Preise werden in CHF gelesen und mit denen bereits etablierter Anbieter verglichen.',
               'Your prices are read in CHF and compared with those of suppliers already established in the country.')),
        ], tone='sec-white'),
        cols(N('Notre accompagnement', 'Unsere Begleitung', 'How we help'),
             N('Quatre façons d\'entrer sur le marché suisse.', 'Vier Wege in den Schweizer Markt.', 'Four ways into the Swiss market.'), [
            (N('Trouver un distributeur suisse', 'Einen Schweizer Vertriebspartner finden', 'Find a Swiss distribution partner'),
             N("Nous trouvons le distributeur suisse adapté à vos produits, nous vous le présentons et nous accompagnons son lancement.",
               'Wir finden den Schweizer Vertriebspartner, der zu Ihren Produkten passt, stellen ihn Ihnen vor und begleiten den Start.',
               'We find the Swiss distributor suited to your products, introduce you and support the launch.'),
             'distributeur-suisse.html', N('Voir la démarche complète', 'Das ganze Vorgehen ansehen', 'See the full approach')),
            (N('Adapter votre offre au marché suisse', 'Ihr Angebot an den Schweizer Markt anpassen', 'Adapt your offer to Switzerland'),
             N("Discours, prix, références et supports : ce qu'il faut changer pour être pris au sérieux par un acheteur suisse.",
               'Argumentation, Preise, Referenzen und Unterlagen: was sich ändern muss, damit Schweizer Einkäufer Sie ernst nehmen.',
               'Messaging, prices, references and materials: what to change so that Swiss buyers take you seriously.'),
             'adaptation-marche-suisse.html'),
            (N('Rencontrer vos premiers clients', 'Erste Kunden treffen', 'Meet your first clients'),
             N("Une prospection ciblée : nous identifions les décideurs qui comptent et vous les présentons directement, sans démarchage de masse.",
               'Gezielte Kundengewinnung: Wir identifizieren die Entscheidungsträger, die zählen, und stellen Sie ihnen direkt vor, ohne Massenakquise.',
               'Targeted prospecting: we identify the decision-makers who matter and introduce you to them directly, with no mass prospecting.'),
             'formats.html'),
            (N('Vous implanter quand le moment est venu', 'Sich zum richtigen Zeitpunkt niederlassen', 'Set up in Switzerland when the time comes'),
             N("Société, banque, conformité : quand votre activité le justifie, nous coordonnons votre implantation avec des spécialistes locaux.",
               'Gesellschaft, Bank, Compliance: Sobald Ihr Geschäft es rechtfertigt, koordinieren wir Ihre Niederlassung mit lokalen Fachleuten.',
               'Company, bank, compliance: once your business justifies it, we coordinate your Swiss set-up with local specialists.'),
             'implantation.html'),
        ], intro=N("Chaque accompagnement fonctionne seul ou en combinaison, selon votre façon de vendre et l'avancement de votre projet.",
                   'Jeder Weg funktioniert für sich oder in Kombination, je nachdem, wie Sie verkaufen und wo Sie stehen.',
                   'Each one works on its own or in combination, depending on how you sell and how far along you are.')
        ).replace('<section class="sec ', '<section id="accompagnement" class="sec ', 1),
        rows(N("Travailler avec nous depuis l'étranger", 'Zusammenarbeit aus dem Ausland', 'Working with us from abroad'),
             N('Un partenaire suisse, joignable dans votre langue.', 'Ein Schweizer Partner, der Ihre Sprache spricht.', 'A Swiss partner you can reach in your language.'),
             [W_LANG, W_REMOTE, W_TZ, W_CO], tone='sec-white'),
        faq(N("Entrer sur le marché suisse depuis l'étranger : vos questions.",
              'Markteintritt Schweiz aus dem Ausland: Ihre Fragen.',
              'Entering Switzerland from abroad: your questions.'), FAQ_INTL),
        faq_ld(FAQ_INTL),
        cta(N('La Suisse est-elle votre prochain marché ?', 'Ist die Schweiz Ihr nächster Markt?', 'Is Switzerland your next market?'),
            N("Un premier rendez-vous, en anglais, en français ou en allemand, pour voir si vos produits ont leur place en Suisse, et par où commencer.",
              'Ein Erstgespräch auf Deutsch, Englisch oder Französisch, um zu sehen, ob Ihre Produkte in der Schweiz Chancen haben und wo Sie beginnen.',
              'A first meeting, in English, French or German, to see whether your products have a place in Switzerland, and where to start.')),
    ])
BC_LABEL[HUB] = HUB_LABEL
SWITCH[HUB] = {'fr': 'vers-la-suisse.html'}
SERVICE_PAGES[HUB] = ('CH',)

# ---------------------------------------------------------------- liens vers la page pivot (EN, DE)
# accueil : sous la ligne « Vendre par des distributeurs »
_HOME_LINE = X('<p class="link-line intl-line"><strong>' + N("Votre entreprise n'est pas française ?", 'Ihr Unternehmen sitzt nicht in Frankreich?', 'Based outside France?')
               + '</strong> ' + N("Nous accompagnons aussi les entreprises d'Allemagne, du reste de l'Europe et d'ailleurs :",
                                  'Wir begleiten auch Unternehmen aus Deutschland, dem übrigen Europa und Übersee:',
                                  'We also support companies from Germany, the rest of Europe and beyond:')
               + f' <a href="{HUB}">' + N("entrer sur le marché suisse depuis l'étranger", 'Markteintritt Schweiz aus dem Ausland', 'entering the Swiss market from abroad') + '</a></p>')
_b = PAGES['index.html']['body']
_i = next(k for k, x in enumerate(_b) if 'dist-links' in x)
_j = _b[_i].index('</p>', _b[_i].index('dist-links')) + len('</p>')
_b[_i] = _b[_i][:_j] + '\n  ' + _HOME_LINE + _b[_i][_j:]

# « Vers la Suisse » : indication dans l'en-tête de page
_HINT = X('<p class="micro intl-hint">' + N("Cette page s'adresse d'abord aux entreprises françaises. Votre entreprise est basée ailleurs ?",
                                           'Diese Seite richtet sich in erster Linie an französische Unternehmen. Ihr Unternehmen hat seinen Sitz anderswo?',
                                           'This page is written mainly for French companies. Based elsewhere?')
          + f' <a href="{HUB}">' + N('Voir notre page pour les entreprises internationales', 'Zu unserer Seite für internationale Unternehmen', 'See our page for international companies') + '</a></p>')
_b = PAGES['vers-la-suisse.html']['body']
assert '</a></div></div>' in _b[0]
_b[0] = _b[0].replace('</a></div></div>', '</a></div>' + _HINT + '</div>', 1)

# page distributeur Suisse : une ligne de confiance dans « Notre rôle », puis le lien
_b = PAGES['distributeur-suisse.html']['body']
_i = next(k for k, x in enumerate(_b) if 'Une démarche prise en charge de bout en bout' in x)
_row = X('<div class="row"><h3>' + N('Un partenaire suisse, pour des fabricants de tous pays', 'Ein Schweizer Partner für Hersteller aus allen Ländern', 'A Swiss partner for manufacturers from any country')
         + '</h3><p>' + N("Leadr GmbH est une société suisse inscrite au registre du commerce du canton de Bâle-Ville, numéro IDE CHE-252.536.958. Nous travaillons en anglais, en français et en allemand.",
                          'Die Leadr GmbH ist ein Schweizer Unternehmen, eingetragen im Handelsregister des Kantons Basel-Stadt, UID CHE-252.536.958. Wir arbeiten auf Deutsch, Englisch und Französisch.',
                          'Leadr GmbH is a Swiss company registered in the commercial register of the canton of Basel-Stadt, UID CHE-252.536.958. We work in English, French and German.')
         + f' <a href="{HUB}">' + N('Ce qui change pour une entreprise étrangère', 'Was sich für ausländische Unternehmen ändert', 'What changes for a company from abroad') + '</a></p></div>')
_x = _b[_i]
_k = _x.rfind('</div>\n</div></section>')
_b[_i] = _x[:_k] + _row + _x[_k:]
assert _row in _b[_i]

# FAQ distributeur : la question sur la documentation parle à tous les pays (EN, DE)
_tr('Quelle documentation prévoir en allemand ?',
    'In welchen Sprachen braucht es Ihre Unterlagen?',
    'Which languages does our documentation need to be in?')
_tr("En Suisse alémanique, vos fiches produits, vos conditions et vos supports de présentation doivent exister en allemand. Nous vous accompagnons dans leur adaptation, pour qu'ils parlent vraiment aux distributeurs alémaniques et ne soient pas seulement traduits.",
    'In der Deutschschweiz braucht es Ihre Produktblätter, Konditionen und Präsentationsunterlagen auf Deutsch, in der Romandie auf Französisch. Wir begleiten Sie bei der Anpassung, damit sie Schweizer Vertriebspartner wirklich ansprechen und nicht bloss übersetzt sind.',
    'In German-speaking Switzerland, your product sheets, terms and presentation materials need to be in German, and in French-speaking Switzerland in French. We help you adapt them so that they genuinely speak to Swiss distributors rather than simply being translated.')

# pied de page : lien dans la liste des prestations (EN, DE)
_foot_li = '<li><a href="distributeur-france.html">Distributeur en France</a></li>'
assert _foot_li in FOOT
FOOT = FOOT.replace(_foot_li, _foot_li + X(f'<li><a href="{HUB}">' + N('Entreprises étrangères', 'Unternehmen aus dem Ausland', 'Companies from abroad') + '</a></li>'), 1)

# accueil anglais : la Suisse n'est pas « juste de l'autre côté de la frontière » pour tout le monde
_tr("Vos prochains clients sont de l'autre côté de la frontière.",
    'Ihre nächsten Kunden warten jenseits der Grenze.',
    'Your next clients are on the other side of the border.')

# ---------------------------------------------------------------- 2. formulaire de contact
_b = PAGES['contact.html']['body']
_i = next(k for k, x in enumerate(_b) if '<form class="form"' in x)
_f = _b[_i]
_intro = '<p class="intro">Nous revenons vers vous rapidement pour fixer un premier rendez-vous.</p>'
_tel = '<label>Téléphone <span class="opt">(facultatif)</span><input type="tel" name="telephone" autocomplete="tel"></label>'
_chip_ch = '<label class="chip"><input type="radio" name="projet" value="Suisse vers France"><span>De la Suisse vers la France</span></label>'
_chip_reg = '<label class="chip"><input type="radio" name="projet" value="Entre régions suisses"><span>Entre Suisse romande et Suisse alémanique</span></label>'
_msg = '<label>Votre message<textarea'
for _s in (_intro, _tel, _chip_ch, _chip_reg, _msg):
    assert _s in _f, _s
_f = _f.replace(_intro, _intro + '\n    <p class="form-lang">' + N(
    "Les échanges se font en français, en allemand ou en anglais. L'agenda en ligne affiche les créneaux dans votre fuseau horaire.",
    'Wir sprechen Deutsch, Französisch und Englisch. Unser Online-Kalender zeigt die Termine in Ihrer Zeitzone an.',
    'We work in English, French or German. Our online calendar shows time slots in your own time zone.') + '</p>', 1)
_tel2 = _tel.replace('<label>Téléphone <span class="opt">(facultatif)</span>', '<label><span>Téléphone <span class="opt">(facultatif)</span></span>')
_f = _f.replace(_tel, '<div class="f2">' + _tel2 + '\n    <label>' + N("Pays de l'entreprise", 'Land Ihres Unternehmens', 'Country of your company')
                + '<input name="pays" autocomplete="country-name" required></label></div>', 1)
_f = _f.replace(_chip_ch, X('<label class="chip"><input type="radio" name="projet" value="Autre pays vers Suisse"><span>'
                            + N("D'un autre pays vers la Suisse", 'Aus einem anderen Land in die Schweiz', 'From another country to Switzerland')
                            + '</span></label>\n      ') + _chip_ch, 1)
_f = _f.replace(_chip_reg, _chip_reg + '\n      <label class="chip"><input type="radio" name="projet" value="Recherche de distributeur"><span>'
                + N('Trouver un distributeur', 'Vertriebspartner finden', 'Finding a distributor') + '</span></label>', 1)
_f = _f.replace(_msg, '<label><span>Votre message <span class="opt">' + N('(vos produits ou services, le marché visé, vos attentes)',
                                                                      '(Ihre Produkte oder Dienstleistungen, Zielmarkt, Ihre Erwartungen)',
                                                                      '(your products or services, target market, what you expect from us)')
                + '</span></span><textarea', 1)
_b[_i] = _f

# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.34 (2 déc. 2026)
# Chargé à la fin de build.py, après v233.py (exec).
# 1. Pages distributeur Suisse en anglais et en allemand ouvertes aux fabricants de tous pays
#    (la page française reste centrée sur les entreprises françaises). Seules les traductions changent.
# 2. Mesure d'audience Vercel Web Analytics (sans cookie) sur toutes les pages, mentions légales mises à jour.

TODAY = '2026-12-02'


def _tr(fr, de, en):
    """Remplace la traduction allemande et anglaise d'un texte français existant (le français ne change pas)."""
    for k in {fr, fr.replace(' ?', ' ?').replace(' :', ' :')}:
        TR['de'][k] = de
        TR['en'][k] = en


# ---------------------------------------------------------------- 1. distributeur Suisse : public international (DE, EN)
_tr('Comment trouver un distributeur en Suisse · Leadr',
    'Vertriebspartner in der Schweiz finden · Leadr',
    'Find a distribution partner in Switzerland · Leadr')
_tr('Comment trouver un distributeur en Suisse',
    'Wie Sie einen Vertriebspartner in der Schweiz finden',
    'How to find a distribution partner in Switzerland')
_tr('Vendre en Suisse sans y créer de société : nous trouvons le distributeur suisse adapté à vos produits et accompagnons son lancement.',
    'In der Schweiz verkaufen ohne eigene Gesellschaft: Wir finden Schweizer Vertriebspartner für Hersteller aus Frankreich, Deutschland und anderen Ländern.',
    'Sell in Switzerland without a local company: we find Swiss distribution partners for manufacturers from France, Europe and beyond.')
_tr("Cette démarche s'adresse aux fabricants français, PME, PMI et ETI, qui vendent déjà leurs produits en France par l'intermédiaire de distributeurs, de grossistes ou d'installateurs, et qui veulent reproduire ce modèle en Suisse.",
    'Dieses Vorgehen richtet sich an Hersteller aus Frankreich, Deutschland, dem übrigen Europa oder Übersee, KMU und grössere mittelständische Unternehmen, die ihre Produkte in ihrem Heimmarkt bereits über Vertriebspartner, Grosshändler oder Installateure verkaufen und dieses Modell in der Schweiz wiederholen möchten.',
    'This approach is designed for manufacturers from France, Germany, the rest of Europe or further afield (SMEs and mid-sized companies) that already sell through distributors, wholesalers or installers in their home market and want to replicate the model in Switzerland.')
_tr("Vos produits sont prêts et votre prix tient la comparaison, mais vous n'avez ni le temps ni les contacts pour chercher seul le bon partenaire de l'autre côté de la frontière. C'est là que nous intervenons.",
    'Ihre Produkte sind bereit und Ihr Preis hält dem Vergleich stand, aber Ihnen fehlen die Zeit und die Kontakte, um in der Schweiz allein den richtigen Partner zu finden. Genau hier setzen wir an, auf Deutsch, Französisch oder Englisch.',
    'Your products are ready and your price stands up to comparison, but you lack the time and the contacts to find the right partner in Switzerland on your own. That is where we come in, in English, French or German.')
_tr('Nous parlons la langue de vos distributeurs, nous connaissons leurs usages et nous les rencontrons quand il le faut.',
    'Wir sprechen Ihre Sprache und die Ihrer Vertriebspartner, kennen deren Gepflogenheiten und treffen sie, wann immer es nötig ist.',
    "We speak your language and your distributors' languages, we know how they work and we meet them whenever needed.")

# ---------------------------------------------------------------- 2. Vercel Web Analytics
VA = ('<script>window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };</script>\n'
      '<script defer src="/_vercel/insights/script.js"></script>\n')

_head_v233 = head
def head(title, desc, slug):
    return _head_v233(title, desc, slug).replace('?v=2.33', '?v=2.34').replace('</head>', VA + '</head>', 1)

_old_priv = "Ce site n'utilise pas de cookies publicitaires ni d'outil de suivi."
_new_priv = ("Ce site n'utilise pas de cookies publicitaires ni de cookies de suivi. Pour mesurer sa fréquentation, "
             "il utilise Vercel Web Analytics, fourni par son hébergeur Vercel, qui compte les visites de façon anonyme, "
             "sans cookie et sans identifier les visiteurs.")
_b = PAGES['mentions-legales.html']['body']
_i = next(k for k, x in enumerate(_b) if _old_priv in x)
_b[_i] = _b[_i].replace(_old_priv, _new_priv, 1)
_tr(_new_priv,
    'Diese Website verwendet keine Werbe- oder Tracking-Cookies. Zur Messung der Besucherzahlen setzt sie Vercel Web Analytics '
    'ihres Hosting-Anbieters Vercel ein, das Besuche anonym, ohne Cookies und ohne Identifizierung der Besucher erfasst.',
    'This website does not use advertising or tracking cookies. To measure traffic, it uses Vercel Web Analytics, provided by '
    'its host Vercel, which counts visits anonymously, without cookies and without identifying visitors.')

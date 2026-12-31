# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.41 (31 déc. 2026)
# Chargé à la fin de build.py, après v240.py (exec).
# Formulaire de contact : demandes structurées, lisibles par une personne et par un outil de traitement des emails.
# 1. Marché visé et nature du projet séparés, valeurs transmises stables (en français dans les trois langues).
# 2. Champs fixes : format, langue. Les champs calculés (référence, date, page, environnement) sont ajoutés par js/main.js.
# 3. Sans JavaScript, le formulaire reste utilisable par la page standard de FormSubmit.
# 4. Mentions légales : informations techniques transmises avec le message.
# Aucune clé, aucun secret et aucune adresse de système interne ne doit figurer ici : ce dépôt est public.

TODAY = '2026-12-31'

_head_v240 = head
def head(title, desc, slug):
    return _head_v240(title, desc, slug).replace('?v=2.40', '?v=2.41')

_b = PAGES['contact.html']['body']
_i = next(k for k, x in enumerate(_b) if '<form class="form"' in x)
_f = _b[_i]
def _un(old, new):
    global _f
    assert _f.count(old) == 1, (_f.count(old), old[:90])
    _f = _f.replace(old, new)

# ---------------------------------------------------------------- 1. marché visé, nature du projet
_a = _f.index('<fieldset><legend>Votre projet</legend>'); _z = _f.index('</fieldset>', _a) + len('</fieldset>')
def _chip(name, value, label, req=False):
    return f'<label class="chip"><input type="radio" name="{name}" value="{value}"{" required" if req else ""}><span>{label}</span></label>'
_marche = [
    _chip('marche_vise', 'France vers Suisse', 'De la France vers la Suisse', True),
    X(_chip('marche_vise', 'Autre pays vers Suisse', "D'un autre pays vers la Suisse")),
    _chip('marche_vise', 'Suisse vers France', 'De la Suisse vers la France'),
    _chip('marche_vise', 'Entre régions suisses', 'Entre Suisse romande et Suisse alémanique'),
    _chip('marche_vise', 'À définir', N('Pas encore défini', 'Noch offen', 'Not decided yet')),
]
_nature = [
    _chip('nature_projet', 'Développement commercial', N('Trouver des clients', 'Kunden gewinnen', 'Finding clients'), True),
    _chip('nature_projet', 'Recherche de distributeur', 'Trouver un distributeur'),
    _chip('nature_projet', 'Marketing externalisé', 'Marketing externalisé'),
    _chip('nature_projet', 'Implantation ou relocalisation', 'Implantation ou relocalisation'),
    _chip('nature_projet', 'Autre', 'Autre'),
]
def _group(legend, chips):
    return f'<fieldset><legend>{legend}</legend><div class="chips">\n      ' + '\n      '.join(chips) + '</div></fieldset>'
_f = (_f[:_a] + _group(N('Marché visé', 'Zielmarkt', 'Target market'), _marche) + '\n    '
      + _group(N('Nature du projet', 'Art des Projekts', 'Type of project'), _nature) + _f[_z:])
_un('Cinq informations suffisent. Les précisions sont facultatives.',
    N('Six informations suffisent. Les précisions sont facultatives.', 'Sechs Angaben genügen. Weitere Details sind freiwillig.', 'Six details are enough. Anything further is optional.'))

# taille : valeur transmise identique dans les trois langues
for _o in ('Moins de 50 salariés', '50 à 250 salariés', '250 à 5 000 salariés', 'Plus de 5 000 salariés'):
    _un(f'<option>{_o}</option>', f'<option value="{_o}">{_o}</option>')

# ---------------------------------------------------------------- 2 et 3. champs fixes, envoi possible sans JavaScript
_un('action="https://formsubmit.co/ajax/', 'action="https://formsubmit.co/')
_un(' method="POST" novalidate>', ' method="POST" accept-charset="UTF-8">')
_un('<input type="hidden" name="_subject" value="Nouvelle demande depuis leadr.ch">',
    '<input type="hidden" name="_subject" value="[LEADR WEB] Nouvelle demande entrante">'
    '<input type="hidden" name="format" value="leadr-web-1"><input type="hidden" name="langue" value="LANGUE">')
_un('name="consentement" required', 'name="consentement" value="oui" required')
for _n, _m in (('nom', 120), ('entreprise', 160), ('email', 200), ('fonction', 120), ('telephone', 40), ('pays', 80)):
    _un(f'name="{_n}"', f'name="{_n}" maxlength="{_m}"')
_un('name="message" rows="5"', 'name="message" rows="5" maxlength="5000"')
_un('<p class="form-msg" role="status" aria-live="polite"></p>', '<div class="form-msg" role="status" aria-live="polite" tabindex="-1"></div>')
_b[_i] = _f

_finish_v240 = finish
def finish(doc, slug, lg):
    return _finish_v240(doc, slug, lg).replace('name="langue" value="LANGUE"', f'name="langue" value="{lg}"')

# ---------------------------------------------------------------- 4. mentions légales
_p = "Le formulaire est opéré par le service FormSubmit, qui transmet votre message par email à Leadr."
_sub('mentions-legales.html', '<p>' + _p, '<p>' + N(
    "Avec votre message, le formulaire transmet une référence de demande, la date d'envoi, la langue et la page du site utilisée. Ces informations servent à retrouver votre demande et à repérer les envois en double.",
    'Zusammen mit Ihrer Nachricht übermittelt das Formular eine Anfragereferenz, das Sendedatum, die Sprache und die genutzte Seite der Website. Diese Angaben dienen dazu, Ihre Anfrage wiederzufinden und doppelte Sendungen zu erkennen.',
    'Along with your message, the form sends a request reference, the submission date, the language and the page of the website used. This information is used to find your request and to spot duplicate submissions.')
    + '</p><p>' + _p)

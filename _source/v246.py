# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.46 (1er janv. 2027)
# Chargé à la fin de build.py, après v245.py (exec). Construite sur la v2.40.1 en production.
# 1. Form.taxi : js/main.js choisit la connexion, PRODUCTION sur leadr.ch, TEST ailleurs et seulement avec ?envoi=reel. Aucune dans le HTML.
# 2. Confidentialité : texte de v2401.py repris sans changement, plus un paragraphe sur les données ajoutées par le formulaire et sur le
#    prédiagnostic. CE PARAGRAPHE EST À VALIDER. Le texte devra changer AVANT tout changement dans le traitement des demandes.
# Documentation : docs.form.taxi. Aucune clé API.

TODAY = '2027-01-01'

_head_v245 = head
def head(title, desc, slug):
    return _head_v245(title, desc, slug).replace('?v=2.45', '?v=2.46')

_finish_v245 = finish
def finish(doc, slug, lg):
    return re.sub(r'\?v=2\.4(0\.1|[1-5])"', '?v=2.46"', _finish_v245(doc, slug, lg))

_b = PAGES['mentions-legales.html']['body']
_i = next(k for k, x in enumerate(_b) if '<h2>Confidentialité.</h2>' in x)
assert _b[_i].count('<section class="sec') == 1
_b[_i] = _b[_i].replace('<section class="sec', '<section id="confidentialite" class="sec')
_form = "<p>Form.taxi, un service de l'entreprise autrichienne"
_sub('mentions-legales.html', _form, '<p>' + N(
    "Le formulaire ajoute à votre message une référence, la date d'envoi, la langue et les pages du site utilisées. Ces informations servent à retrouver votre demande et à repérer les envois en double. Le prédiagnostic fonctionne dans votre navigateur avec des règles fixes : vos réponses ne nous parviennent que si vous choisissez de les envoyer. Elles sont alors traitées comme une demande du formulaire de contact.",
    'Das Formular ergänzt Ihre Nachricht um eine Referenz, das Sendedatum, die Sprache und die genutzten Seiten der Website. Diese Angaben dienen dazu, Ihre Anfrage wiederzufinden und doppelte Sendungen zu erkennen. Der Markt-Check läuft in Ihrem Browser nach festen Regeln: Wir erhalten Ihre Antworten nur, wenn Sie sich entscheiden, sie zu senden. Sie werden dann wie eine Anfrage über das Kontaktformular behandelt.',
    'Along with your message, the form sends a reference, the submission date, the language and the pages of the website used. This information is used to find your request and spot duplicate submissions. The readiness check runs in your browser using fixed rules: we only receive your answers if you choose to send them. They are then handled in the same way as a contact form request.')
    + '</p>' + _form)

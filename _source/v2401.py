# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.40.1 (1er janv. 2027), correctif d'urgence
# Chargé à la fin de build.py, après v240.py (exec). Form.taxi remplace FormSubmit, dont le domaine n'existe plus.
# Seuls changent : l'envoi du formulaire de contact (js/main.js) et la phrase de confidentialité qui nomme le prestataire.
# Cette phrase est SOUMISE À VALIDATION. Les 30 jours dépendent du réglage du compte Form.taxi.

TODAY = '2027-01-01'

_head_v240 = head
def head(title, desc, slug):
    return _head_v240(title, desc, slug).replace('?v=2.40', '?v=2.40.1')

_finish_v240 = finish
def finish(doc, slug, lg):
    return _finish_v240(doc, slug, lg).replace('?v=2.40"', '?v=2.40.1"')

_sub('contact.html', f' action="{FORM_URL}" method="POST" novalidate', ' method="post" novalidate')
_sub('contact.html', '<input type="hidden" name="_subject" value="Nouvelle demande depuis leadr.ch"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">', '<input type="hidden" name="format" value="leadr-web-0">')
_sub('contact.html', 'name="_honey"', 'name="_gotcha"')
_sub('contact.html', '<button class="btn btn-red btn-lg" type="submit">Envoyer ma demande</button>',
  '<noscript><p class="form-msg err">' + N('Ce formulaire a besoin de JavaScript. Écrivez-nous directement à', 'Dieses Formular benötigt JavaScript. Schreiben Sie uns direkt an', 'This form needs JavaScript. Write to us directly at')
  + f' <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></noscript><button class="btn btn-red btn-lg" type="submit" disabled>Envoyer ma demande</button>')
_sub('mentions-legales.html', "Le formulaire est opéré par le service FormSubmit, qui transmet votre message par email à Leadr. Vos données sont conservées le temps nécessaire au traitement de votre demande et à la relation commerciale qui peut en découler.",
  N("Le formulaire est opéré par Form.taxi, un service de l'entreprise autrichienne wrkt*biz Reinhard Söllradl, qui nous transmet votre message par email. Form.taxi enregistre aussi votre adresse IP, le type de votre navigateur et la date d'envoi. Il indique stocker ces données uniquement dans l'Union européenne, et les supprime après 30 jours. De notre côté, vos données sont conservées le temps nécessaire au traitement de votre demande et à la relation commerciale qui peut en découler.",
    'Das Formular wird über Form.taxi betrieben, einen Dienst des österreichischen Unternehmens wrkt*biz Reinhard Söllradl, der uns Ihre Nachricht per E-Mail weiterleitet. Form.taxi speichert zudem Ihre IP-Adresse, die Art Ihres Browsers und das Sendedatum. Nach eigenen Angaben speichert der Dienst diese Daten ausschliesslich in der Europäischen Union und löscht sie nach 30 Tagen. Bei uns werden Ihre Daten so lange aufbewahrt, wie es für die Bearbeitung Ihrer Anfrage und eine allfällige Geschäftsbeziehung nötig ist.',
    'The form is run by Form.taxi, a service of the Austrian company wrkt*biz Reinhard Söllradl, which forwards your message to us by email. Form.taxi also records your IP address, your browser type and the submission date. It states that it stores this data only within the European Union, and deletes it after 30 days. On our side, your data is kept for as long as needed to handle your request and any business relationship that may follow.'))

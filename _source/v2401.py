# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.40.1 (1er janv. 2027), correctif d'urgence
# Chargé à la fin de build.py, après v240.py (exec). Form.taxi remplace FormSubmit, dont le domaine n'existe plus.
# Seuls changent : l'envoi du formulaire de contact (js/main.js) et le texte de confidentialité (prestataires, finalités, aucune vente).
# Ce texte est SOUMIS À RELECTURE avant mise en production. Conservation de 30 jours enregistrée chez Form.taxi (Luc, 1er janv. 2027).

TODAY = '2027-01-01'

_head_v240 = head
def head(title, desc, slug):
    return _head_v240(title, desc, slug).replace('?v=2.40', '?v=2.40.1')

_finish_v240 = finish
def finish(doc, slug, lg):
    doc = _finish_v240(doc, slug, lg).replace('?v=2.40"', '?v=2.40.1"')
    return doc.replace('https://form.taxi/en/privacy', 'https://form.taxi/de/privacy') if lg == 'de' else doc

_sub('contact.html', f' action="{FORM_URL}" method="POST" novalidate', ' method="post" novalidate')
_sub('contact.html', '<input type="hidden" name="_subject" value="Nouvelle demande depuis leadr.ch"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">', '<input type="hidden" name="format" value="leadr-web-0">')
_sub('contact.html', 'name="_honey"', 'name="_gotcha"')
_sub('contact.html', '<button class="btn btn-red btn-lg" type="submit">Envoyer ma demande</button>',
  '<noscript><p class="form-msg err">' + N('Ce formulaire a besoin de JavaScript. Écrivez-nous directement à', 'Dieses Formular benötigt JavaScript. Schreiben Sie uns direkt an', 'This form needs JavaScript. Write to us directly at')
  + f' <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></noscript><button class="btn btn-red btn-lg" type="submit" disabled>Envoyer ma demande</button>')
_LINK = (' <a href="https://form.taxi/en/privacy#formularsendungen" target="_blank" rel="noopener">'
         + N('politique de confidentialité de Form.taxi (en anglais)', 'Datenschutzerklärung von Form.taxi', 'Form.taxi privacy policy') + '</a>.')
_sub('mentions-legales.html', "Les informations transmises par le formulaire de contact servent uniquement à répondre à votre demande et à organiser un éventuel rendez-vous. Elles ne sont ni vendues ni cédées à des tiers.",
  N("Les informations transmises par le formulaire de contact servent uniquement à répondre à votre demande et à organiser un éventuel rendez-vous. Leadr GmbH ne vend pas vos données personnelles et ne les vendra jamais. Elles sont transmises aux prestataires nécessaires au fonctionnement de ce service, présentés ci-dessous. Envoyer ce formulaire ne vous inscrit à aucune newsletter : cette inscription est volontaire et se fait séparément.",
    'Die über das Kontaktformular übermittelten Angaben dienen ausschliesslich der Beantwortung Ihrer Anfrage und der Organisation eines allfälligen Termins. Die Leadr GmbH verkauft Ihre Personendaten nicht und wird sie nie verkaufen. Sie werden an die Dienstleister übermittelt, die für den Betrieb dieses Dienstes nötig sind und nachstehend genannt werden. Mit dem Absenden dieses Formulars werden Sie für keinen Newsletter angemeldet: Diese Anmeldung ist freiwillig und erfolgt separat.',
    'Information sent through the contact form is used only to respond to your request and arrange a possible meeting. Leadr GmbH does not sell your personal data and never will. It is passed on to the service providers needed to run this service, listed below. Sending this form does not sign you up for any newsletter: subscription is voluntary and done separately.'))
_sub('mentions-legales.html', "Le formulaire est opéré par le service FormSubmit, qui transmet votre message par email à Leadr. Vos données sont conservées le temps nécessaire au traitement de votre demande et à la relation commerciale qui peut en découler.",
  N("Form.taxi, un service de l'entreprise autrichienne wrkt*biz Reinhard Söllradl, reçoit le formulaire et nous le transmet par email. Il enregistre aussi des données techniques : adresse IP, navigateur, date et heure de l'envoi, site d'origine et localisation approximative déduite de l'adresse IP. Ces données servent à recevoir votre demande, à la protéger contre le spam, à nous la transmettre et à la conserver dans notre espace Form.taxi, où elle est supprimée après 30 jours. Form.taxi déclare héberger et traiter ces envois uniquement dans l'Union européenne. Pour en savoir plus :",
    'Form.taxi, ein Dienst des österreichischen Unternehmens wrkt*biz Reinhard Söllradl, nimmt das Formular entgegen und leitet es uns per E-Mail weiter. Der Dienst speichert zudem technische Daten: IP-Adresse, Browser, Datum und Uhrzeit der Sendung, Ursprungswebsite und einen ungefähren Standort, der aus der IP-Adresse abgeleitet wird. Diese Daten dienen dazu, Ihre Anfrage entgegenzunehmen, sie vor Spam zu schützen, sie uns zu übermitteln und sie in unserem Form.taxi-Konto aufzubewahren, wo sie nach 30 Tagen gelöscht wird. Nach eigenen Angaben hostet und verarbeitet Form.taxi diese Sendungen ausschliesslich in der Europäischen Union. Mehr dazu:',
    'Form.taxi, a service of the Austrian company wrkt*biz Reinhard Söllradl, receives the form and forwards it to us by email. It also records technical data: IP address, browser, date and time of the submission, originating website and an approximate location derived from the IP address. This data is used to receive your request, protect it against spam, deliver it to us and keep it in our Form.taxi account, where it is deleted after 30 days. Form.taxi states that it hosts and processes these submissions only within the European Union. Find out more:')
  + _LINK + '</p><p>'
  + N("Google fournit la messagerie qui reçoit votre demande. Cette messagerie est reliée à ChatGPT, un outil d'OpenAI que Leadr utilise pour organiser son activité commerciale. Nos consignes excluent pour le moment les demandes de ce formulaire avant la lecture de leur contenu : une personne de Leadr les lit et les traite. Cette exclusion est une règle de fonctionnement, pas un blocage technique de l'accès. Cal.com gère les rendez-vous pris en ligne et Vercel héberge ce site. Ces prestataires peuvent traiter des données hors de Suisse et de l'Union européenne, notamment aux États-Unis.",
      'Google stellt das E-Mail-Postfach bereit, in dem Ihre Anfrage eingeht. Dieses Postfach ist mit ChatGPT verbunden, einem Tool von OpenAI, das Leadr zur Organisation seiner Geschäftstätigkeit nutzt. Unsere Vorgaben schliessen Anfragen aus diesem Formular derzeit aus, bevor ihr Inhalt gelesen wird: Eine Person von Leadr liest und bearbeitet sie. Dieser Ausschluss ist eine Arbeitsregel und keine technische Zugriffssperre. Cal.com verwaltet die online gebuchten Termine, Vercel hostet diese Website. Diese Dienstleister können Daten ausserhalb der Schweiz und der Europäischen Union bearbeiten, insbesondere in den USA.',
      'Google provides the mailbox that receives your request. This mailbox is connected to ChatGPT, a tool provided by OpenAI that Leadr uses to organise its business activity. Our instructions currently exclude requests from this form before their content is read: a member of the Leadr team reads and handles them. This exclusion is an operating rule, not a technical block on access. Cal.com manages meetings booked online and Vercel hosts this website. These providers may process data outside Switzerland and the European Union, in particular in the United States.')
  + '</p><p>'
  + N('De notre côté, vos données sont conservées le temps nécessaire au traitement de votre demande et à la relation commerciale qui peut en découler.',
      'Bei uns werden Ihre Daten so lange aufbewahrt, wie es für die Bearbeitung Ihrer Anfrage und eine allfällige Geschäftsbeziehung nötig ist.',
      'On our side, your data is kept for as long as needed to handle your request and any business relationship that may follow.'))

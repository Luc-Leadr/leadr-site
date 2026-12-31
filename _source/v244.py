# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.44 (31 déc. 2026)
# Chargé à la fin de build.py, après v243.py (exec). Corrections après relecture des formulaires.
# 1. Aucun envoi sans js/main.js : l'adresse FormSubmit et la marque [LEADR WEB] ne figurent plus dans le HTML,
#    le bouton est inactif au départ. Une adresse de test ne peut donc pas produire une demande non marquée.
# 2. Accord : limité au projet soumis, distinct de la prospection générale.
# 3. Confidentialité : aucune garantie contractuelle affirmée sans vérification. PROJET SOUMIS À VALIDATION JURIDIQUE.

TODAY = '2026-12-31'

_head_v243 = head
def head(title, desc, slug):
    return _head_v243(title, desc, slug).replace('?v=2.43', '?v=2.44')

# ---------------------------------------------------------------- 1 et 2. les deux formulaires
_nojs = ('<noscript><p class="form-msg err">' + N('Ce formulaire a besoin de JavaScript. Écrivez-nous directement à', 'Dieses Formular benötigt JavaScript. Schreiben Sie uns direkt an', 'This form needs JavaScript. Write to us directly at')
         + f' <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></noscript>')
_ok = N("J'accepte que Leadr utilise ces informations pour étudier mon projet, me répondre et suivre cette demande.",
        'Ich bin einverstanden, dass Leadr diese Angaben verwendet, um mein Projekt zu prüfen, mir zu antworten und diese Anfrage weiterzuverfolgen.',
        'I agree that Leadr may use this information to review my project, reply to me and follow up on this request.')
_no = N("Cet accord ne vaut ni pour une newsletter ni pour de la prospection générale.",
        'Diese Einwilligung gilt weder für einen Newsletter noch für allgemeine Werbung.',
        'This does not cover newsletters or general marketing.')
for _slug, _subj in (('contact.html', 'Nouvelle demande entrante'), (PD, 'Prédiagnostic international')):
    _sub(_slug, f' action="https://formsubmit.co/{EMAIL}" method="POST"', ' method="post"')
    _sub(_slug, f'name="_subject" value="[LEADR WEB] {_subj}"', f'name="_subject" value="{_subj}"')
    _sub(_slug, '<button class="btn btn-red btn-lg" type="submit">Envoyer ma demande</button>', _nojs + '<button class="btn btn-red btn-lg" type="submit" disabled>Envoyer ma demande</button>')
    _sub(_slug, "J'accepte que Leadr utilise ces informations pour traiter ma demande et en assurer le suivi commercial.", f'{_ok} <span class="consent-no">{_no}</span>')

# ---------------------------------------------------------------- 3. confidentialité
def _pv(old, new): _sub('mentions-legales.html', old, new)
_pv("Pour lire votre demande et y répondre, évaluer si nos services correspondent à votre projet, organiser un rendez-vous et assurer le suivi commercial de votre dossier. Vos données ne sont ni vendues ni cédées à des tiers pour leur propre usage.",
  N("Pour lire votre demande et y répondre, étudier votre projet, organiser un rendez-vous et suivre cette demande avec vous. Nous ne nous en servons ni pour une newsletter ni pour de la prospection générale : cela demanderait un accord distinct. Leadr ne vend pas vos données.",
    'Um Ihre Anfrage zu lesen und zu beantworten, Ihr Projekt zu prüfen, einen Termin zu organisieren und diese Anfrage mit Ihnen weiterzuverfolgen. Wir verwenden sie weder für einen Newsletter noch für allgemeine Werbung: Dafür wäre eine separate Einwilligung nötig. Leadr verkauft Ihre Daten nicht.',
    'To read and answer your request, review your project, arrange a meeting and follow up on this request with you. We do not use it for newsletters or general marketing: that would require separate consent. Leadr does not sell your data.'))
_pv("Votre accord, donné dans le formulaire, et les démarches que vous nous demandez avant un éventuel contrat. Le suivi commercial repose aussi sur notre intérêt légitime à donner suite à votre projet. Vous pouvez retirer votre accord à tout moment.",
  N("Votre accord, donné dans le formulaire pour le projet que vous nous soumettez, et les démarches que vous nous demandez avant un éventuel contrat. Le suivi de cette demande repose aussi sur notre intérêt légitime à donner suite à votre projet. Vous pouvez retirer votre accord à tout moment.",
    'Ihre Einwilligung im Formular für das Projekt, das Sie uns vorlegen, sowie die Schritte, um die Sie uns vor einem allfälligen Vertrag bitten. Die Weiterverfolgung dieser Anfrage stützt sich auch auf unser berechtigtes Interesse, Ihr Projekt weiterzubegleiten. Sie können Ihre Einwilligung jederzeit widerrufen.',
    'Your agreement, given in the form for the project you submit to us, and the steps you ask us to take before any contract. Following up on this request is also based on our legitimate interest in pursuing your project. You can withdraw your agreement at any time.'))
_pv("FormSubmit transmet le formulaire par email, Google héberge notre messagerie, OpenAI fournit l'outil d'analyse et Supabase héberge notre outil de suivi commercial en Irlande. Cal.com gère les rendez-vous en ligne et Vercel héberge ce site. Certains de ces prestataires peuvent traiter des données hors de Suisse et de l'Espace économique européen, notamment aux États-Unis. Ces transferts sont encadrés par les garanties prévues par la loi, comme les clauses contractuelles types.",
  N("FormSubmit transmet le formulaire par email, Google héberge notre messagerie, OpenAI fournit l'outil d'analyse et Supabase héberge notre outil de suivi commercial en Irlande. Cal.com gère les rendez-vous en ligne et Vercel héberge ce site. Certains de ces prestataires peuvent traiter des données hors de Suisse et de l'Espace économique européen, notamment aux États-Unis.",
    'FormSubmit leitet das Formular per E-Mail weiter, Google hostet unser E-Mail-Postfach, OpenAI stellt das Analysetool bereit und Supabase hostet unser Kundenverwaltungssystem in Irland. Cal.com verwaltet die Online-Termine, Vercel hostet diese Website. Einige dieser Dienstleister können Daten ausserhalb der Schweiz und des Europäischen Wirtschaftsraums bearbeiten, insbesondere in den USA.',
    'FormSubmit forwards the form by email, Google hosts our mailbox, OpenAI provides the analysis tool and Supabase hosts our customer management system in Ireland. Cal.com handles online bookings and Vercel hosts this website. Some of these providers may process data outside Switzerland and the European Economic Area, in particular in the United States.'))

# ---------------------------------------------------------------- 4. numéro de version des scripts, partout le même (cache des navigateurs)
_finish_v243 = finish
def finish(doc, slug, lg):
    return _finish_v243(doc, slug, lg).replace('?v=2.43', '?v=2.44')

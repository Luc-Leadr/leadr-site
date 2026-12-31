# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.42 (31 déc. 2026) · PROJET SOUMIS À VALIDATION JURIDIQUE
# Chargé à la fin de build.py, après v241.py (exec). Pour publier sans ce texte : retirer la ligne v242 de build.py.
# 1. Mentions légales : confidentialité réécrite (traitement des demandes, qualification, suivi commercial, conservation).
# 2. Formulaire : texte d'accord cohérent avec ces finalités, lien direct vers la confidentialité.

TODAY = '2026-12-31'

_head_v241 = head
def head(title, desc, slug):
    return _head_v241(title, desc, slug).replace('?v=2.41', '?v=2.42')

_mail = f' <a href="mailto:{EMAIL}">{EMAIL}</a>.'
_priv = [
    (N('Responsable', 'Verantwortliche Stelle', 'Who is responsible'),
     N("Leadr GmbH, Sternengasse 6, 4051 Bâle, Suisse, est responsable du traitement de vos données. Pour toute question :",
       'Verantwortlich für die Bearbeitung Ihrer Daten ist die Leadr GmbH, Sternengasse 6, 4051 Basel, Schweiz. Bei Fragen:',
       'Leadr GmbH, Sternengasse 6, 4051 Basel, Switzerland, is responsible for processing your data. For any questions:') + _mail),
    (N('Données traitées', 'Bearbeitete Daten', 'Data we process'),
     N("Les informations que vous saisissez dans le formulaire : coordonnées, entreprise, marché visé, nature du projet, message et précisions facultatives. Le formulaire y ajoute une référence, la date d'envoi, la langue et les pages du site utilisées, pour retrouver votre demande et repérer les doublons. Nous conservons aussi nos échanges avec vous. Merci de ne pas nous transmettre de données sensibles.",
       'Die Angaben, die Sie im Formular machen: Kontaktdaten, Unternehmen, Zielmarkt, Art des Projekts, Nachricht und freiwillige Angaben. Das Formular ergänzt eine Referenz, das Sendedatum, die Sprache und die genutzten Seiten der Website, damit wir Ihre Anfrage wiederfinden und doppelte Sendungen erkennen. Wir bewahren auch unseren Austausch mit Ihnen auf. Bitte übermitteln Sie uns keine besonders schützenswerten Daten.',
       'The information you enter in the form: contact details, company, target market, type of project, message and any optional details. The form adds a reference, the submission date, the language and the pages of the website used, so that we can find your request and spot duplicates. We also keep our correspondence with you. Please do not send us any sensitive data.')),
    (N('Pourquoi nous les utilisons', 'Wozu wir sie verwenden', 'Why we use it'),
     N("Pour lire votre demande et y répondre, évaluer si nos services correspondent à votre projet, organiser un rendez-vous et assurer le suivi commercial de votre dossier. Vos données ne sont ni vendues ni cédées à des tiers pour leur propre usage.",
       'Um Ihre Anfrage zu lesen und zu beantworten, zu prüfen, ob unsere Leistungen zu Ihrem Projekt passen, einen Termin zu organisieren und Ihr Anliegen geschäftlich weiterzuverfolgen. Ihre Daten werden weder verkauft noch Dritten für deren eigene Zwecke überlassen.',
       'To read and answer your request, assess whether our services fit your project, arrange a meeting and follow up on your enquiry commercially. Your data is neither sold nor passed on to third parties for their own use.')),
    (N('Sur quelle base', 'Auf welcher Grundlage', 'On what basis'),
     N("Votre accord, donné dans le formulaire, et les démarches que vous nous demandez avant un éventuel contrat. Le suivi commercial repose aussi sur notre intérêt légitime à donner suite à votre projet. Vous pouvez retirer votre accord à tout moment.",
       'Ihre Einwilligung im Formular sowie die Schritte, um die Sie uns vor einem allfälligen Vertrag bitten. Die geschäftliche Weiterverfolgung stützt sich auch auf unser berechtigtes Interesse, Ihr Projekt weiterzubegleiten. Sie können Ihre Einwilligung jederzeit widerrufen.',
       'Your agreement, given in the form, and the steps you ask us to take before any contract. Commercial follow-up is also based on our legitimate interest in pursuing your project. You can withdraw your agreement at any time.')),
    (N("Analyse assistée par intelligence artificielle", 'Analyse mit künstlicher Intelligenz', 'Analysis assisted by artificial intelligence'),
     N("ChatGPT, un outil d'OpenAI, nous aide à résumer et à classer les demandes. Une personne de Leadr valide ce classement avant l'enregistrement de la demande dans notre outil de suivi commercial. Aucune décision vous concernant n'est prise uniquement par un outil automatisé.",
       'ChatGPT, ein Tool von OpenAI, hilft uns, Anfragen zusammenzufassen und einzuordnen. Eine Person von Leadr bestätigt diese Einordnung, bevor die Anfrage in unserem Kundenverwaltungssystem erfasst wird. Keine Entscheidung, die Sie betrifft, wird allein durch ein automatisiertes Tool getroffen.',
       'ChatGPT, a tool provided by OpenAI, helps us summarise and classify requests. A member of the Leadr team approves this classification before the request is recorded in our customer management system. No decision about you is made solely by an automated tool.')),
    (N('Prestataires et pays', 'Dienstleister und Länder', 'Service providers and countries'),
     N("FormSubmit transmet le formulaire par email, Google héberge notre messagerie, OpenAI fournit l'outil d'analyse et Supabase héberge notre outil de suivi commercial en Irlande. Cal.com gère les rendez-vous en ligne et Vercel héberge ce site. Certains de ces prestataires peuvent traiter des données hors de Suisse et de l'Espace économique européen, notamment aux États-Unis. Ces transferts sont encadrés par les garanties prévues par la loi, comme les clauses contractuelles types.",
       'FormSubmit leitet das Formular per E-Mail weiter, Google hostet unser E-Mail-Postfach, OpenAI stellt das Analysetool bereit und Supabase hostet unser Kundenverwaltungssystem in Irland. Cal.com verwaltet die Online-Termine, Vercel hostet diese Website. Einige dieser Dienstleister können Daten ausserhalb der Schweiz und des Europäischen Wirtschaftsraums bearbeiten, insbesondere in den USA. Solche Übermittlungen sind durch die gesetzlich vorgesehenen Garantien abgesichert, etwa durch Standardvertragsklauseln.',
       'FormSubmit forwards the form by email, Google hosts our mailbox, OpenAI provides the analysis tool and Supabase hosts our customer management system in Ireland. Cal.com handles online bookings and Vercel hosts this website. Some of these providers may process data outside Switzerland and the European Economic Area, in particular in the United States. Such transfers are covered by the safeguards provided for by law, such as standard contractual clauses.')),
    (N('Durée de conservation', 'Aufbewahrungsdauer', 'How long we keep it'),
     N("Une demande restée sans suite est réexaminée après 12 mois, puis supprimée si rien ne justifie de la garder. Les données d'un prospect qualifié sont conservées trois ans au maximum après son dernier contact, lorsque cela est justifié. Si vous devenez client, les durées légales s'appliquent.",
       'Eine Anfrage ohne weitere Schritte wird nach 12 Monaten überprüft und gelöscht, wenn nichts ihre Aufbewahrung rechtfertigt. Daten qualifizierter Interessenten werden höchstens drei Jahre nach deren letztem Kontakt aufbewahrt, sofern dies gerechtfertigt ist. Werden Sie Kunde, gelten die gesetzlichen Fristen.',
       'A request that leads no further is reviewed after 12 months, then deleted if there is no reason to keep it. Data on qualified prospects is kept for no more than three years after their last contact, where this is justified. If you become a client, statutory retention periods apply.')),
    (N('Vos droits', 'Ihre Rechte', 'Your rights'),
     N("Vous pouvez demander l'accès à vos données, leur rectification, leur suppression ou leur remise dans un format courant, et vous opposer à leur utilisation. Écrivez à",
       'Sie können Auskunft über Ihre Daten, deren Berichtigung, Löschung oder Herausgabe in einem gängigen Format verlangen und ihrer Verwendung widersprechen. Schreiben Sie an',
       'You can ask to access, correct or delete your data, receive it in a commonly used format, or object to its use. Write to')
     + _mail + '<br>' +
     N("Vous pouvez aussi vous adresser à l'autorité de protection des données : le PFPDT en Suisse, la CNIL en France ou l'autorité de votre pays.",
       'Sie können sich auch an die zuständige Datenschutzbehörde wenden: in der Schweiz an den EDÖB, in Frankreich an die CNIL oder an die Behörde Ihres Landes.',
       'You can also contact the data protection authority: the FDPIC in Switzerland, the CNIL in France or the authority in your country.')),
    (N("Mesure d'audience", 'Besucherstatistik', 'Website statistics'), _new_priv),
]
_b = PAGES['mentions-legales.html']['body']
_i = next(k for k, x in enumerate(_b) if '<h2>Confidentialité.</h2>' in x)
_b[_i] = rows('Vos données', 'Confidentialité.', _priv,
              intro=N('Comment Leadr traite les demandes reçues par ce site. Dernière mise à jour : 31 décembre 2026.',
                      'Wie Leadr die über diese Website eingegangenen Anfragen bearbeitet. Letzte Aktualisierung: 31. Dezember 2026.',
                      'How Leadr handles requests received through this website. Last updated: 31 December 2026.')).replace('<section class="sec', '<section id="confidentialite" class="sec', 1)

_sub('contact.html', "J'accepte que ces informations soient utilisées par Leadr pour répondre à ma demande. <a href=\"mentions-legales.html\">",
     N("J'accepte que Leadr utilise ces informations pour traiter ma demande et en assurer le suivi commercial.",
       'Ich bin einverstanden, dass Leadr diese Angaben verwendet, um meine Anfrage zu bearbeiten und geschäftlich weiterzuverfolgen.',
       'I agree that Leadr may use this information to handle my request and follow up on it commercially.') + ' <a href="mentions-legales.html#confidentialite">')

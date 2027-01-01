# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.33 : marketing externalisé (27 nov. 2026)
# Chargé à la fin de build.py, après v231.py (exec).
# Contenu : page principale « Marketing externalisé » et trois pages de prestation à prix affichés
# (adaptation au marché suisse, page de vente en .ch, podcast filmé), entrée dans le menu Services,
# liens depuis l'accueil, Formats, Vers la Suisse et Entre régions suisses, guide marketing mis à jour,
# « achetez » remplacé par « investissez ».

TODAY = '2026-11-27'

# ---------------------------------------------------------------- textes communs
MK = T("Marketing externalisé", "Ausgelagertes Marketing", "Outsourced marketing")
L_DUR = T("Délai", "Lieferfrist", "Timing")
L_PRICE = T("Prix", "Preis", "Price")
L_HOW = T("Comment ça se passe", "So läuft es ab", "How it works")
L_MORE_MK = T("Découvrir le marketing externalisé", "Ausgelagertes Marketing entdecken", "Discover outsourced marketing")

SV = [
    dict(slug='adaptation-marche-suisse.html', de='anpassung-schweizer-markt.html',
         name=T("Adaptation au marché suisse", "Anpassung an den Schweizer Markt", "Adapting to the Swiss market"),
         line=T("Se faire comprendre.", "Verstanden werden.", "Being understood."),
         dur=T("2 à 3 semaines", "2 bis 3 Wochen", "2 to 3 weeks"),
         price=T("CHF 1 900 HT", "CHF 1’900 exkl. MwSt.", "CHF 1,900 excl. VAT"),
         gets=[T("Un atelier de travail avec votre direction", "Ein Workshop mit Ihrer Geschäftsleitung", "A working session with your management team"),
               T("Une note d'adaptation : discours, prix en CHF, présence locale, références, supports",
                 "Ein Anpassungsbericht: Argumentation, Preise in CHF, lokale Präsenz, Referenzen, Unterlagen",
                 "An adaptation memo: messaging, prices in CHF, local presence, references, materials"),
               T("Un plan d'action concret, par ordre de priorité", "Ein konkreter Massnahmenplan nach Prioritäten", "A practical action plan, in order of priority")]),
    dict(slug='page-de-vente-suisse.html', de='verkaufsseite-schweiz.html',
         name=T("Page de vente en .ch", "Verkaufsseite auf .ch", ".ch sales page"),
         line=T("Se faire choisir.", "Gewählt werden.", "Being chosen."),
         dur=T("3 à 4 semaines", "3 bis 4 Wochen", "3 to 4 weeks"),
         price=T("CHF 2 500 HT", "CHF 2’500 exkl. MwSt.", "CHF 2,500 excl. VAT"),
         gets=[T("Une page dédiée au marché suisse, en français et en allemand", "Eine eigene Seite für den Schweizer Markt, auf Französisch und Deutsch", "A page dedicated to the Swiss market, in French and German"),
               T("Vos preuves, vos prix en CHF et un contact suisse", "Ihre Nachweise, Ihre Preise in CHF und ein Schweizer Kontakt", "Your proof, your prices in CHF and a Swiss contact"),
               T("Une structure pensée pour Google et les moteurs de réponse IA, mise en ligne incluse",
                 "Ein Aufbau für Google und KI-Antwortmaschinen, Aufschaltung inklusive",
                 "A structure built for Google and AI answer engines, going live included")]),
    dict(slug='podcast-filme.html', de='video-podcast.html',
         name=T("Podcast filmé", "Video-Podcast", "Video podcast"),
         line=T("Se faire voir.", "Gesehen werden.", "Being seen."),
         dur=T("Environ deux semaines après le tournage", "Rund zwei Wochen nach dem Dreh", "About two weeks after filming"),
         price=T("CHF 1 900 HT par épisode", "CHF 1’900 exkl. MwSt. pro Episode", "CHF 1,900 excl. VAT per episode"),
         gets=[T("Un épisode audio et vidéo de 45 minutes maximum", "Eine Audio- und Videoepisode von höchstens 45 Minuten", "An audio and video episode of up to 45 minutes"),
               T("6 shorts sous-titrés et 6 posts LinkedIn rédigés", "6 untertitelte Shorts und 6 ausformulierte LinkedIn-Beiträge", "6 subtitled shorts and 6 ready-to-post LinkedIn posts"),
               T("La diffusion dans Leadr Talks, la série de podcasts de Leadr", "Die Veröffentlichung in Leadr Talks, der Podcast-Serie von Leadr", "Publication in Leadr Talks, Leadr's podcast series")]),
]

def sv_cards(mini=False):
    out = ''
    for i, s in enumerate(SV):
        if mini:
            out += (f'<a class="fmt fmt-mini" href="{s["slug"]}"><p class="fmt-n">{i+1:02d}</p><h3>{s["name"]}</h3><p class="fmt-line">{s["line"]}</p>'
                    f'<p class="fmt-dur"><span>{L_PRICE}</span>{s["price"]}</p></a>')
        else:
            lis = ''.join(f'<li>{g}</li>' for g in s['gets'])
            out += (f'<article class="fmt"><p class="fmt-n">{i+1:02d}</p><h3>{s["name"]}</h3><p class="fmt-line">{s["line"]}</p>'
                    f'<p class="fmt-dur"><span>{L_DUR}</span>{s["dur"]}</p><p class="fmt-who"><span>{L_PRICE}</span>{s["price"]}</p>'
                    f'<p class="fmt-get-t">Ce que vous recevez</p><ul class="fmt-get">{lis}</ul>'
                    f'<p class="link-line fmt-link"><a href="{s["slug"]}">En savoir plus</a></p></article>')
    return out

def split_link(k, title, para, href, label, tone=''):
    return (f'<section class="sec {tone}"><div class="wrap split"><div class="split-head"><p class="kicker">{k}</p><h2>{title}</h2></div>'
            f'<div class="split-body prose"><p>{para}</p><p class="link-line"><a href="{href}">{label}</a></p></div></div></section>')

# ---------------------------------------------------------------- page principale
FAQ_MK = [
    (T("Faut-il commander les trois prestations ?", "Muss man alle drei Leistungen bestellen?", "Do I have to order all three services?"),
     T("Non. Chaque prestation se commande seule. Beaucoup d'entreprises gagnent à commencer par l'adaptation au marché suisse, qui éclaire tout le reste.",
       "Nein. Jede Leistung kann einzeln bestellt werden. Oft lohnt es sich, mit der Anpassung an den Schweizer Markt zu beginnen, weil sie alles Weitere klärt.",
       "No. Each service can be ordered on its own. Starting with the adaptation to the Swiss market often pays off, because it sheds light on everything else.")),
    (T("Les prix sont-ils fixes ?", "Sind die Preise fest?", "Are the prices fixed?"),
     T("Oui. Le périmètre de chaque prestation est défini à l'avance, et le prix annoncé est celui que vous payez.",
       "Ja. Der Umfang jeder Leistung ist im Voraus festgelegt, und der angegebene Preis ist der Preis, den Sie bezahlen.",
       "Yes. The scope of each service is set in advance, and the price shown is the price you pay.")),
    (T("En quelle devise facturez-vous ?", "In welcher Währung stellen Sie Rechnung?", "In which currency do you invoice?"),
     T("Toutes nos prestations sont facturées en francs suisses par Leadr GmbH, société suisse. Pour les entreprises établies en France, la facture est émise sans TVA suisse.",
       "Alle Leistungen werden von der Leadr GmbH, einem Schweizer Unternehmen, in Schweizer Franken verrechnet. Für Unternehmen mit Sitz in Frankreich wird die Rechnung ohne Schweizer Mehrwertsteuer ausgestellt.",
       "All our services are invoiced in Swiss francs by Leadr GmbH, a Swiss company. For companies based in France, invoices are issued without Swiss VAT.")),
    (T("Ces prestations conviennent-elles aux entreprises suisses ?", "Eignen sich diese Leistungen auch für Schweizer Unternehmen?", "Are these services suitable for Swiss companies?"),
     T("Oui, en particulier pour se faire connaître de l'autre côté du Röstigraben, en Suisse romande comme en Suisse alémanique.",
       "Ja, insbesondere um auf der anderen Seite des Röstigrabens bekannt zu werden, in der Romandie wie in der Deutschschweiz.",
       "Yes, especially to get known on the other side of the Röstigraben, in French-speaking and German-speaking Switzerland alike.")),
    (T("Combien d'épisodes de podcast prévoir ?", "Wie viele Podcast-Episoden sollte man einplanen?", "How many podcast episodes should we plan?"),
     T("Un épisode fournit un à deux mois de publications sur LinkedIn. Un rythme d'un épisode par trimestre permet de rester visible dans la durée.",
       "Eine Episode liefert Beiträge für ein bis zwei Monate auf LinkedIn. Mit einer Episode pro Quartal bleiben Sie dauerhaft sichtbar.",
       "One episode provides one to two months of LinkedIn posts. One episode per quarter keeps you visible over time.")),
]

PAGES['marketing-externalise.html'] = dict(
    de_slug='ausgelagertes-marketing.html',
    title=T("Marketing externalisé pour la Suisse : adaptation, page de vente, podcast · Leadr",
            "Ausgelagertes Marketing für die Schweiz: Anpassung, Verkaufsseite, Podcast · Leadr",
            "Outsourced marketing for Switzerland: adaptation, sales page, podcast · Leadr"),
    desc=T("Adapter votre offre au marché suisse, créer une page de vente en .ch et produire un podcast filmé pour LinkedIn. Trois prestations à prix affichés, en CHF.",
           "Ihr Angebot an den Schweizer Markt anpassen, eine Verkaufsseite auf .ch erstellen und einen Video-Podcast für LinkedIn produzieren. Drei Leistungen zu festen Preisen in CHF.",
           "Adapt your offer to the Swiss market, build a .ch sales page and produce a video podcast for LinkedIn. Three services with published prices in CHF."),
    body=[
        hero(MK, T("Se faire comprendre, se faire choisir, se faire voir en Suisse.",
                   "In der Schweiz verstanden, gewählt und gesehen werden.",
                   "Be understood, chosen and seen in Switzerland."),
             T("Une offre qui convainc dans votre marché d'origine ne convainc pas automatiquement en Suisse. Nous adaptons votre discours aux codes du pays, nous créons la page qui transforme l'intérêt en prise de contact et nous produisons les contenus qui vous rendent visible auprès des décideurs. Trois prestations claires, à prix affichés, qui se décident vite et se livrent en quelques semaines.",
               "Ein Angebot, das in Ihrem Heimmarkt überzeugt, überzeugt in der Schweiz nicht automatisch. Wir passen Ihre Argumentation an die Gepflogenheiten des Landes an, erstellen die Seite, die aus Interesse eine Kontaktaufnahme macht, und produzieren Inhalte, die Sie bei Entscheidungsträgern sichtbar machen. Drei klare Leistungen zu festen Preisen, schnell entschieden und in wenigen Wochen geliefert.",
               "An offer that convinces in your home market does not automatically convince in Switzerland. We adapt your message to the country's codes, build the page that turns interest into contact, and produce the content that makes you visible to decision-makers. Three clear services with published prices, quick to decide and delivered within a few weeks."),
             [('contact.html', 'Prendre rendez-vous'), ('#prestations', T("Voir les prestations", "Leistungen ansehen", "See the services"))]),
        text(T("Pourquoi", "Warum", "Why"),
             T("Le marketing ne se traduit pas, il se recrée.", "Marketing lässt sich nicht übersetzen, es muss neu gedacht werden.", "Marketing does not translate, it has to be rethought."),
             [T("Traduire un site ou une plaquette ne suffit pas. Un acheteur suisse attend de la sobriété, des preuves concrètes et des références locales plutôt que des promesses. Il compare les prix en francs suisses, cherche un interlocuteur joignable en Suisse et ne décide pas de la même façon à Zurich, à Bâle ou à Lausanne.",
                "Eine Website oder Broschüre zu übersetzen genügt nicht. Schweizer Einkäufer erwarten Zurückhaltung, konkrete Nachweise und lokale Referenzen statt Versprechen. Sie vergleichen Preise in Schweizer Franken, suchen eine in der Schweiz erreichbare Ansprechperson und entscheiden in Zürich, Basel oder Lausanne nicht auf die gleiche Weise.",
                "Translating a website or a brochure is not enough. Swiss buyers expect restraint, concrete proof and local references rather than promises. They compare prices in Swiss francs, look for a contact they can reach in Switzerland, and do not decide the same way in Zurich, Basel or Lausanne."),
              T("Ces différences ne se voient pas depuis l'extérieur, mais elles décident souvent d'une vente. C'est là que nous intervenons, pour les entreprises françaises qui visent la Suisse comme pour les entreprises suisses qui veulent se faire connaître de l'autre côté de la frontière linguistique.",
                "Diese Unterschiede sieht man von aussen nicht, aber sie entscheiden oft über einen Verkauf. Genau hier setzen wir an, für französische Unternehmen, die in die Schweiz wollen, ebenso wie für Schweizer Unternehmen, die auf der anderen Seite der Sprachgrenze bekannt werden möchten.",
                "These differences cannot be seen from the outside, yet they often decide a sale. That is where we come in, for French companies targeting Switzerland and for Swiss companies that want to become known on the other side of the language border."),
              '<a href="marketing-externalise-suisse.html">' + T("Notre guide : adapter sa marque au marché suisse",
                                                                "Unser Leitfaden: die eigene Marke an den Schweizer Markt anpassen (auf Französisch)",
                                                                "Our guide: adapting your brand to the Swiss market (in French)") + '</a>'],
             tone='sec-white'),
        f'''<section class="sec" id="prestations"><div class="wrap">
  <p class="kicker">{T("Trois prestations", "Drei Leistungen", "Three services")}</p><h2 class="w-narrow">{T("Trois prestations, une même logique.", "Drei Leistungen, eine Logik.", "Three services, one logic.")}</h2>
  <p class="intro">{T("Chaque prestation se commande seule. Ensemble, elles couvrent tout le chemin d'un futur client : vous comprendre, vous choisir, vous remarquer.",
                      "Jede Leistung kann einzeln bestellt werden. Zusammen decken sie den ganzen Weg eines künftigen Kunden ab: Sie verstehen, Sie wählen, Sie wahrnehmen.",
                      "Each service can be ordered on its own. Together they cover a future client's whole journey: understanding you, choosing you, noticing you.")}</p>
  <div class="fmts fmts-3">{sv_cards()}</div>
</div></section>''',
        text(T("Le chemin d'un client", "Der Weg eines Kunden", "A client's journey"),
             T("Comment les trois prestations s'enchaînent.", "Wie die drei Leistungen ineinandergreifen.", "How the three services fit together."),
             [T("Un futur client suit toujours le même chemin : il vous remarque, s'intéresse à ce que vous dites, a envie de travailler avec vous, puis passe à l'action. Le podcast et ses contenus créent l'attention. L'adaptation au marché suisse fait que votre message parle vraiment à un interlocuteur suisse. La page de vente apporte la preuve et rend la prise de contact simple.",
                "Ein künftiger Kunde geht immer den gleichen Weg: Er wird auf Sie aufmerksam, interessiert sich für das, was Sie sagen, möchte mit Ihnen arbeiten und wird dann aktiv. Der Podcast und seine Inhalte schaffen Aufmerksamkeit. Die Anpassung an den Schweizer Markt sorgt dafür, dass Ihre Botschaft Schweizer Gesprächspartner wirklich anspricht. Die Verkaufsseite liefert den Nachweis und macht die Kontaktaufnahme einfach.",
                "A future client always follows the same path: they notice you, take an interest in what you say, want to work with you, then take action. The podcast and its content create attention. The adaptation to the Swiss market makes sure your message truly speaks to a Swiss counterpart. The sales page provides the proof and makes getting in touch easy."),
              T("Les décideurs que nous approchons pour vous trouvent ainsi une entreprise visible, compréhensible et crédible. Le marketing prépare le terrain, la mise en relation fait le reste.",
                "So treffen die Entscheidungsträger, die wir für Sie ansprechen, auf ein sichtbares, verständliches und glaubwürdiges Unternehmen. Das Marketing bereitet den Boden, die Kontaktvermittlung erledigt den Rest.",
                "The decision-makers we approach on your behalf then find a company that is visible, understandable and credible. Marketing prepares the ground, introductions do the rest.")]),
        cols(T("Dans toutes les prestations", "Bei allen Leistungen", "In every service"), T("Ce qui ne change jamais.", "Was sich nie ändert.", "What never changes."), [
            (T("Des prix affichés", "Feste Preise", "Published prices"),
             T("Un périmètre fixe et un prix connu à l'avance. Vous savez dans quoi vous investissez, sans devis à attendre.",
               "Ein fester Umfang und ein im Voraus bekannter Preis. Sie wissen, worin Sie investieren, ohne auf eine Offerte zu warten.",
               "A fixed scope and a price known in advance. You know what you are investing in, with no quote to wait for.")),
            (T("Partout en Suisse", "In der ganzen Schweiz", "Across Switzerland"),
             T("En Suisse romande comme en Suisse alémanique, en français comme en allemand. Les tournages ont lieu chez vous ou dans un lieu neutre proche de chez vous.",
               "In der Romandie wie in der Deutschschweiz, auf Französisch wie auf Deutsch. Gedreht wird bei Ihnen oder an einem neutralen Ort in Ihrer Nähe.",
               "In French-speaking and German-speaking Switzerland, in French and in German. Filming takes place at your premises or in a neutral venue near you.")),
            ('Un interlocuteur privilégié',
             T("La même personne suit votre projet, de l'adaptation de votre offre à vos premiers contacts.",
               "Dieselbe Person begleitet Ihr Projekt, von der Anpassung Ihres Angebots bis zu Ihren ersten Kontakten.",
               "The same person follows your project, from adapting your offer to your first contacts.")),
        ], tone='sec-white'),
        faq(T("Marketing externalisé : vos questions.", "Ausgelagertes Marketing: Ihre Fragen.", "Outsourced marketing: your questions."), FAQ_MK), faq_ld(FAQ_MK),
        cta(T("Quelle prestation pour votre entreprise ?", "Welche Leistung passt zu Ihrem Unternehmen?", "Which service suits your company?"),
            T("Un premier rendez-vous pour choisir le bon point de départ.", "Ein Erstgespräch, um den richtigen Ausgangspunkt zu wählen.", "A first meeting to choose the right starting point.")),
    ])

# ---------------------------------------------------------------- adaptation au marché suisse
FAQ_ADAPT = [
    (T("En quoi est-ce différent d'une étude de marché ?", "Worin unterscheidet sich das von einer Marktstudie?", "How is this different from a market study?"),
     T("Une étude de marché mesure un potentiel. L'adaptation vous dit comment vous présenter, quoi changer et par où commencer pour être pris au sérieux par un acheteur suisse.",
       "Eine Marktstudie misst ein Potenzial. Die Anpassung zeigt Ihnen, wie Sie sich präsentieren, was Sie ändern und wo Sie beginnen, damit Schweizer Einkäufer Sie ernst nehmen.",
       "A market study measures potential. The adaptation tells you how to present yourself, what to change and where to start so that Swiss buyers take you seriously.")),
    (T("Faut-il déjà avoir des clients en Suisse ?", "Braucht es bereits Kunden in der Schweiz?", "Do we need to have clients in Switzerland already?"),
     T("Non. La prestation est utile avant une première démarche comme pour relancer une approche qui n'a pas donné de résultats.",
       "Nein. Die Leistung ist vor einem ersten Schritt ebenso nützlich wie für einen Neustart, wenn ein bisheriger Ansatz keine Ergebnisse gebracht hat.",
       "No. The service is useful before a first step, and also to restart an approach that has not delivered results.")),
    (T("Que faire de la note ensuite ?", "Was geschieht danach mit dem Bericht?", "What happens to the memo afterwards?"),
     T("Elle sert de base à la page de vente en .ch et au podcast filmé. Vos équipes peuvent aussi la mettre en œuvre directement.",
       "Er dient als Grundlage für die Verkaufsseite auf .ch und den Video-Podcast. Ihre Teams können ihn auch direkt umsetzen.",
       "It serves as the basis for the .ch sales page and the video podcast. Your teams can also put it into practice directly.")),
    (T("La prestation existe-t-elle pour le marché français ?", "Gibt es diese Leistung auch für den französischen Markt?", "Is this service available for the French market?"),
     T("Oui. Pour une entreprise suisse qui vise la France, nous appliquons la même méthode aux codes et aux acheteurs français.",
       "Ja. Für Schweizer Unternehmen, die Frankreich anvisieren, wenden wir dieselbe Methode auf die französische Geschäftskultur und die französischen Einkäufer an.",
       "Yes. For a Swiss company targeting France, we apply the same method to French business culture and French buyers.")),
]

PAGES['adaptation-marche-suisse.html'] = dict(
    de_slug=SV[0]['de'],
    title=T("Adapter son offre au marché suisse : codes, acheteurs, terrain · Leadr",
            "Angebot an den Schweizer Markt anpassen: Kultur, Einkäufer, Praxis · Leadr",
            "Adapting your offer to the Swiss market: culture, buyers, practice · Leadr"),
    desc=T("Codes culturels, contexte économique, façon dont les acheteurs suisses choisissent : atelier, note d'adaptation et plan d'action. CHF 1 900 HT.",
           "Geschäftskultur, wirtschaftliches Umfeld, Entscheidungswege Schweizer Einkäufer: Workshop, Anpassungsbericht und Massnahmenplan. CHF 1’900 exkl. MwSt.",
           "Business culture, economic context and how Swiss buyers choose: a workshop, an adaptation memo and an action plan. CHF 1,900 excl. VAT."),
    body=[
        hero(MK, T("Adaptation au marché suisse : se faire comprendre avant de vendre.",
                   "Anpassung an den Schweizer Markt: verstanden werden, bevor man verkauft.",
                   "Adapting to the Swiss market: be understood before you sell."),
             T("Votre offre a fait ses preuves dans votre marché d'origine. En Suisse, elle sera jugée avec d'autres critères. Nous vous donnons les clés pour présenter votre entreprise comme un acheteur suisse l'attend, avant d'investir dans une page, une campagne ou une prospection.",
               "Ihr Angebot hat sich in Ihrem Heimmarkt bewährt. In der Schweiz wird es nach anderen Kriterien beurteilt. Wir geben Ihnen die Schlüssel, um Ihr Unternehmen so zu präsentieren, wie es Schweizer Einkäufer erwarten, bevor Sie in eine Seite, eine Kampagne oder die Kundengewinnung investieren.",
               "Your offer has proven itself in your home market. In Switzerland, it will be judged by other criteria. We give you the keys to present your company the way Swiss buyers expect, before you invest in a page, a campaign or prospecting."),
             [('contact.html', 'Prendre rendez-vous'), ('marketing-externalise.html', T("Les trois prestations", "Die drei Leistungen", "The three services"))]),
        rows(T("Ce que nous analysons", "Was wir analysieren", "What we analyse"),
             T("Quatre angles pour lire le marché suisse.", "Vier Blickwinkel auf den Schweizer Markt.", "Four angles to read the Swiss market."), [
            (T("Les codes culturels", "Die Geschäftskultur", "Business culture"),
             T("Sobriété du discours, place de la preuve, rapport au temps, manière de décider, différences entre Suisse romande et Suisse alémanique.",
               "Zurückhaltung in der Argumentation, Stellenwert von Nachweisen, Umgang mit Zeit, Art der Entscheidungsfindung, Unterschiede zwischen Romandie und Deutschschweiz.",
               "Understated messaging, the weight of proof, attitudes to time, how decisions are made, and the differences between French-speaking and German-speaking Switzerland.")),
            (T("Le contexte économique de votre secteur", "Das wirtschaftliche Umfeld Ihrer Branche", "The economic context of your sector"),
             T("Acteurs en place, concurrence locale, régions où concentrer vos efforts, niveau de prix et effet du franc suisse.",
               "Etablierte Anbieter, lokale Konkurrenz, Regionen mit dem grössten Potenzial, Preisniveau und Einfluss des Schweizer Frankens.",
               "Established players, local competition, the regions to focus on, price levels and the effect of the Swiss franc.")),
            (T("La façon dont vos acheteurs choisissent", "Wie Ihre Einkäufer entscheiden", "How your buyers choose"),
             T("Qui décide, sur quels critères, avec quelles références, et ce qui rassure un acheteur face à un fournisseur venu d'ailleurs.",
               "Wer entscheidet, nach welchen Kriterien, mit welchen Referenzen, und was Einkäufern bei einem Lieferanten von ausserhalb Sicherheit gibt.",
               "Who decides, on what criteria, with which references, and what reassures a buyer facing a supplier from elsewhere.")),
            (T("L'approche terrain", "Der Zugang vor Ort", "The approach on the ground"),
             T("Réseaux, associations professionnelles, salons et événements utiles, codes du premier rendez-vous.",
               "Netzwerke, Branchenverbände, nützliche Messen und Anlässe, Gepflogenheiten beim ersten Termin.",
               "Networks, trade associations, useful trade fairs and events, and the codes of a first meeting.")),
        ], tone='sec-white'),
        steps(L_HOW, T("Quatre étapes, deux à trois semaines.", "Vier Schritte, zwei bis drei Wochen.", "Four steps, two to three weeks."), [
            (T("Questionnaire", "Fragebogen", "Questionnaire"),
             T("Quelques questions pour comprendre votre offre, vos clients et vos objectifs.", "Einige Fragen, um Ihr Angebot, Ihre Kunden und Ihre Ziele zu verstehen.", "A few questions to understand your offer, your clients and your goals.")),
            (T("Atelier", "Workshop", "Workshop"),
             T("Un atelier de travail de 2 à 3 heures avec votre direction, en visioconférence ou sur place.", "Ein Workshop von 2 bis 3 Stunden mit Ihrer Geschäftsleitung, per Video oder vor Ort.", "A 2 to 3 hour working session with your management team, by video call or on site.")),
            (T("Analyse", "Analyse", "Analysis"),
             T("L'analyse de votre marché et la rédaction de la note d'adaptation.", "Die Analyse Ihres Marktes und das Verfassen des Anpassungsberichts.", "Analysis of your market and writing of the adaptation memo.")),
            (T("Restitution", "Besprechung", "Debrief"),
             T("Une séance d'une heure pour vous remettre la note et le plan d'action, et répondre à vos questions.", "Eine einstündige Besprechung, um Ihnen Bericht und Massnahmenplan zu übergeben und Ihre Fragen zu beantworten.", "A one-hour session to hand over the memo and the action plan, and answer your questions.")),
        ]),
        cols('Ce que vous recevez', T("Des conclusions que vos équipes peuvent appliquer.", "Ergebnisse, die Ihre Teams umsetzen können.", "Conclusions your teams can act on."), [
            (T("Une note d'adaptation", "Ein Anpassungsbericht", "An adaptation memo"),
             T("Ce qu'il faut changer dans votre discours, vos prix, vos supports, votre présence locale et vos références.",
               "Was sich an Argumentation, Preisen, Unterlagen, lokaler Präsenz und Referenzen ändern muss.",
               "What to change in your messaging, prices, materials, local presence and references.")),
            (T("Un plan d'action", "Ein Massnahmenplan", "An action plan"),
             T("Les premières étapes à engager, par ordre de priorité.", "Die ersten Schritte, nach Priorität geordnet.", "The first steps to take, in order of priority.")),
            (T("Un prix fixe", "Ein Festpreis", "A fixed price"),
             T("CHF 1 900 HT, livré en deux à trois semaines.", "CHF 1’900 exkl. MwSt., geliefert in zwei bis drei Wochen.", "CHF 1,900 excl. VAT, delivered in two to three weeks.")),
        ], tone='sec-white'),
        faq(T("Adaptation au marché suisse : vos questions.", "Anpassung an den Schweizer Markt: Ihre Fragen.", "Adapting to the Swiss market: your questions."), FAQ_ADAPT), faq_ld(FAQ_ADAPT),
        cta(T("Votre offre est-elle prête pour la Suisse ?", "Ist Ihr Angebot bereit für die Schweiz?", "Is your offer ready for Switzerland?"),
            T("Un premier rendez-vous pour voir ce qu'il faut adapter, et par où commencer.", "Ein Erstgespräch, um zu sehen, was anzupassen ist und wo Sie beginnen.", "A first meeting to see what needs adapting, and where to start.")),
    ])

# ---------------------------------------------------------------- page de vente en .ch
FAQ_PAGE = [
    (T("Pourquoi une adresse en .ch ?", "Warum eine .ch-Adresse?", "Why a .ch address?"),
     T("Elle signale immédiatement à un visiteur suisse que votre entreprise s'adresse à lui. La page peut aussi renvoyer vers votre site principal.",
       "Sie zeigt Schweizer Besuchern sofort, dass sich Ihr Unternehmen an sie richtet. Die Seite kann zudem auf Ihre Hauptwebsite verweisen.",
       "It tells a Swiss visitor straight away that your company is speaking to them. The page can also link to your main website.")),
    (T("Dois-je refaire mon site ?", "Muss ich meine Website neu machen?", "Do I need to rebuild my website?"),
     T("Non. La page complète votre site existant et cible uniquement le marché suisse.",
       "Nein. Die Seite ergänzt Ihre bestehende Website und richtet sich ausschliesslich an den Schweizer Markt.",
       "No. The page complements your existing website and targets the Swiss market only.")),
    (T("Qui s'occupe du nom de domaine et de l'hébergement ?", "Wer kümmert sich um Domain und Hosting?", "Who takes care of the domain name and hosting?"),
     T("Ils restent à votre nom et à votre charge. Nous vous aidons à les choisir et à les mettre en place.",
       "Sie laufen auf Ihren Namen und auf Ihre Kosten. Wir helfen Ihnen bei der Auswahl und Einrichtung.",
       "They remain in your name and at your expense. We help you choose and set them up.")),
    (T("Quelles langues sont incluses ?", "Welche Sprachen sind inbegriffen?", "Which languages are included?"),
     T("Le français et l'allemand sont compris dans le prix.", "Französisch und Deutsch sind im Preis inbegriffen.", "French and German are included in the price.")),
]

PAGES['page-de-vente-suisse.html'] = dict(
    de_slug=SV[1]['de'],
    title=T("Page de vente en .ch pour le marché suisse · Leadr", "Verkaufsseite auf .ch für den Schweizer Markt · Leadr", "A .ch sales page for the Swiss market · Leadr"),
    desc=T("Une page dédiée à la Suisse, sur une adresse en .ch, en français et en allemand, avec vos preuves, vos prix en CHF et un contact suisse. CHF 2 500 HT.",
           "Eine eigene Seite für die Schweiz auf einer .ch-Adresse, auf Französisch und Deutsch, mit Ihren Nachweisen, Preisen in CHF und einem Schweizer Kontakt. CHF 2’500 exkl. MwSt.",
           "A page dedicated to Switzerland on a .ch address, in French and German, with your proof, prices in CHF and a Swiss contact. CHF 2,500 excl. VAT."),
    body=[
        hero(MK, T("Page de vente en .ch : se faire choisir par un acheteur suisse.",
                   "Verkaufsseite auf .ch: von Schweizer Einkäufern gewählt werden.",
                   "A .ch sales page: be chosen by Swiss buyers."),
             T("Un décideur suisse qui découvre votre entreprise sur un site pensé pour un autre marché comprend vite qu'il n'est pas votre priorité. Une page dédiée, sur une adresse en .ch, lui montre l'inverse : vous vous adressez à lui, dans ses codes et dans sa langue.",
               "Wer als Schweizer Entscheidungsträger Ihr Unternehmen auf einer Website entdeckt, die für einen anderen Markt gemacht ist, merkt schnell, dass er nicht Ihre Priorität ist. Eine eigene Seite auf einer .ch-Adresse zeigt ihm das Gegenteil: Sie sprechen ihn an, in seiner Geschäftskultur und in seiner Sprache.",
               "A Swiss decision-maker who discovers your company on a website designed for another market soon realises they are not your priority. A dedicated page on a .ch address shows the opposite: you are speaking to them, in their codes and their language."),
             [('contact.html', 'Prendre rendez-vous'), ('marketing-externalise.html', T("Les trois prestations", "Die drei Leistungen", "The three services"))]),
        rows(T("Ce que contient la page", "Was die Seite enthält", "What the page contains"),
             T("Tout ce qu'un acheteur suisse cherche avant de prendre contact.", "Alles, was Schweizer Einkäufer suchen, bevor sie Kontakt aufnehmen.", "Everything a Swiss buyer looks for before getting in touch."), [
            (T("Un message adapté", "Eine angepasste Botschaft", "A tailored message"),
             T("Une accroche et des textes écrits pour un acheteur suisse, en français et en allemand.", "Ein Einstieg und Texte, die für Schweizer Einkäufer geschrieben sind, auf Französisch und Deutsch.", "An opening and copy written for Swiss buyers, in French and German.")),
            (T("Votre offre et vos prix", "Ihr Angebot und Ihre Preise", "Your offer and prices"),
             T("Une présentation claire, avec des prix ou des repères tarifaires en francs suisses.", "Eine klare Darstellung mit Preisen oder Preisangaben in Schweizer Franken.", "A clear presentation, with prices or price guidance in Swiss francs.")),
            (T("Vos preuves", "Ihre Nachweise", "Your proof"),
             T("Références, réalisations, chiffres et témoignages, choisis pour rassurer un acheteur suisse.", "Referenzen, Projekte, Zahlen und Kundenstimmen, ausgewählt, um Schweizer Einkäufern Sicherheit zu geben.", "References, projects, figures and testimonials, chosen to reassure a Swiss buyer.")),
            (T("Un contact suisse", "Ein Schweizer Kontakt", "A Swiss contact"),
             T("Un interlocuteur joignable en Suisse et un formulaire de prise de contact.", "Eine in der Schweiz erreichbare Ansprechperson und ein Kontaktformular.", "A contact person reachable in Switzerland and a contact form.")),
            (T("Des réponses aux objections", "Antworten auf Einwände", "Answers to objections"),
             T("Des questions fréquentes qui lèvent les doutes habituels avant le premier échange.", "Häufige Fragen, die übliche Zweifel vor dem ersten Gespräch ausräumen.", "Frequently asked questions that clear up the usual doubts before the first conversation.")),
            (T("Une page trouvée et citée", "Eine Seite, die gefunden und zitiert wird", "A page that gets found and cited"),
             T("Une structure pensée pour Google et pour les moteurs de réponse IA.", "Ein Aufbau, der für Google und KI-Antwortmaschinen gedacht ist.", "A structure designed for Google and AI answer engines.")),
        ], tone='sec-white'),
        steps(L_HOW, T("Quatre étapes, trois à quatre semaines.", "Vier Schritte, drei bis vier Wochen.", "Four steps, three to four weeks."), [
            (T("Cadrage", "Klärung", "Scoping"),
             T("Un échange pour définir le message, ou la reprise de votre note d'adaptation si vous l'avez déjà.", "Ein Gespräch, um die Botschaft festzulegen, oder die Übernahme Ihres Anpassungsberichts, falls vorhanden.", "A conversation to define the message, or building on your adaptation memo if you already have one.")),
            (T("Rédaction et construction", "Texte und Umsetzung", "Writing and build"),
             T("Les textes en français et en allemand, puis la construction de la page.", "Die Texte auf Französisch und Deutsch, dann der Aufbau der Seite.", "The copy in French and German, then the build of the page.")),
            (T("Validation", "Freigabe", "Approval"),
             T("Vous relisez et validez, avec une série de corrections incluse.", "Sie prüfen und geben frei, eine Korrekturrunde inbegriffen.", "You review and approve, with one round of changes included.")),
            (T("Mise en ligne", "Aufschaltung", "Going live"),
             T("La page est publiée sur votre adresse en .ch.", "Die Seite wird auf Ihrer .ch-Adresse veröffentlicht.", "The page is published on your .ch address.")),
        ]),
        text(T("Bon à savoir", "Gut zu wissen", "Good to know"),
             T("Une page qui complète votre site, sans le remplacer.", "Eine Seite, die Ihre Website ergänzt, nicht ersetzt.", "A page that complements your website, without replacing it."),
             [T("La page de vente vient s'ajouter à votre site existant et cible uniquement le marché suisse. Elle peut renvoyer vers votre site principal pour le reste de votre offre.",
                "Die Verkaufsseite ergänzt Ihre bestehende Website und richtet sich nur an den Schweizer Markt. Für den Rest Ihres Angebots kann sie auf Ihre Hauptwebsite verweisen.",
                "The sales page is added to your existing website and targets the Swiss market only. It can link to your main website for the rest of your offer."),
              T("Le nom de domaine en .ch et l'hébergement restent à votre nom et à votre charge. Nous vous accompagnons dans leur choix et leur mise en place.",
                "Die .ch-Domain und das Hosting laufen auf Ihren Namen und auf Ihre Kosten. Wir begleiten Sie bei Auswahl und Einrichtung.",
                "The .ch domain name and hosting remain in your name and at your expense. We help you choose and set them up."),
              T("Prix fixe : CHF 2 500 HT, versions française et allemande comprises, mise en ligne incluse.",
                "Festpreis: CHF 2’500 exkl. MwSt., französische und deutsche Fassung inbegriffen, Aufschaltung inklusive.",
                "Fixed price: CHF 2,500 excl. VAT, French and German versions and going live included.")],
             tone='sec-white'),
        faq(T("Page de vente en .ch : vos questions.", "Verkaufsseite auf .ch: Ihre Fragen.", ".ch sales page: your questions."), FAQ_PAGE), faq_ld(FAQ_PAGE),
        cta(T("Prêt à présenter votre offre aux acheteurs suisses ?", "Bereit, Ihr Angebot Schweizer Einkäufern zu präsentieren?", "Ready to present your offer to Swiss buyers?"),
            T("Un premier rendez-vous pour définir le message de votre page.", "Ein Erstgespräch, um die Botschaft Ihrer Seite festzulegen.", "A first meeting to define your page's message.")),
    ])

# ---------------------------------------------------------------- podcast filmé
FAQ_POD = [
    (T("Faut-il être à l'aise devant une caméra ?", "Muss man vor der Kamera geübt sein?", "Do we need to be comfortable on camera?"),
     T("Non. Il s'agit d'une conversation, préparée ensemble. Les questions vous guident et le montage ne garde que le meilleur.",
       "Nein. Es ist ein Gespräch, das wir gemeinsam vorbereiten. Die Fragen führen Sie, und im Schnitt bleibt nur das Beste.",
       "No. It is a conversation, prepared together. The questions guide you and the edit keeps only the best.")),
    (T("Combien de temps cela demande-t-il à notre direction ?", "Wie viel Zeit braucht unsere Geschäftsleitung dafür?", "How much time does it take from our management?"),
     T("Une demi-journée : la préparation, puis l'entretien d'environ une heure.", "Einen halben Tag: die Vorbereitung, dann das Gespräch von rund einer Stunde.", "Half a day: the preparation, then an interview of about one hour.")),
    (T("Où se déroule le tournage ?", "Wo findet der Dreh statt?", "Where does the filming take place?"),
     T("Dans vos locaux, votre atelier ou sur votre site, ce qui rend l'entretien plus vivant. À défaut, dans un lieu neutre et facile d'accès.",
       "In Ihren Räumen, Ihrer Werkstatt oder auf Ihrem Gelände, das macht das Gespräch lebendiger. Andernfalls an einem neutralen, gut erreichbaren Ort.",
       "At your offices, workshop or site, which makes the interview more lively. Otherwise, in a neutral and easily accessible venue.")),
    (T("Pouvons-nous relire avant la publication ?", "Können wir vor der Veröffentlichung gegenlesen?", "Can we review before publication?"),
     T("Oui. Vous validez l'épisode, les shorts et les posts, avec une série de corrections incluse.", "Ja. Sie geben Episode, Shorts und Beiträge frei, eine Korrekturrunde inbegriffen.", "Yes. You approve the episode, the shorts and the posts, with one round of changes included.")),
    (T("En quelle langue ?", "In welcher Sprache?", "In which language?"),
     T("En français ou en allemand, selon votre public.", "Auf Französisch oder Deutsch, je nach Ihrem Publikum.", "In French or German, depending on your audience.")),
    (T("Combien d'épisodes prévoir ?", "Wie viele Episoden sollte man einplanen?", "How many episodes should we plan?"),
     T("Un épisode fournit un à deux mois de publications. Un rythme d'un épisode par trimestre permet de rester visible dans la durée.",
       "Eine Episode liefert Beiträge für ein bis zwei Monate. Mit einer Episode pro Quartal bleiben Sie dauerhaft sichtbar.",
       "One episode provides one to two months of posts. One episode per quarter keeps you visible over time.")),
]

PAGES['podcast-filme.html'] = dict(
    de_slug=SV[2]['de'],
    title=T("Podcast filmé pour dirigeants : un épisode, 6 shorts, 6 posts LinkedIn · Leadr",
            "Video-Podcast für Führungskräfte: eine Episode, 6 Shorts, 6 LinkedIn-Beiträge · Leadr",
            "Video podcast for business leaders: one episode, 6 shorts, 6 LinkedIn posts · Leadr"),
    desc=T("Un entretien tourné chez vous, un épisode audio et vidéo de 45 minutes maximum, 6 shorts sous-titrés et 6 posts LinkedIn rédigés. CHF 1 900 HT.",
           "Ein Gespräch, gedreht bei Ihnen, eine Audio- und Videoepisode von höchstens 45 Minuten, 6 untertitelte Shorts und 6 LinkedIn-Beiträge. CHF 1’900 exkl. MwSt.",
           "An interview filmed at your premises, an audio and video episode of up to 45 minutes, 6 subtitled shorts and 6 LinkedIn posts. CHF 1,900 excl. VAT."),
    body=[
        hero(MK, T("Podcast filmé : créer la confiance et rendre votre savoir-faire visible.",
                   "Video-Podcast: Vertrauen schaffen und Ihr Fachwissen sichtbar machen.",
                   "Video podcast: build trust and make your know-how visible."),
             T("Votre direction connaît son métier mieux que personne, mais manque de temps pour le montrer. En un entretien, nous en tirons un podcast et des contenus prêts à publier : de quoi créer la confiance, montrer votre savoir-faire et donner de la matière à vos équipes commerciales pendant des semaines.",
               "Ihre Geschäftsleitung kennt ihr Handwerk wie niemand sonst, hat aber kaum Zeit, es zu zeigen. Aus einem einzigen Gespräch machen wir einen Podcast und veröffentlichungsfertige Inhalte: um Vertrauen zu schaffen, Ihr Fachwissen zu zeigen und Ihrem Vertrieb wochenlang Material zu liefern.",
               "Your management knows its business better than anyone, but lacks the time to show it. From a single interview, we create a podcast and ready-to-publish content: enough to build trust, show your know-how and give your sales teams material for weeks."),
             [('contact.html', 'Prendre rendez-vous'), ('marketing-externalise.html', T("Les trois prestations", "Die drei Leistungen", "The three services"))]),
        rows(T("Pourquoi ce format", "Warum dieses Format", "Why this format"),
             T("Plus convaincant qu'une brochure.", "Überzeugender als eine Broschüre.", "More convincing than a brochure."), [
            (T("De la confiance", "Vertrauen", "Trust"),
             T("Un dirigeant qui parle de son métier, de ses projets et de ses clients inspire plus confiance qu'un argumentaire écrit.",
               "Eine Führungskraft, die über ihr Handwerk, ihre Projekte und ihre Kunden spricht, schafft mehr Vertrauen als jede schriftliche Argumentation.",
               "A business leader talking about their work, projects and clients inspires more trust than any written pitch.")),
            (T("Un savoir-faire visible", "Sichtbares Fachwissen", "Visible know-how"),
             T("Vos compétences prennent un visage et une voix, sur LinkedIn comme sur votre site.", "Ihre Kompetenzen bekommen ein Gesicht und eine Stimme, auf LinkedIn wie auf Ihrer Website.", "Your skills gain a face and a voice, on LinkedIn and on your website.")),
            (T("De la matière pour vos ventes", "Material für Ihren Vertrieb", "Material for your sales"),
             T("Vos équipes commerciales disposent d'extraits et de citations à partager avec leurs prospects.", "Ihr Vertrieb erhält Ausschnitte und Zitate, die er mit potenziellen Kunden teilen kann.", "Your sales teams get clips and quotes to share with their prospects.")),
        ], tone='sec-white'),
        cols('Ce que vous recevez', T("Un entretien, deux mois de contenus.", "Ein Gespräch, zwei Monate Inhalte.", "One interview, two months of content."), [
            (T("Un épisode audio", "Eine Audio-Episode", "An audio episode"),
             T("Prêt pour les plateformes de podcast, de 45 minutes maximum.", "Bereit für Podcast-Plattformen, höchstens 45 Minuten lang.", "Ready for podcast platforms, up to 45 minutes long.")),
            (T("Un épisode vidéo", "Eine Video-Episode", "A video episode"),
             T("Le même entretien filmé en 4K, à utiliser sur votre site et vos réseaux.", "Dasselbe Gespräch in 4K gefilmt, für Ihre Website und Ihre Netzwerke.", "The same interview filmed in 4K, for your website and social networks.")),
            (T("6 shorts sous-titrés", "6 untertitelte Shorts", "6 subtitled shorts"),
             T("Les moments forts de l'entretien, au format vertical.", "Die stärksten Momente des Gesprächs, im Hochformat.", "The highlights of the interview, in vertical format.")),
            (T("6 posts LinkedIn", "6 LinkedIn-Beiträge", "6 LinkedIn posts"),
             T("Un post rédigé pour chaque short, prêt à publier.", "Ein ausformulierter Beitrag zu jedem Short, bereit zur Veröffentlichung.", "A written post for each short, ready to publish.")),
            (T("Photo et transcription", "Foto und Transkript", "Photo and transcript"),
             T("Une photo de l'invité tirée de la vidéo et la transcription complète de l'entretien.", "Ein Foto des Gastes aus dem Video und das vollständige Transkript des Gesprächs.", "A photo of the guest taken from the video and the full transcript of the interview.")),
            (T("Leadr Talks", "Leadr Talks", "Leadr Talks"),
             T("La diffusion de l'épisode dans Leadr Talks, la série de podcasts de Leadr, en plus de vos propres canaux.",
               "Die Veröffentlichung der Episode in Leadr Talks, der Podcast-Serie von Leadr, zusätzlich zu Ihren eigenen Kanälen.",
               "Publication of the episode in Leadr Talks, Leadr's podcast series, in addition to your own channels.")),
        ], intro=T("CHF 1 900 HT par épisode, prix fixe.", "CHF 1’900 exkl. MwSt. pro Episode, Festpreis.", "CHF 1,900 excl. VAT per episode, fixed price.")),
        steps(L_HOW, T("Quatre étapes, de la préparation à la diffusion.", "Vier Schritte, von der Vorbereitung bis zur Veröffentlichung.", "Four steps, from preparation to publication."), [
            (T("Préparation", "Vorbereitung", "Preparation"),
             T("Un échange de 30 minutes pour choisir les sujets et l'angle de l'entretien.", "Ein Gespräch von 30 Minuten, um die Themen und den Blickwinkel festzulegen.", "A 30-minute conversation to choose the topics and the angle of the interview.")),
            (T("Tournage", "Dreh", "Filming"),
             T("Environ une heure d'entretien, chez vous ou dans un lieu neutre, filmé en 4K avec deux caméras.", "Rund eine Stunde Gespräch, bei Ihnen oder an einem neutralen Ort, in 4K mit zwei Kameras gefilmt.", "About an hour of interview, at your premises or in a neutral venue, filmed in 4K with two cameras.")),
            (T("Montage et contenus", "Schnitt und Inhalte", "Editing and content"),
             T("L'épisode audio et vidéo, livré environ deux semaines après le tournage, puis les shorts et les posts LinkedIn.", "Die Audio- und Videoepisode, rund zwei Wochen nach dem Dreh geliefert, danach die Shorts und die LinkedIn-Beiträge.", "The audio and video episode, delivered about two weeks after filming, followed by the shorts and LinkedIn posts.")),
            (T("Validation et diffusion", "Freigabe und Veröffentlichung", "Approval and publishing"),
             T("Vous validez l'ensemble, avec une série de corrections incluse, puis l'épisode est publié sur vos canaux et dans Leadr Talks.", "Sie geben alles frei, eine Korrekturrunde inbegriffen, dann wird die Episode auf Ihren Kanälen und in Leadr Talks veröffentlicht.", "You approve everything, with one round of changes included, then the episode is published on your channels and in Leadr Talks.")),
        ], tone='sec-white'),
        text(T("D'autres formats", "Weitere Formate", "Other formats"),
             T("Témoignages clients et séries par secteur, sur demande.", "Kundenstimmen und Branchenserien auf Anfrage.", "Client testimonials and sector series, on request."),
             [T("Un client qui raconte le problème qu'il avait, pourquoi il a choisi votre entreprise et ce qui fonctionne mieux aujourd'hui convainc souvent davantage qu'une plaquette. Nous pouvons aussi construire une série consacrée à un secteur, qui réunit plusieurs acteurs d'une même filière.",
                "Ein Kunde, der erzählt, welches Problem er hatte, warum er sich für Ihr Unternehmen entschieden hat und was heute besser funktioniert, überzeugt oft mehr als eine Broschüre. Wir können auch eine Serie zu einer Branche aufbauen, die mehrere Akteure eines Fachgebiets zusammenbringt.",
                "A client who explains the problem they had, why they chose your company and what works better today is often more convincing than a brochure. We can also build a series dedicated to a sector, bringing together several players from the same industry."),
              T("Ces formats sont réalisés sur demande, avec un devis adapté.", "Diese Formate setzen wir auf Anfrage um, mit einer passenden Offerte.", "These formats are produced on request, with a tailored quote.")]),
        faq(T("Podcast filmé : vos questions.", "Video-Podcast: Ihre Fragen.", "Video podcast: your questions."), FAQ_POD, tone='sec-white'), faq_ld(FAQ_POD),
        cta(T("Votre savoir-faire mérite d'être vu.", "Ihr Fachwissen verdient es, gesehen zu werden.", "Your know-how deserves to be seen."),
            T("Un premier rendez-vous pour choisir les sujets de votre premier épisode.", "Ein Erstgespräch, um die Themen Ihrer ersten Episode zu wählen.", "A first meeting to choose the topics of your first episode.")),
    ])

# ---------------------------------------------------------------- navigation, fil d'Ariane, balisage
MK_PAGES = ['marketing-externalise.html'] + [s['slug'] for s in SV]
SERVICES.insert(1, ('marketing-externalise.html', MK))
BC_LABEL['marketing-externalise.html'] = MK
for _s in SV:
    BC_LABEL[_s['slug']] = _s['name']
    PARENT[_s['slug']] = 'marketing-externalise.html'
for _s in MK_PAGES:
    SERVICE_PAGES[_s] = ('CH', 'FR')
FOOT = FOOT.replace('<li><a href="formats.html">Formats d\'intervention</a></li>',
                    '<li><a href="formats.html">Formats d\'intervention</a></li><li><a href="marketing-externalise.html">' + MK + '</a></li>', 1)

PRICE = {'adaptation-marche-suisse.html': '1900', 'page-de-vente-suisse.html': '2500', 'podcast-filme.html': '1900'}
_seo_ld_v231 = seo_ld
def seo_ld(slug, lg, doc=''):
    out = _seo_ld_v231(slug, lg, doc)
    if slug not in PRICE: return out
    def add_offer(m):
        d = json.loads(m.group(1))
        if d.get('@type') == 'Service':
            d['offers'] = {"@type": "Offer", "price": PRICE[slug], "priceCurrency": "CHF", "url": url(slug, lg),
                           "priceSpecification": {"@type": "PriceSpecification", "price": PRICE[slug], "priceCurrency": "CHF", "valueAddedTaxIncluded": False}}
        return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', add_offer, out)

# ---------------------------------------------------------------- « achetez » devient « investissez »
_old_h1 = "Vous savez ce que vous achetez, avant de vous engager."
_new_h1 = T("Vous savez dans quoi vous investissez, avant de vous engager.",
            "Sie wissen, worin Sie investieren, bevor Sie sich verpflichten.",
            "You know what you are investing in before you commit.")
_old_in = "Du diagnostic à l'implantation, chaque format a un périmètre, une durée et des livrables clairs. Vous savez ce que vous achetez avant de vous engager."
_new_in = T("Du diagnostic à l'implantation, chaque format a un périmètre, une durée et des livrables clairs. Vous savez dans quoi vous investissez avant de vous engager.",
            "Von der Marktanalyse bis zur Gründung vor Ort hat jede Mandatsform einen klaren Umfang, eine klare Dauer und klar definierte Ergebnisse. Sie wissen, worin Sie investieren, bevor Sie sich festlegen.",
            "From market diagnosis to local set-up, each format has a clear scope, duration and set of deliverables. You know what you are investing in before you commit.")
for _s in PAGES:
    PAGES[_s]['body'] = [x.replace(_old_h1, _new_h1).replace(_old_in, _new_in) for x in PAGES[_s]['body']]

# ---------------------------------------------------------------- liens depuis les pages existantes
# Formats d'intervention : encart avant la FAQ
_b = PAGES['formats.html']['body']
_i = next(k for k, x in enumerate(_b) if "Formats d'intervention : vos questions." in x)
_b.insert(_i, split_link(T("Un premier pas à prix fixe", "Ein erster Schritt zum Festpreis", "A fixed-price first step"),
                         T("Besoin d'un premier pas plus léger ?", "Lieber mit einem kleineren Schritt beginnen?", "Looking for a lighter first step?"),
                         T("Nos prestations de marketing externalisé se décident vite et se livrent en quelques semaines : adaptation au marché suisse, page de vente en .ch et podcast filmé, à prix affichés.",
                           "Unsere Leistungen im ausgelagerten Marketing sind schnell entschieden und in wenigen Wochen geliefert: Anpassung an den Schweizer Markt, Verkaufsseite auf .ch und Video-Podcast, zu festen Preisen.",
                           "Our outsourced marketing services are quick to decide and delivered within a few weeks: adapting to the Swiss market, a .ch sales page and a video podcast, with published prices."),
                         'marketing-externalise.html', L_MORE_MK))

# Accueil : bloc après les formats d'intervention
_h = PAGES['index.html']['body']
_i = next(k for k, x in enumerate(_h) if 'id="formats"' in x)
_h.insert(_i + 1, f'''<section class="sec" id="marketing"><div class="wrap">
  <p class="kicker">{MK}</p><h2 class="w-narrow">{T("Se faire comprendre, se faire choisir, se faire voir.", "Verstanden, gewählt und gesehen werden.", "Be understood, chosen and seen.")}</h2>
  <p class="intro">{T("Trois prestations à prix affichés pour préparer le terrain avant la prospection : adapter votre offre, créer votre page suisse et rendre votre savoir-faire visible.",
                      "Drei Leistungen zu festen Preisen, um den Boden vor der Kundengewinnung zu bereiten: Ihr Angebot anpassen, Ihre Schweizer Seite erstellen und Ihr Fachwissen sichtbar machen.",
                      "Three services with published prices to prepare the ground before prospecting: adapting your offer, creating your Swiss page and making your know-how visible.")}</p>
  <div class="fmts fmts-mini fmts-3">{sv_cards(True)}</div>
  <p class="link-line"><a href="marketing-externalise.html">{L_MORE_MK}</a></p>
</div></section>''')

# Vers la Suisse : bloc après la distribution
_b = PAGES['vers-la-suisse.html']['body']
_i = next(k for k, x in enumerate(_b) if 'distributeur-suisse.html">Comment trouver un distributeur en Suisse' in x)
_b.insert(_i + 1, split_link(MK, T("Préparer le terrain avant de prospecter.", "Den Boden bereiten, bevor Sie Kunden ansprechen.", "Prepare the ground before prospecting."),
                             T("Avant d'approcher des acheteurs suisses, votre offre doit parler leur langue et répondre à leurs attentes. Nous adaptons votre discours, créons votre page de vente en .ch et rendons votre savoir-faire visible, à prix affichés.",
                               "Bevor Sie Schweizer Einkäufer ansprechen, muss Ihr Angebot ihre Sprache sprechen und ihren Erwartungen entsprechen. Wir passen Ihre Argumentation an, erstellen Ihre Verkaufsseite auf .ch und machen Ihr Fachwissen sichtbar, zu festen Preisen.",
                               "Before approaching Swiss buyers, your offer must speak their language and meet their expectations. We adapt your messaging, build your .ch sales page and make your know-how visible, with published prices."),
                             'marketing-externalise.html', L_MORE_MK, tone='sec-white'))

# Entre régions suisses : bloc avant la FAQ
_b = PAGES['entre-regions-suisses.html']['body']
_i = next(k for k, x in enumerate(_b) if 'Franchir le Röstigraben : vos questions.' in x)
_b.insert(_i, split_link(MK, T("Se faire connaître de l'autre côté du Röstigraben.", "Auf der anderen Seite des Röstigrabens bekannt werden.", "Getting known on the other side of the Röstigraben."),
                         T("Une page de vente dans la langue de l'autre région et des contenus vidéo en français ou en allemand : nos prestations de marketing externalisé vous aident à franchir la frontière linguistique.",
                           "Eine Verkaufsseite in der Sprache der anderen Region und Videoinhalte auf Französisch oder Deutsch: Unsere Leistungen im ausgelagerten Marketing helfen Ihnen, die Sprachgrenze zu überwinden.",
                           "A sales page in the other region's language and video content in French or German: our outsourced marketing services help you cross the language border."),
                         'marketing-externalise.html', L_MORE_MK))

# ---------------------------------------------------------------- guide marketing : date et page régénérée
ART['marketing-externalise-suisse.html'].update(mod=TODAY, date='27 novembre 2026')
PAGES['marketing-externalise-suisse.html']['body'] = _article_html(ART['marketing-externalise-suisse.html'])

# ---------------------------------------------------------------- traductions et version des fichiers de style
for _l in ('de', 'en'):
    TR[_l].update(TR_ADD[_l])

_head_v232 = head
def head(title, desc, slug):
    return _head_v232(title, desc, slug).replace('?v=2.32', '?v=2.33')

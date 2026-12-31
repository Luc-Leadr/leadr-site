# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.43 (31 déc. 2026)
# Chargé à la fin de build.py, après v242.py (exec).
# Prédiagnostic international : neuf questions, une orientation argumentée, sans email ni service externe.
# 1. Contenu et règles de calcul (points et arguments par réponse). Le moteur est dans js/prediagnostic.js.
# 2. Page « prediagnostic.html » (FR, DE, EN), avec formulaire d'envoi volontaire (objet et format distincts).
# 3. Accès : ouverture de l'accueil, bandeau de l'accueil, menu Services, pied de page.
# Toutes les règles sont publiques et fixes : aucune intelligence artificielle, aucune clé, aucun appel extérieur.

TODAY = '2026-12-31'

_head_v242 = head
def head(title, desc, slug):
    return _head_v242(title, desc, slug).replace('?v=2.42', '?v=2.43')

PD = 'prediagnostic.html'
def L3(fr, de, en): return {'fr': fr, 'de': de, 'en': en}

# ---------------------------------------------------------------- 1. approches
# D diagnostic, R distributeurs, C développement commercial externalisé, A adaptation de l'offre, I implantation progressive
PD_APP = {
 'D': dict(val='Diagnostic de marché', name=L3('Diagnostic de marché', 'Marktanalyse', 'Market diagnosis'),
   desc=L3("Vérifier si votre offre a sa place sur ce marché, face à quels concurrents et par où commencer, avant d'engager un budget commercial.",
           'Klären, ob Ihr Angebot in diesem Markt einen Platz hat, gegen welche Konkurrenz und wo Sie anfangen, bevor Sie ein Vertriebsbudget einsetzen.',
           'Check whether your offer has a place in this market, against which competitors and where to start, before committing a sales budget.'),
   step=L3("Réunir vos chiffres de vente, vos prix et vos trois concurrents principaux.", 'Verkaufszahlen, Preise und die drei wichtigsten Konkurrenten zusammenstellen.', 'Gather your sales figures, your prices and your three main competitors.'),
   link=L3("Voir les formats d'intervention", 'Mandatsformen ansehen', 'See how we work'), to=dict(ch='formats.html', fr='formats.html', reg='formats.html', nd='formats.html')),
 'R': dict(val='Recherche de distributeurs', name=L3('Recherche de distributeurs', 'Suche nach Vertriebspartnern', 'Finding distributors'),
   desc=L3("Confier la vente à un partenaire déjà installé, qui connaît les acheteurs et assure le suivi sur place.",
           'Den Verkauf einem etablierten Partner anvertrauen, der die Einkäufer kennt und die Betreuung vor Ort übernimmt.',
           'Entrust sales to an established partner who knows the buyers and provides local follow-up.'),
   step=L3("Définir ce que vous attendez d'un distributeur : territoire, stock, service après-vente et marge.", 'Festlegen, was Sie von einem Vertriebspartner erwarten: Gebiet, Lager, Kundendienst und Marge.', 'Define what you expect from a distributor: territory, stock, after-sales service and margin.'),
   link=L3('Voir notre démarche distributeurs', 'Unser Vorgehen ansehen', 'See our distributor approach'), to=dict(ch='distributeur-suisse.html', fr='distributeur-france.html', reg='distributeur-suisse.html', nd='formats.html')),
 'C': dict(val='Développement commercial externalisé', name=L3('Développement commercial externalisé', 'Ausgelagerter Vertriebsaufbau', 'Outsourced business development'),
   desc=L3("Une équipe présente sur le marché identifie les décideurs, prépare chaque approche et fait avancer vos ventes, sans recrutement local.",
           'Ein Team vor Ort ermittelt die Entscheidungsträger, bereitet jede Ansprache vor und bringt Ihren Verkauf voran, ohne dass Sie lokal Personal einstellen.',
           'A team in the market identifies decision-makers, prepares each approach and moves your sales forward, with no local hiring.'),
   step=L3("Décrire votre client idéal et choisir deux références parlantes.", 'Ihren Wunschkunden beschreiben und zwei aussagekräftige Referenzen auswählen.', 'Describe your ideal client and choose two telling references.'),
   link=L3("Voir les formats d'intervention", 'Mandatsformen ansehen', 'See how we work'), to=dict(ch='formats.html', fr='formats.html', reg='formats.html', nd='formats.html')),
 'A': dict(val="Adaptation de l'offre au marché local", name=L3("Adaptation de l'offre au marché local", 'Anpassung des Angebots an den lokalen Markt', 'Adapting the offer to the local market'),
   desc=L3("Mettre votre offre, vos prix et votre discours en accord avec les règles et les habitudes d'achat du pays, avant de contacter des clients.",
           'Angebot, Preise und Botschaft auf die Regeln und Kaufgewohnheiten des Landes abstimmen, bevor Sie Kunden ansprechen.',
           "Bring your offer, prices and message into line with the country's rules and buying habits before contacting clients."),
   step=L3("Lister les normes, certificats et documents que vous possédez déjà.", 'Vorhandene Normen, Zertifikate und Unterlagen auflisten.', 'List the standards, certificates and documents you already have.'),
   link=L3('En savoir plus', 'Mehr erfahren', 'Learn more'), to=dict(ch='adaptation-marche-suisse.html', fr='vers-la-france.html', reg='entre-regions-suisses.html', nd='formats.html')),
 'I': dict(val='Implantation progressive', name=L3('Implantation progressive', 'Schrittweise Gründung vor Ort', 'Phased local set-up'),
   desc=L3("Installer une présence locale par étapes, à mesure que vos ventes la justifient : société, banque, équipe, direction.",
           'Schritt für Schritt eine Präsenz vor Ort aufbauen, sobald Ihr Umsatz sie rechtfertigt: Gesellschaft, Bank, Team, Leitung.',
           'Build a local presence in stages, as your sales justify it: company, bank, team, management.'),
   step=L3("Chiffrer les ventes déjà réalisées sur place et les coûts fixes que vous pouvez porter.", 'Den vor Ort bereits erzielten Umsatz und die tragbaren Fixkosten beziffern.', 'Put figures on your existing local sales and the fixed costs you can carry.'),
   link=L3("Voir l'implantation", 'Firmengründung ansehen', 'See company set-up'), to=dict(ch='implantation.html', fr='implantation.html', reg='implantation.html', nd='implantation.html')),
}

# ---------------------------------------------------------------- questions
# Option : (code, valeur transmise, libellés, {approche: points ou (points, argument)}, origines pour lesquelles l'option est masquée)
def O(code, val, lab, w=None, hide=''): return dict(k=code, v=val, lab=lab, w=w or {}, hide=hide)
PD_Q = [
 dict(id='pd_pays_origine', max=1, short=L3("Pays d'origine", 'Herkunftsland', 'Home country'), q=L3('Où se trouve votre entreprise ?', 'Wo hat Ihr Unternehmen seinen Sitz?', 'Where is your company based?'), o=[
  O('fr', 'France', L3('France', 'Frankreich', 'France')),
  O('ro', 'Suisse romande', L3('Suisse romande', 'Romandie', 'French-speaking Switzerland')),
  O('al', 'Suisse alémanique ou Tessin', L3('Suisse alémanique ou Tessin', 'Deutschschweiz oder Tessin', 'German-speaking Switzerland or Ticino')),
  O('eu', "Autre pays d'Europe", L3("Autre pays d'Europe", 'Anderes europäisches Land', 'Another European country')),
  O('ho', "Pays hors d'Europe", L3("Pays hors d'Europe", 'Land ausserhalb Europas', 'A country outside Europe'))]),
 dict(id='pd_marche_cible', max=1, short=L3('Marché ciblé', 'Zielmarkt', 'Target market'), q=L3('Quel marché visez-vous en priorité ?', 'Welchen Markt haben Sie vorrangig im Blick?', 'Which market is your priority?'), o=[
  O('t_ro', 'Suisse romande', L3('Suisse romande', 'Romandie', 'French-speaking Switzerland'), hide='ro'),
  O('t_al', 'Suisse alémanique', L3('Suisse alémanique', 'Deutschschweiz', 'German-speaking Switzerland'), hide='al'),
  O('t_ch', 'Toute la Suisse', L3('Toute la Suisse', 'Die ganze Schweiz', 'All of Switzerland'), hide='ro al'),
  O('t_fr', 'France', L3('France', 'Frankreich', 'France'), hide='fr'),
  O('t_au', 'Autre marché', L3('Un autre marché', 'Einen anderen Markt', 'Another market'), {'D': 1}),
  O('t_nd', 'Pas encore défini', L3('Pas encore défini', 'Noch offen', 'Not decided yet'), {'D': (4, L3("Votre marché n'est pas encore choisi : comparer les options évite de disperser vos efforts.", 'Ihr Zielmarkt steht noch nicht fest: Ein Vergleich verhindert, dass Sie sich verzetteln.', 'Your target market is still open: comparing the options keeps you from spreading your efforts too thin.'))})]),
 dict(id='pd_secteur', max=1, short=L3("Secteur d'activité", 'Branche', 'Sector'), q=L3("Quel est votre secteur d'activité ?", 'In welcher Branche sind Sie tätig?', 'What sector are you in?'), o=[
  O('ind', 'Industrie et équipements', L3('Industrie et équipements', 'Industrie und Anlagen', 'Industry and equipment'), {'R': (2, L3("Les équipements se vendent souvent par des distributeurs spécialisés, qui assurent aussi le service sur place.", 'Anlagen werden oft über spezialisierte Vertriebspartner verkauft, die auch den Service vor Ort übernehmen.', 'Equipment is often sold through specialised distributors, who also provide local service.')), 'A': 1}),
  O('tec', 'Technologies et logiciels', L3('Technologies et logiciels', 'Technologie und Software', 'Technology and software'), {'C': (2, L3("Une offre technologique se vend par des échanges directs avec les décideurs.", 'Technologische Angebote verkaufen sich im direkten Gespräch mit den Entscheidungsträgern.', 'Technology offers sell through direct discussions with decision-makers.'))}),
  O('tra', 'Transport et logistique', L3('Transport et logistique', 'Transport und Logistik', 'Transport and logistics'), {'C': 1, 'D': 1}),
  O('ser', 'Services aux entreprises', L3('Services aux entreprises', 'Unternehmensdienstleistungen', 'Business services'), {'C': (2, L3("Un service se vend sur la confiance : des contacts bien choisis comptent plus que le volume.", 'Dienstleistungen leben vom Vertrauen: Gut gewählte Kontakte zählen mehr als ihre Anzahl.', 'Services sell on trust: well-chosen contacts matter more than volume.')), 'R': -3}),
  O('con', 'Biens de consommation', L3('Biens de consommation', 'Konsumgüter', 'Consumer goods'), {'R': (3, L3("Les biens de consommation atteignent plus vite les points de vente avec un partenaire déjà référencé.", 'Konsumgüter erreichen die Verkaufsstellen leichter mit einem bereits gelisteten Partner.', 'Consumer goods reach points of sale more easily with a partner who is already listed.'))}),
  O('reg', 'Activité réglementée', L3('Activité réglementée (santé, droit, finance, construction)', 'Reglementierte Tätigkeit (Gesundheit, Recht, Finanzen, Bau)', 'Regulated activity (health, law, finance, construction)'), {'A': (5, L3("Votre activité est encadrée par des règles nationales : les vérifier passe avant toute démarche commerciale.", 'Ihre Tätigkeit unterliegt nationalen Vorschriften: Diese zu prüfen kommt vor jeder Kundenansprache.', 'Your activity is governed by national rules: checking them comes before any sales effort.')), 'D': 2, 'R': -3}),
  O('aut', 'Autre secteur', L3('Autre secteur', 'Andere Branche', 'Another sector'), {'D': 1})]),
 dict(id='pd_experience', max=1, short=L3("Expérience à l'international", 'Internationale Erfahrung', 'International experience'), q=L3("Où en êtes-vous à l'international ?", 'Wie weit sind Sie international?', 'How far along are you internationally?'), o=[
  O('e0', "Aucune vente à l'étranger", L3("Aucune vente à l'étranger", 'Noch keine Verkäufe im Ausland', 'No sales abroad yet'), {'D': (3, L3("C'est votre premier marché étranger : mieux vaut tester les hypothèses avant d'investir.", 'Es ist Ihr erster Auslandsmarkt: Annahmen sollten geprüft werden, bevor Sie investieren.', 'This is your first foreign market: it is better to test your assumptions before investing.'))}),
  O('e1', 'Ventes ponctuelles', L3('Quelques ventes ponctuelles', 'Einzelne Verkäufe', 'A few one-off sales'), {'D': 1, 'C': (1, L3("Vos premières ventes à l'étranger donnent une base pour approcher des décideurs.", 'Ihre ersten Auslandsverkäufe sind eine Grundlage, um Entscheidungsträger anzusprechen.', 'Your first sales abroad give you a basis for approaching decision-makers.'))}),
  O('e2', 'Ventes régulières', L3('Des ventes régulières dans un ou plusieurs pays', 'Regelmässige Verkäufe in einem oder mehreren Ländern', 'Regular sales in one or more countries'), {'C': (2, L3("Vous vendez déjà régulièrement à l'étranger : votre organisation peut suivre un effort commercial continu.", 'Sie verkaufen bereits regelmässig im Ausland: Ihre Organisation kann eine kontinuierliche Vertriebsarbeit tragen.', 'You already sell abroad regularly: your organisation can support a sustained sales effort.')), 'R': 1}),
  O('e3', "Équipe ou filiale à l'étranger", L3("Une équipe ou une filiale à l'étranger", 'Ein Team oder eine Tochtergesellschaft im Ausland', 'A team or subsidiary abroad'), {'I': (2, L3("Vous savez déjà gérer une équipe ou une filiale hors de votre pays.", 'Sie wissen bereits, wie man ein Team oder eine Tochtergesellschaft im Ausland führt.', 'You already know how to run a team or subsidiary outside your country.')), 'C': 1})]),
 dict(id='pd_presence_locale', max=1, short=L3('Clients ou partenaires sur place', 'Kunden oder Partner vor Ort', 'Local clients or partners'), q=L3('Avez-vous déjà des clients ou des partenaires sur ce marché ?', 'Haben Sie in diesem Markt bereits Kunden oder Partner?', 'Do you already have clients or partners in this market?'), o=[
  O('p0', 'Aucun contact', L3('Aucun contact', 'Keine Kontakte', 'No contacts'), {'D': (2, L3("Sans contact sur place, il faut d'abord comprendre qui achète et comment.", 'Ohne Kontakte vor Ort gilt es zuerst zu verstehen, wer kauft und wie.', 'With no local contacts, you first need to understand who buys and how.')), 'A': 1}),
  O('p1', 'Quelques contacts', L3('Quelques contacts, sans vente', 'Einige Kontakte, noch kein Verkauf', 'A few contacts, no sales yet'), {'C': (2, L3("Vos contacts existent déjà : un suivi régulier sur place peut les transformer en rendez-vous.", 'Kontakte sind vorhanden: Eine regelmässige Betreuung vor Ort kann daraus Termine machen.', 'You already have contacts: regular follow-up on the ground can turn them into meetings.'))}),
  O('p2', 'Un partenaire ou distributeur', L3('Un partenaire ou un distributeur', 'Einen Partner oder Vertriebspartner', 'A partner or distributor'), {'R': (3, L3("Vous travaillez déjà avec un partenaire : renforcer ou élargir ce réseau est une suite logique.", 'Sie arbeiten bereits mit einem Partner: Dieses Netz zu stärken oder zu erweitern liegt nahe.', 'You already work with a partner: strengthening or widening that network is a logical next step.')), 'I': 1}),
  O('p3', 'Des clients actifs', L3('Des clients actifs', 'Aktive Kunden', 'Active clients'), {'I': (3, L3("Vous avez des clients actifs sur place : une présence locale peut commencer à se justifier.", 'Sie haben aktive Kunden vor Ort: Eine lokale Präsenz kann sich allmählich rechtfertigen.', 'You have active local clients: a local presence may begin to be justified.')), 'C': 1})]),
 dict(id='pd_objectifs', max=2, short=L3('Objectifs', 'Ziele', 'Goals'), q=L3('Que voulez-vous obtenir en priorité ?', 'Was möchten Sie vorrangig erreichen?', 'What do you want to achieve first?'), o=[
  O('o1', 'Vérifier si le marché est accessible', L3('Vérifier si ce marché est accessible', 'Prüfen, ob dieser Markt zugänglich ist', 'Check whether this market is accessible'), {'D': (5, L3("Vous voulez d'abord savoir si ce marché vous est accessible.", 'Sie möchten zuerst wissen, ob Ihnen dieser Markt offensteht.', 'You first want to know whether this market is accessible to you.'))}),
  O('o2', 'Trouver de premiers clients', L3('Trouver nos premiers clients', 'Erste Kunden gewinnen', 'Win our first clients'), {'C': (4, L3("Votre priorité est de rencontrer de premiers clients.", 'Ihre Priorität ist es, erste Kunden zu treffen.', 'Your priority is to meet your first clients.'))}),
  O('o3', 'Vendre par un distributeur', L3('Vendre par un distributeur', 'Über einen Vertriebspartner verkaufen', 'Sell through a distributor'), {'R': (6, L3("Vous souhaitez vendre par l'intermédiaire d'un distributeur.", 'Sie möchten über einen Vertriebspartner verkaufen.', 'You want to sell through a distributor.'))}),
  O('o4', 'Développer des ventes existantes', L3('Développer des ventes existantes', 'Bestehende Verkäufe ausbauen', 'Grow existing sales'), {'C': (3, L3("Vous voulez développer des ventes déjà engagées, ce qui demande une présence commerciale suivie.", 'Sie möchten laufende Verkäufe ausbauen, was eine kontinuierliche Marktbearbeitung erfordert.', 'You want to grow existing sales, which calls for a sustained commercial presence.')), 'I': 1}),
  O('o5', 'Ouvrir une structure locale', L3('Ouvrir une structure locale', 'Eine lokale Struktur aufbauen', 'Set up a local entity'), {'I': (5, L3("Vous envisagez une structure locale : l'installer par étapes limite les coûts fixes.", 'Sie denken an eine lokale Struktur: Ein schrittweiser Aufbau begrenzt die Fixkosten.', 'You are considering a local entity: setting it up in stages limits fixed costs.'))})]),
 dict(id='pd_ressources', max=1, short=L3('Ressources humaines', 'Personelle Ressourcen', 'People available'), q=L3('Qui peut travailler sur ce projet dans votre entreprise ?', 'Wer kann in Ihrem Unternehmen an diesem Projekt arbeiten?', 'Who in your company can work on this project?'), o=[
  O('r0', 'Personne pour le moment', L3('Personne pour le moment', 'Im Moment niemand', 'Nobody for now'), {'C': (1, L3("Personne n'est disponible en interne : une équipe externe peut porter l'effort commercial.", 'Intern ist niemand verfügbar: Ein externes Team kann die Vertriebsarbeit übernehmen.', 'Nobody is available in-house: an external team can carry the sales effort.')), 'R': 1, 'I': -2}),
  O('r1', 'Le dirigeant, à temps partiel', L3('Le dirigeant, à temps partiel', 'Die Geschäftsleitung, in Teilzeit', 'The managing director, part-time'), {'C': (1, L3("Le dirigeant porte seul le projet : un relais sur place lui fait gagner du temps.", 'Die Geschäftsleitung trägt das Projekt allein: Unterstützung vor Ort spart ihr Zeit.', 'The managing director is carrying the project alone: local support saves time.')), 'R': 1}),
  O('r2', 'Un commercial, à temps partiel', L3('Une personne du commerce, à temps partiel', 'Jemand aus dem Verkauf, in Teilzeit', 'Someone from sales, part-time'), {'R': 1, 'A': 1}),
  O('r3', 'Une équipe dédiée', L3('Une équipe dédiée', 'Ein eigenes Team', 'A dedicated team'), {'I': (2, L3("Une équipe dédiée peut accompagner une installation par étapes.", 'Ein eigenes Team kann einen schrittweisen Aufbau begleiten.', 'A dedicated team can support a phased set-up.')), 'A': 1})]),
 dict(id='pd_obstacles', max=3, short=L3('Obstacles', 'Hindernisse', 'Obstacles'), q=L3('Quels obstacles avez-vous identifiés ?', 'Welche Hindernisse sehen Sie?', 'What obstacles have you identified?'), o=[
  O('b1', 'Règles, normes ou douane', L3('Règles, normes ou douane', 'Vorschriften, Normen oder Zoll', 'Rules, standards or customs'), {'A': (6, L3("Les règles, les normes ou la douane vous freinent : les régler en amont évite de perdre un client déjà intéressé.", 'Vorschriften, Normen oder Zoll bremsen Sie: Wer das vorab klärt, verliert später keine interessierten Kunden.', 'Rules, standards or customs are holding you back: settling them early avoids losing an interested client.'))}),
  O('b2', 'Manque de contacts', L3('Manque de contacts', 'Fehlende Kontakte', 'Lack of contacts'), {'C': (2, L3("Il vous manque des contacts, que nous pouvons identifier et approcher un par un.", 'Ihnen fehlen Kontakte, die wir einzeln ermitteln und ansprechen können.', 'You lack contacts, which we can identify and approach one by one.')), 'R': 1}),
  O('b3', "Langue et habitudes d'affaires", L3("Langue et habitudes d'affaires", 'Sprache und Geschäftskultur', 'Language and business culture'), {'A': (5, L3("La langue et les habitudes d'affaires demandent d'adapter votre discours, pas seulement de le traduire.", 'Sprache und Geschäftskultur verlangen eine angepasste Botschaft, nicht nur eine Übersetzung.', 'Language and business culture call for an adapted message, not just a translation.'))}),
  O('b4', 'Prix ou positionnement', L3('Prix ou positionnement', 'Preis oder Positionierung', 'Price or positioning'), {'A': (5, L3("Votre prix ou votre positionnement reste à ajuster aux attentes des acheteurs locaux.", 'Preis oder Positionierung sind noch auf die Erwartungen der Einkäufer vor Ort abzustimmen.', 'Your price or positioning still needs adjusting to what local buyers expect.')), 'D': 1}),
  O('b5', "Manque de temps ou d'équipe", L3("Manque de temps ou d'équipe", 'Zu wenig Zeit oder Personal', 'Lack of time or staff'), {'C': (1, L3("Le temps manque en interne : un appui extérieur soulage votre équipe.", 'Intern fehlt die Zeit: Externe Unterstützung entlastet Ihr Team.', 'Time is short in-house: outside support eases the load on your team.')), 'R': 1}),
  O('b6', 'Manque de visibilité sur la demande', L3('Difficulté à évaluer la demande', 'Nachfrage schwer einzuschätzen', 'Demand is hard to assess'), {'D': (3, L3("La demande est difficile à évaluer : une analyse de terrain apporte des éléments pour décider.", 'Die Nachfrage ist schwer einzuschätzen: Eine Analyse vor Ort liefert Grundlagen für die Entscheidung.', 'Demand is hard to assess: an analysis on the ground gives you a basis for deciding.'))}),
  O('b0', 'Aucun obstacle identifié', L3('Aucun pour le moment', 'Im Moment keine', 'None so far'))]),
 dict(id='pd_horizon', max=1, short=L3('Horizon', 'Zeithorizont', 'Timeframe'), q=L3('Quand souhaitez-vous obtenir de premiers résultats ?', 'Wann möchten Sie erste Ergebnisse sehen?', 'When would you like to see first results?'), o=[
  O('h1', 'Moins de 6 mois', L3('Dans moins de 6 mois', 'In weniger als 6 Monaten', 'In less than 6 months')),
  O('h2', '6 à 12 mois', L3('Dans 6 à 12 mois', 'In 6 bis 12 Monaten', 'In 6 to 12 months'), {'R': 1}),
  O('h3', '12 à 18 mois', L3('Dans 12 à 18 mois', 'In 12 bis 18 Monaten', 'In 12 to 18 months'), {'A': 1, 'I': 1}),
  O('h4', 'Plus de 18 mois', L3('Dans plus de 18 mois', 'In mehr als 18 Monaten', 'In more than 18 months'), {'D': 1, 'I': 1}),
  O('h0', 'Pas encore fixé', L3('Pas encore fixé', 'Noch offen', 'Not decided yet'), {'D': 1})]),
]
# points à vérifier : affichés si toutes les conditions sont remplies (question : codes acceptés)
PD_WARN = [
 (dict(pd_objectifs=['o5'], pd_presence_locale=['p0', 'p1']), L3("Créer une structure avant d'avoir des clients engage tôt des coûts fixes. Notre principe : les revenus d'abord, la structure ensuite.", 'Eine Struktur vor den ersten Kunden bringt früh Fixkosten mit sich. Unser Grundsatz: zuerst der Umsatz, dann die Struktur.', 'Setting up an entity before you have clients means early fixed costs. Our principle: revenue first, structure second.')),
 (dict(pd_secteur=['reg']), L3("Une activité réglementée ne se transpose pas toujours d'un pays à l'autre. Vérifiez d'abord votre droit d'exercer.", 'Eine reglementierte Tätigkeit lässt sich nicht immer auf ein anderes Land übertragen. Klären Sie zuerst, ob Sie sie dort ausüben dürfen.', 'A regulated activity cannot always be carried over to another country. First check that you are allowed to practise there.')),
 (dict(pd_marche_cible=['t_au']), L3("Leadr intervient surtout en Suisse et en France. Nous vous dirons franchement si nous sommes le bon interlocuteur pour votre marché.", 'Leadr ist vor allem in der Schweiz und in Frankreich tätig. Wir sagen Ihnen ehrlich, ob wir für Ihren Markt die richtigen Ansprechpartner sind.', 'Leadr works mainly in Switzerland and France. We will tell you candidly whether we are the right people for your market.')),
 (dict(pd_horizon=['h1']), L3("Votre horizon est court. Une présence durable sur un nouveau marché demande en général 12 à 18 mois.", 'Ihr Zeithorizont ist kurz. Eine dauerhafte Präsenz in einem neuen Markt braucht in der Regel 12 bis 18 Monate.', 'Your timeframe is short. A lasting presence in a new market generally takes 12 to 18 months.')),
 (dict(pd_marche_cible=['t_al', 't_ch'], pd_pays_origine=['fr', 'ro', 'eu', 'ho']), L3("En Suisse alémanique, la langue et les usages locaux comptent dès le premier échange.", 'In der Deutschschweiz zählen Sprache und lokale Gepflogenheiten vom ersten Gespräch an.', 'In German-speaking Switzerland, language and local customs matter from the very first conversation.')),
 (dict(pd_ressources=['r0']), L3("Même confié à l'extérieur, un nouveau marché demande du temps à la direction pour décider et suivre.", 'Auch mit externer Unterstützung braucht ein neuer Markt Zeit der Geschäftsleitung für Entscheide und Begleitung.', 'Even when handled externally, a new market takes management time to decide and follow up.')),
]
PD_BASE = L3("La demande réelle, la concurrence et le prix accepté restent à vérifier sur le terrain.", 'Die tatsächliche Nachfrage, die Konkurrenz und der akzeptierte Preis müssen vor Ort geprüft werden.', 'Actual demand, competition and acceptable pricing still need to be checked on the ground.')
PD_UI = dict(
 step=L3('Question {n} sur {t}', 'Frage {n} von {t}', 'Question {n} of {t}'),
 one=L3('Choisissez une réponse pour continuer.', 'Bitte wählen Sie eine Antwort, um fortzufahren.', 'Please choose an answer to continue.'),
 many=L3('Choisissez au moins une réponse pour continuer.', 'Bitte wählen Sie mindestens eine Antwort, um fortzufahren.', 'Please choose at least one answer to continue.'),
 max=L3('{m} réponses au maximum. Retirez un choix pour en ajouter un autre.', 'Höchstens {m} Antworten. Entfernen Sie eine Auswahl, um eine andere hinzuzufügen.', 'No more than {m} answers. Remove one to add another.'),
 close=L3('Deux pistes sont presque à égalité dans vos réponses : « {a} » et « {b} ».', 'Zwei Möglichkeiten liegen nach Ihren Antworten fast gleichauf: «{a}» und «{b}».', 'Two options come out almost level in your answers: “{a}” and “{b}”.'),
 next=L3('Continuer', 'Weiter', 'Continue'), end=L3('Voir mon orientation', 'Meine Orientierung ansehen', 'See my result'))

def _fr(s): return _nb(s)
def _pd_json(lg):
    g = lambda d: _fr(d[lg]) if lg == 'fr' else d[lg]
    q = [dict(id=x['id'], max=x['max'], short=g(x['short']), o={o['k']: dict(lab=g(o['lab']), w={a: (p if isinstance(p, int) else p[0]) for a, p in o['w'].items()},
              r={a: g(p[1]) for a, p in o['w'].items() if not isinstance(p, int)}) for o in x['o']}) for x in PD_Q]
    app = {a: dict(val=d['val'], name=g(d['name']), desc=g(d['desc']), step=g(d['step']), link=g(d['link']), to={k: rel(t, lg)[0] for k, t in d['to'].items()}) for a, d in PD_APP.items()}
    out = dict(q=q, app=app, warn=[dict(c=c, t=g(t)) for c, t in PD_WARN], base=g(PD_BASE), ui={k: g(v) for k, v in PD_UI.items()})
    return json.dumps(out, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

_finish_v242 = finish
def finish(doc, slug, lg):
    d = _finish_v242(doc, slug, lg)
    return d.replace('PD_DATA', _pd_json(lg)) if slug == PD else d

# ---------------------------------------------------------------- 2. page
def _t(d): return N(d['fr'], d['de'], d['en'])
def _pd_steps():
    out = ''
    for n, x in enumerate(PD_Q, 1):
        typ = 'radio' if x['max'] == 1 else 'checkbox'
        opts = ''.join(f'<label class="pd-o"><input type="{typ}" id="{x["id"]}-{o["k"]}" name="q{n}" value="{o["k"]}" data-v="{o["v"]}"' + (f' data-hide="{o["hide"]}"' if o['hide'] else '') + f'><span>{_t(o["lab"])}</span></label>' for o in x['o'])
        hint = '' if x['max'] == 1 else '<p class="pd-hint">' + (N('Deux réponses au maximum.', 'Höchstens zwei Antworten.', 'Up to two answers.') if x['max'] == 2 else N('Trois réponses au maximum.', 'Höchstens drei Antworten.', 'Up to three answers.')) + '</p>'
        out += f'<fieldset class="pd-step" data-q="{x["id"]}"{" hidden" if n > 1 else ""}><legend tabindex="-1">{_t(x["q"])}</legend>{hint}<div class="pd-opts">{opts}</div></fieldset>\n'
    return out

_cf = next(x for x in PAGES['contact.html']['body'] if '<form class="form"' in x)
def _cfield(name):
    m = re.search(r'<label>(?:(?!</label>).)*name="' + name + r'".*?</label>', _cf, flags=re.S); assert m, name
    return m.group(0)
_consent = re.search(r'<label class="consent">.*?</label>', _cf, flags=re.S).group(0)
_pd_form = (f'<form class="form" action="{re.search(chr(34) + "(https://formsubmit.co/[^" + chr(34) + "]+)", _cf).group(1)}" method="POST" accept-charset="UTF-8">'
  '<input type="hidden" name="_subject" value="[LEADR WEB] Prédiagnostic international"><input type="hidden" name="type_demande" value="prediagnostic">'
  '<input type="hidden" name="format" value="leadr-web-prediag-1"><input type="hidden" name="langue" value="LANGUE">'
  '<input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">'
  '<input type="hidden" name="marche_vise"><input type="hidden" name="nature_projet">'
  + ''.join(f'<input type="hidden" name="{x["id"]}">' for x in PD_Q) + '<input type="hidden" name="pd_orientation"><input type="hidden" name="pd_orientation_2">'
  '<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">'
  '<p class="form-req">' + N('Vos réponses et votre orientation seront jointes à votre demande.', 'Ihre Antworten und Ihre Orientierung werden Ihrer Anfrage beigefügt.', 'Your answers and your result will be attached to your request.') + '</p>'
  f'<div class="f2">{_cfield("nom")}{_cfield("entreprise")}</div>{_cfield("email")}'
  '<label><span>' + N('Votre message', TR['de'].get('Votre message', 'Ihre Nachricht'), TR['en'].get('Votre message', 'Your message')) + ' <span class="opt">(facultatif)</span></span><textarea name="message" maxlength="5000" rows="4"></textarea></label>'
  '<details class="form-more"><summary>Ajouter des précisions (facultatif)</summary><div class="form-more-in">'
  f'<div class="f2">{_cfield("fonction")}{_cfield("telephone")}</div></div></details>{_consent}'
  '<button class="btn btn-red btn-lg" type="submit">Envoyer ma demande</button><div class="form-msg" role="status" aria-live="polite" tabindex="-1"></div></form>')

_pd_h1 = N('Votre entreprise est-elle prête à conquérir un nouveau marché ?', 'Ist Ihr Unternehmen bereit für einen neuen Markt?', 'Is your company ready to win over a new market?')
_pd_warn = N("Cette orientation s'appuie uniquement sur vos réponses et sur des règles fixes. Elle ne valide pas le potentiel de votre entreprise et ne remplace pas une étude de marché.",
  'Diese Orientierung stützt sich allein auf Ihre Antworten und auf feste Regeln. Sie ist keine Bestätigung des Potenzials Ihres Unternehmens und ersetzt keine Marktstudie.',
  "This result is based solely on your answers and on fixed rules. It does not confirm your company's potential and does not replace a market study.")
PAGES[PD] = dict(
  title=N("Prédiagnostic export : prêt pour un nouveau marché ? · Leadr", 'Markt-Check: Bereit für einen neuen Markt? · Leadr', 'Export readiness check: ready for a new market? · Leadr'),
  desc=N("Neuf questions pour situer votre projet à l'international et recevoir une première orientation argumentée. Gratuit, sans email, en moins de 3 minutes.",
         'Neun Fragen, um Ihr internationales Projekt einzuordnen und eine erste begründete Orientierung zu erhalten. Kostenlos, ohne E-Mail, in weniger als 3 Minuten.',
         'Nine questions to assess your international project and get an initial, reasoned recommendation. Free, no email required, in under 3 minutes.'),
  de_slug='markt-check.html', en_slug='export-readiness-check.html',
  body=['<section class="hero hero-sm pd-hero"><div class="wrap"><div class="hero-txt"><p class="kicker">' + N('Prédiagnostic international', 'Internationaler Markt-Check', 'International readiness check')
    + f'</p><h1>{_pd_h1}</h1><p class="lead">'
    + N("Neuf questions, moins de 3 minutes. Vous recevez une première orientation argumentée, sans donner votre email.", 'Neun Fragen, weniger als 3 Minuten. Sie erhalten eine erste begründete Orientierung, ohne Ihre E-Mail-Adresse anzugeben.', 'Nine questions, under 3 minutes. You get an initial, reasoned recommendation without giving your email.')
    + '</p></div></div></section>',
    '<section class="sec sec-white pd-sec" id="questionnaire"><div class="wrap">\n<noscript><p class="note">'
    + N('Le questionnaire a besoin de JavaScript. Vous pouvez aussi nous présenter votre projet par écrit depuis la page Contact.', 'Der Fragebogen benötigt JavaScript. Sie können uns Ihr Projekt auch über die Kontaktseite schriftlich beschreiben.', 'The questionnaire needs JavaScript. You can also describe your project in writing on the Contact page.')
    + '</p></noscript>\n<form class="pd-quiz" novalidate><div class="pd-top"><p class="pd-count" aria-live="polite"></p><div class="pd-bar" aria-hidden="true"><i></i></div></div>\n' + _pd_steps()
    + '<p class="pd-err" role="alert"></p><div class="pd-nav"><button class="btn btn-line pd-back" type="button">' + N('Retour', 'Zurück', 'Back') + '</button><button class="btn btn-red pd-next" type="submit">' + _t(PD_UI['next']) + '</button></div>'
    + '<p class="pd-priv">' + N("Vos réponses restent dans votre navigateur. Elles ne nous parviennent que si vous choisissez de les envoyer.", 'Ihre Antworten bleiben in Ihrem Browser. Wir erhalten sie nur, wenn Sie sich entscheiden, sie zu senden.', 'Your answers stay in your browser. We only receive them if you choose to send them.') + '</p></form>\n'
    + '<div class="pd-res" hidden><p class="kicker">' + N('Votre première orientation', 'Ihre erste Orientierung', 'Your initial result') + '</p><h2 class="pd-name" tabindex="-1"></h2><p class="intro pd-desc"></p>'
    + '<p class="pd-disc">' + _pd_warn + '</p><div class="pd-cols"><div><h3>' + N('Pourquoi cette orientation', 'Warum diese Orientierung', 'Why this result') + '</h3><ul class="pd-why"></ul></div><div><h3>'
    + N('À vérifier avant de vous lancer', 'Vor dem Start zu prüfen', 'To check before you start') + '</h3><ul class="pd-warn"></ul></div></div>'
    + '<div class="pd-cols pd-more"><div><h3>' + N('Première étape utile', 'Sinnvoller erster Schritt', 'A useful first step') + '</h3><p class="pd-first"></p><p class="link-line"><a class="pd-link" href="formats.html"></a></p></div><div><h3>'
    + N('Autre piste à envisager', 'Weitere Möglichkeit', 'Another option to consider') + '</h3><p><strong class="pd-name2"></strong></p><p class="pd-desc2"></p><p class="link-line"><a class="pd-link2" href="formats.html"></a></p></div></div>'
    + '<details class="pd-recap"><summary>' + N('Revoir mes réponses', 'Meine Antworten ansehen', 'Review my answers') + '</summary><dl></dl><div class="pd-nav"><button class="btn btn-line pd-edit" type="button">' + N('Modifier mes réponses', 'Antworten ändern', 'Change my answers') + '</button><button class="btn btn-line pd-reset" type="button">' + N('Recommencer', 'Neu beginnen', 'Start again') + '</button></div></details></div>\n'
    + '<script type="application/json" id="pd-data">PD_DATA</script></div></section>',
    '<section class="sec pd-after" hidden><div class="wrap"><h2 class="w-narrow">' + N('Envie d\'en parler ? Vous choisissez.', 'Möchten Sie darüber sprechen? Sie entscheiden.', 'Would you like to talk about it? You choose.') + '</h2>'
    + '<div class="choice"><div class="choice-c choice-main"><h2>Prendre rendez-vous en ligne</h2><p>' + "Choisissez un créneau dans l'agenda de Luc Rohmer, CEO de Leadr, pour un premier appel sans engagement."
    + f'</p><a class="btn btn-red btn-lg" href="{BOOK}" target="_blank" rel="noopener">Choisir un créneau</a></div><div class="choice-c"><h2>' + N('Transmettre mon projet à Leadr', 'Mein Projekt an Leadr senden', 'Send my project to Leadr') + '</h2><p>'
    + N("Envoyez vos réponses avec vos coordonnées. Nous les lisons, puis nous revenons vers vous avec un avis franc.", 'Senden Sie Ihre Antworten mit Ihren Kontaktdaten. Wir lesen sie und melden uns mit einer ehrlichen Einschätzung.', 'Send your answers with your contact details. We read them, then get back to you with a candid view.')
    + '</p><button class="btn btn-line btn-lg pd-open" type="button" aria-expanded="false" aria-controls="pd-envoi">' + N('Préparer mon envoi', 'Senden vorbereiten', 'Prepare my request') + '</button></div></div>'
    + '<div id="pd-envoi" class="pd-form" hidden><h2>' + N('Vos coordonnées', 'Ihre Kontaktdaten', 'Your contact details') + f'</h2>{_pd_form}</div></div></section>\n<script src="js/prediagnostic.js?v=2.43" defer></script>'])
BC_LABEL[PD] = N('Prédiagnostic', 'Markt-Check', 'Readiness check')

# ---------------------------------------------------------------- 3. accès
SERVICES = list(SERVICES) + [(PD, 'Prédiagnostic')]
_li = '<li><a href="methode.html">Méthode</a></li>'; assert FOOT.count(_li) == 1
FOOT = FOOT.replace(_li, f'<li><a href="{PD}">Prédiagnostic</a></li>' + _li)
_sub('index.html', '<p class="hero-ex"><a href="#exemples">Voir des exemples</a></p>',
     f'<p class="hero-ex"><a href="{PD}">' + N('Faire le prédiagnostic en 3 minutes', 'Markt-Check in 3 Minuten machen', 'Take the 3-minute readiness check') + '</a><a href="#exemples">Voir des exemples</a></p>')
_b = PAGES['index.html']['body']
_i = next(k for k, x in enumerate(_b) if 'id="difference"' in x)
_b.insert(_i + 1, '<section class="sec sec-dark pd-band" id="prediagnostic"><div class="wrap split"><div class="split-head"><p class="kicker">Prédiagnostic international</p><h2>' + _pd_h1 + '</h2></div><div class="split-body"><p class="pd-band-q">'
    + _t(PD_Q[0]['q']) + '</p><div class="pd-start">' + ''.join(f'<a href="{PD}#pd_pays_origine-{o["k"]}">{_t(o["lab"])}</a>' for o in PD_Q[0]['o']) + '</div><p class="micro">'
    + N("Neuf questions, moins de 3 minutes, résultat immédiat sans email. Une première orientation, pas une étude de marché.", 'Neun Fragen, weniger als 3 Minuten, sofortiges Ergebnis ohne E-Mail. Eine erste Orientierung, keine Marktstudie.', 'Nine questions, under 3 minutes, immediate result with no email. An initial pointer, not a market study.') + '</p></div></div></section>')

# confidentialité : fonctionnement du prédiagnostic (à soumettre au juriste avec le reste du texte)
_old = "Merci de ne pas nous transmettre de données sensibles."
_new = "Le prédiagnostic fonctionne dans votre navigateur avec des règles fixes : vos réponses ne nous parviennent que si vous choisissez de les envoyer. " + _old
_b = PAGES['mentions-legales.html']['body']; _i = next(k for k, x in enumerate(_b) if _old in x)
_full = next(k for k in TR['de'] if k.startswith('Les informations que vous saisissez dans le formulaire') and _old in k and '\u00a0' not in k)
_de, _en = TR['de'][_full], TR['en'][_full]
_b[_i] = _b[_i].replace(_old, _new)
N(_full.replace(_old, _new), _de.replace('Bitte übermitteln Sie', 'Der Markt-Check läuft in Ihrem Browser nach festen Regeln: Wir erhalten Ihre Antworten nur, wenn Sie sich entscheiden, sie zu senden. Bitte übermitteln Sie'),
  _en.replace('Please do not send', 'The readiness check runs in your browser using fixed rules: we only receive your answers if you choose to send them. Please do not send'))

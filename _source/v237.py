# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.37 (2 déc. 2026)
# Chargé à la fin de build.py, après v236.py (exec).
# Relecture native de la partie allemande (pages ajoutées ou modifiées depuis la v2.30 en priorité, puis tout le site).
# Les corrections remplacent un passage allemand par un autre dans les traductions (TR['de']), quelle que soit la clé française.

TODAY = '2026-12-02'

_head_v236 = head
def head(title, desc, slug):
    return _head_v236(title, desc, slug).replace('?v=2.36', '?v=2.37')

DE_FIX = [
    # grammaire : ordre des mots après « wenn » (Mandatsformen, « Für Sie, wenn … »)
    ('Sie ziehen einen neuen Markt in Betracht und wollen auf Fakten statt auf Eindrücke bauen.',
     'Sie einen neuen Markt in Betracht ziehen und auf Fakten statt auf Eindrücke bauen wollen.'),
    ('Sie haben einen punktuellen Bedarf:', 'Sie einen punktuellen Bedarf haben:'),
    ('Sie wollen Termine und Kunden im Zielmarkt, ohne zu rekrutieren oder eine Struktur zu gründen.',
     'Sie Termine und Kunden im Zielmarkt wollen, ohne zu rekrutieren oder eine Struktur zu gründen.'),
    ('Ihre Verkäufe laufen und Sie brauchen eine Struktur, einen Standort oder eine lokale Leitung.',
     'Ihre Verkäufe laufen und Sie eine Struktur, einen Standort oder eine lokale Leitung brauchen.'),
    # Schweizer Schreibweise der Mehrwertsteuer
    ('exkl. MwSt.', 'exkl. MWST'),
    # gallicismes et tournures traduites
    ('Wir geben Ihnen die Schlüssel, um Ihr Unternehmen so zu präsentieren, wie es Schweizer Einkäufer erwarten, bevor Sie in eine Seite, eine Kampagne oder die Kundengewinnung investieren.',
     'Wir zeigen Ihnen, wie Sie Ihr Unternehmen so präsentieren, wie es Schweizer Einkäufer erwarten, bevor Sie in eine Verkaufsseite, eine Kampagne oder die Kundengewinnung investieren.'),
    ('erstellen die Seite, die aus Interesse eine Kontaktaufnahme macht,', 'erstellen die Seite, die Interessierte zur Kontaktaufnahme bewegt,'),
    ('Zusammen decken sie den ganzen Weg eines künftigen Kunden ab: Sie verstehen, Sie wählen, Sie wahrnehmen.',
     'Zusammen decken sie den ganzen Weg eines künftigen Kunden ab: Er nimmt Sie wahr, versteht Sie und entscheidet sich für Sie.'),
    ('KI-Antwortmaschinen', 'KI-Suchdienste'),
    ('und es zögerte zwischen einer Anstellung, Agenten auf Provisionsbasis und dem Verkauf in Eigenregie.',
     'und es schwankte zwischen einer Anstellung, Agenten auf Provisionsbasis und dem Verkauf in Eigenregie.'),
    ('zögerte es seit Langem', 'schwankte es seit Langem'),
    ('Was oft ohne klare Führung bleibt, ist die menschliche Umsetzung:', 'Was oft ohne klare Führung bleibt, ist die Umsetzung vor Ort:'),
    ('Leadr übernimmt die lokale und menschliche Umsetzung:', 'Leadr übernimmt die Umsetzung vor Ort:'),
    ('Ein Perimeter von 26 auf 4 Kantone reduziert, und ein konformes Angebot ab dem ersten Termin.',
     'Zielgebiet von 26 auf 4 Kantone eingegrenzt und ein konformes Angebot ab dem ersten Termin.'),
    ('Ein Perimeter, der von 26 auf 4 Schwerpunktkantone reduziert wurde,', 'Ein Zielgebiet, das von 26 auf 4 Schwerpunktkantone eingegrenzt wurde,'),
    ('Umwelt und Abwasser, Frankreich in die Schweiz', 'Umwelt und Abwasser, von Frankreich in die Schweiz'),
    ('Was es exportfähig macht, oder nicht.', 'Was es exportfähig macht und was nicht.'),
    ('per Video oder vor Ort', 'per Videokonferenz oder vor Ort'),
    ('per Telefon oder Video statt', 'per Telefon oder Videokonferenz statt'),
    ('bis fünf prioritäre Ansprechpersonen', 'bis fünf vorrangige Ansprechpersonen'),
    ('13 Regionen im europäischen Frankreich', '13 Regionen im europäischen Teil Frankreichs'),
    ('Säle, Räume und Konferenzen mit institutionellen wie privaten Anlässen füllen', 'Säle und Konferenzräume mit institutionellen wie privaten Anlässen füllen'),
    ('Die Fragen führen Sie, und im Schnitt bleibt nur das Beste.', 'Die Fragen führen Sie durch das Gespräch, und im Schnitt bleibt nur das Beste.'),
    ('Ihr Unternehmen sitzt nicht in Frankreich?', 'Ihr Unternehmen hat seinen Sitz nicht in Frankreich?'),
    ('Wir begleiten auch Unternehmen aus Deutschland, dem übrigen Europa und Übersee:', 'Wir begleiten auch Unternehmen aus Deutschland, dem übrigen Europa und aus Übersee:'),
    ('Deutsch, Französisch und Italienisch: drei Sprachen und drei Arten, einzukaufen.', 'Deutsch, Französisch und Italienisch: drei Sprachen und drei Einkaufskulturen.'),
    ('und dieses Modell in Frankreich wiederholen möchten.', 'und dieses Modell auf Frankreich übertragen möchten.'),
    ('Dieses Vorgehen richtet sich an Hersteller aus Frankreich, Deutschland, dem übrigen Europa oder Übersee, KMU und grössere mittelständische Unternehmen, die ihre Produkte in ihrem Heimmarkt bereits über Vertriebspartner, Grosshändler oder Installateure verkaufen und dieses Modell in der Schweiz wiederholen möchten.',
     'Dieses Vorgehen richtet sich an Hersteller aus Frankreich, Deutschland, dem übrigen Europa oder aus Übersee, vom KMU bis zum grösseren Mittelständler, die ihre Produkte im Heimmarkt bereits über Vertriebspartner, Grosshändler oder Installateure verkaufen und dieses Modell auf die Schweiz übertragen möchten.'),
    # précision juridique (procédure d'annonce)
    ('nach vorgängiger Meldung bis zu 90 Tage pro Jahr Dienstleistungen in der Schweiz erbringen',
     'nach vorgängiger Meldung bis zu 90 Arbeitstage pro Kalenderjahr Dienstleistungen in der Schweiz erbringen'),
    # accord du pronom avec « Ausgelagerter Vertrieb » (carte de guide)
    ('Wann sie sinnvoll ist, was sie kostet und wie man den richtigen Anbieter wählt.', 'Wann er sinnvoll ist, was er kostet und wie man den richtigen Anbieter wählt.'),
]

_miss = []
for _old, _new in DE_FIX:
    _hits = 0
    for _k, _v in list(TR['de'].items()):
        if isinstance(_v, str) and _old in _v:
            TR['de'][_k] = _v.replace(_old, _new); _hits += 1
    for _a in ARTICLES:   # cartes et résumés des guides
        for _f in ('card', 'short'):
            if _old in _a[_f].get('de', ''):
                _a[_f]['de'] = _a[_f]['de'].replace(_old, _new); _hits += 1
    if not _hits: _miss.append(_old)

# intro des blocs de guides « Frankreich » : deux-points au lieu de la virgule
_d = GUIDE_CTX['fr'][1]['de']
GUIDE_CTX['fr'][1]['de'] = (_d[0], _d[1], _d[2].replace('Zur Vertiefung, unsere', 'Zur Vertiefung: unsere'))

for _m in _miss: print('DE_FIX sans effet :', _m[:80])

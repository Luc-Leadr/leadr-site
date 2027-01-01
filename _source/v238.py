# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.38 (2 déc. 2026)
# Chargé à la fin de build.py, après v237.py (exec).
# Relecture native de la partie anglaise. Les corrections remplacent un passage anglais par un autre dans TR['en'].
# Entrée (ancien, nouveau, True) : remplacement de la valeur entière uniquement.

TODAY = '2026-12-02'

_head_v237 = head
def head(title, desc, slug):
    return _head_v237(title, desc, slug).replace('?v=2.37', '?v=2.38')

EN_FIX = [
    ('We give you the keys to present your company the way Swiss buyers expect, before you invest in a page, a campaign or prospecting.',
     'We show you how to present your company the way Swiss buyers expect, before you invest in a sales page, a campaign or prospecting.'),
    ('and the codes of a first meeting', 'and the etiquette of a first meeting'),
    ('A 2 to 3 hour working session', 'A two- to three-hour working session'),
    ('an approach plan canton by canton', 'a canton-by-canton approach plan'),
    ('refused any blind cold-calling campaign', 'ruled out any blind cold-calling campaign'),
    ('it had been hesitating for a long time', 'it had been undecided for a long time'),
    ('already chosen by large international groups', 'already working with large international groups'),
    ('Country of your company', 'Country where your company is based'),
    ('resells them to its own customers and provides the service.', 'resells them to its own customers and provides after-sales service.'),
    ('business development, business customs and introductions', 'business development, local business culture and introductions'),
    ('The hardest border to cross is sometimes inside the country.', 'The hardest border to cross is sometimes within your own country.'),
    ('quick to decide and delivered', 'quick to decide on and delivered'),
    ('The social, tax and regulatory obligations', 'The social security, tax and regulatory obligations'),
    ('filling rooms, spaces and conferences with institutional and private events', 'filling meeting rooms and conference spaces with institutional and private events'),
    ('Setting up, relocation, an unexpected departure or a transformation:', 'A start-up, a relocation, an unexpected departure or a transformation:'),
    ("adapt your message to the country's codes", 'adapt your message to Swiss business culture'),
    ('understanding you, choosing you, noticing you.', 'noticing you, understanding you, choosing you.'),
    ('AI answer engines', 'AI search tools'),
    ('the real timeframe for a new market', 'the realistic timeframe for a new market'),
    ('in their codes and their language', 'in their business culture and their language'),
    ('Material for your sales', 'Material for your sales team', True),
    ('which makes the interview more lively', 'which makes the interview livelier'),
    ('What makes it exportable, or not.', 'What makes it exportable, and what does not.'),
    ('three languages and three ways of buying', 'three languages and three buying cultures'),
    ('We work with you by video call, and meetings take place in Switzerland whenever that makes a difference.',
     'Our day-to-day work with you is done by video call, and meetings take place in Switzerland whenever that makes a difference.'),
    ('provide services in Switzerland for up to 90 days a year, after prior notification',
     'provide services in Switzerland for up to 90 working days per calendar year, after prior notification'),
    ('tell you frankly whether it can succeed across the border.', 'tell you frankly whether it can succeed in your target market.'),
    ('When to choose it, what it costs, and how to choose the right provider.', 'When to choose it, what it costs and how to pick the right provider.'),
    ('rather than just translating.', 'beyond simple translation.'),
]

_miss = []
for _f in EN_FIX:
    _old, _new = _f[0], _f[1]; _exact = len(_f) > 2
    _hits = 0
    for _k, _v in list(TR['en'].items()):
        if not isinstance(_v, str): continue
        if (_exact and _v == _old) or (not _exact and _old in _v):
            TR['en'][_k] = _new if _exact else _v.replace(_old, _new); _hits += 1
    for _a in ARTICLES:
        for _fld in ('card', 'short'):
            _v = _a[_fld].get('en', '')
            if (_exact and _v == _old) or (not _exact and _old in _v):
                _a[_fld]['en'] = _new if _exact else _v.replace(_old, _new); _hits += 1
    if not _hits: _miss.append(_old)

_d = GUIDE_CTX['fr'][1]['en']
GUIDE_CTX['fr'][1]['en'] = (_d[0], _d[1], 'For more detail: our in-depth guides.')

for _m in _miss: print('EN_FIX sans effet :', _m[:80])

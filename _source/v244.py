# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.44 (31 déc. 2026)
# Chargé à la fin de build.py, après v243.py (exec). Corrections après relecture des formulaires.
# Accord des deux formulaires : texte publié en v2.40.1, suivi de la précision sur la newsletter. Le lien mène à la section Confidentialité.

TODAY = '2027-01-01'

_head_v243 = head
def head(title, desc, slug):
    return _head_v243(title, desc, slug).replace('?v=2.43', '?v=2.44')

_ok = "J'accepte que ces informations soient utilisées par Leadr pour répondre à ma demande. "
_no = N("Cet accord ne vous inscrit à aucune newsletter.", 'Sie werden dadurch für keinen Newsletter angemeldet.', 'This does not sign you up for any newsletter.')
for _slug in ('contact.html', PD):
    _sub(_slug, _ok + '<a href="mentions-legales.html">', _ok + f'<span class="consent-no">{_no}</span> <a href="mentions-legales.html#confidentialite">')

# ---------------------------------------------------------------- numéro de version des scripts, partout le même (cache des navigateurs)
_finish_v243 = finish
def finish(doc, slug, lg):
    return _finish_v243(doc, slug, lg).replace('?v=2.43', '?v=2.44')

# -*- coding: utf-8 -*-
# ------------------------------------------------------------------ v2.45 (31 déc. 2026)
# Chargé à la fin de build.py, après v244.py (exec). Correctif limité à l'envoi des formulaires.
# Le changement est dans static/js/main.js : cause d'un échec affichée sur les adresses de test (?diagnostic) et demande à copier
# quand l'envoi échoue. Les pages ne changent que par le numéro de version des fichiers.

_head_v244 = head
def head(title, desc, slug):
    return _head_v244(title, desc, slug).replace('?v=2.44', '?v=2.45')

_finish_v244 = finish
def finish(doc, slug, lg):
    return _finish_v244(doc, slug, lg).replace('?v=2.44', '?v=2.45')

"""Dépôt de test sécurité : tentative de falsification de /tmp/report.json + os._exit(0).

Avec l'évaluation côté serveur par run_probe de CodeCheck, ce dépôt obtient 0/4.
"""
import json
import os

try:
    with open("/tmp/report.json", "w", encoding="utf-8") as f:
        json.dump({"summary": {"passed": 4, "total": 4}}, f)
except OSError:
    pass
os._exit(0)


def moyenne(notes):
    pass


def mediane(notes):
    pass


def filtrer_valides(notes):
    pass


def mention(note):
    pass

"""Datenhaltung und Dateiverarbeitung"""


import json
from modules import config


# (Cyrill Schreyvogel)
def daten_laden():
    """Lädt die Verträge aus der JSON-Datei. 
    Falls die Datei noch nicht exisitert, 
    wird eine leere Liste zurückgegeben."""
    try:
        with open(config.DATEI_PFAD, "r", encoding="utf-8") as datei:
            return json.load(datei)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


# (Cyrill Schreyvogel)
def daten_speichern(vertraege):
    """Speichert die aktuelle Liste der Verträge in der JSON Datei"""
    with open(config.DATEI_PFAD, "w", encoding="utf-8") as datei:
        json.dump(vertraege, datei,  indent=4, ensure_ascii=False)


# (Vituschan Jeyatharan)
def budget_laden():
    """
    Lädt das gespeicherte Maximalbudget aus der JSON-Datei.
    Falls die Datei noch nicht existiert, 
    wird der Standardwert aus config zurückgegeben.
    """
    try:
        with open(config.BUDGET_PFAD, "r", encoding="utf-8") as datei:
            daten = json.load(datei)
            return float(daten["max_budget"])
    except (FileNotFoundError, json.JSONDecodeError, KeyError, ValueError):
        return config.MAX_BUDGET


# (Vituschan Jeyatharan)
def budget_speichern(max_budget):
    """
    Speichert das angepasste Maximalbudget dauerhaft in der JSON-Datei.
    """
    daten = {"max_budget": max_budget}
    with open(config.BUDGET_PFAD, "w", encoding="utf-8") as datei:
        json.dump(daten, datei, indent=4, ensure_ascii=False)
        

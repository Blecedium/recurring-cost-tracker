"""Eingabeaurufe für Vertragsverwaltung und -bearbeitung"""


from datetime import date
from modules import terminal
from modules import config


# (Cyrill Schreyvogel)
def vertragnamen_erfassen():
    """Erfasst einen neuen Namen für einen Vertrag"""
    name = input("Name des Vertrages / Abo: ").strip()
    while not name:
        print("Der Name darf nicht leer sein!")
        name = input("Name des Vertrages / Abo: ").strip()
    return name


# (Cyrill Schreyvogel)
def kategorie_erfassen():
    """Erfasst eine neue Kategorie für einen Vertrag"""
    kategorie = input(
        "Kategorie (z.B. Streaming, Krankenkasse) [Standard: Sonstiges]: "
        ).strip().capitalize()
    if not kategorie:
        kategorie = "Sonstiges"
    return kategorie


# (Cyrill Schreyvogel)
def betrag_erfassen():
    """Erfasst einen Betrag für den Vertrag"""
    while True:
        try:
            betrag_eingabe = input("Betrag in CHF (z.B. 17.90): ").strip()
            betrag = float(betrag_eingabe)
            if betrag <= 0:
                print(terminal.MSG_POSITIVE_ZAHL)
            else:
                break
        except ValueError:
            print(terminal.MSG_POSITIVE_ZAHL)
    return betrag


#  (Cyrill Schreyvogel)
def zahlungsrhythmus_erfassen():
    """Erfasst einen neuen Zahlungsrhythmus für einen Vertrag"""
    rhythmus_eingabe = input(
        "Zahlungsrhythmus ([m]onatlich / [j]ährlich) [Standard: m]: "
        ).strip().lower()
    if rhythmus_eingabe in ["j", "jährlich", "jaehrlich"]:
        rhythmus = "jährlich"
    else:
        rhythmus = "monatlich"
    return rhythmus


# (Cyrill Schreyvogel)
def ablaufdatum_erfassen():
    """Erfasst ein neues Ablaufdatum für einen Vertrag"""
    while True:
        ablaufdatum = input(
            "Ablaufdatum (YYYY-MM-DD, z.B. 2026-12-13) [optional]: "
            ).strip()
        if not ablaufdatum:
            break

        try:
            teile = ablaufdatum.split("-")
            if len(teile) != 3:
                print(terminal.MSG_DATUM_UNGUELTIG)
                continue

            jahr = int(teile[0])
            monat = int(teile[1])
            tag = int(teile[2])

            date(jahr, monat, tag)
            break
        except ValueError:
            print(terminal.MSG_DATUM_UNGUELTIG)
    return ablaufdatum


# (Cyrill Schreyvogel)
def kuendigungsfrist_erfassen():
    """Erfasst eine neue Kündigungsfrist für einen Vertrag"""
    while True:
        try:
            frist_eingabe = input(
                "Kündigungsfrist in Tagen (z.B. 60) [Standard: 30]: "
                ).strip()
            if not frist_eingabe:
                frist_tage = 30
                break
            frist_tage = int(frist_eingabe)
            if frist_tage < 0:
                print(terminal.MSG_POSITIVE_ZAHL)
            else:
                break
        except ValueError:
            print(terminal.MSG_UNGUELTIGE_EINGABE)
    return frist_tage


# (Vituschan Jeyatharan)
def notitz_erfassen():
    """Erfasst eine neue Notitz für einen Vertrag"""
    notiz = input("Kurze Notiz (z.B. Kundennummer) [optional]: ").strip()
    return notiz


# (Cyrill Schreyvogel)
def vertragsdaten_aktualisieren(ziel):
    """Fragt, ob die aktuellen Angaben im bestehden Vertrag 
    angepasst werden sollten und durch was diese ersetzt werden sollten."""
    eingabe = input(f"Name [{ziel[config.KEY_NAME]}]: ").strip()
    if eingabe:
        ziel[config.KEY_NAME] = eingabe

    # Kategorie
    eingabe = input(
        f"Kategorie [{ziel[config.KEY_KATEGORIE]}]: "
        ).strip().capitalize()
    if eingabe:
        ziel[config.KEY_KATEGORIE] = eingabe

    # Betrag
    while True:
        eingabe = input(
            f"Betrag in CHF [{ziel[config.KEY_BETRAG]:.2f}]: "
            ).strip()
        if not eingabe:
            break
        try:
            neuer_betrag = float(eingabe)
            if neuer_betrag <= 0:
                print(terminal.MSG_POSITIVE_ZAHL)
            else:
                ziel[config.KEY_BETRAG] = neuer_betrag
                break
        except ValueError:
            print(terminal.MSG_POSITIVE_ZAHL)

    # Zahlungsrythmus (monatlich / jährlich) (Babith Sinnathurai)
    eingabe = input(
        f"Zahlungsrythmus (j/m) [{ziel[config.KEY_RHYTHMUS]}]: "
        ).strip().lower()
    if eingabe in ["j", "jährlich", "jaehrlich"]:
        ziel[config.KEY_RHYTHMUS] = "jährlich"
    elif eingabe in ["m", "monatlich"]:
        ziel[config.KEY_RHYTHMUS] = "monatlich"

    # Ablaufdatum
    while True:
        eingabe = input(
            f"Ablaufdatum [{ziel[config.KEY_ABLAUFDATUM]}]: "
            ).strip()
        if not eingabe:
            break

        try:
            teile = eingabe.split("-")
            if len(teile) != 3:
                print(terminal.MSG_DATUM_UNGUELTIG)
                continue

            jahr = int(teile[0])
            monat = int(teile[1])
            tag = int(teile[2])

            date(jahr, monat, tag)
            ziel[config.KEY_ABLAUFDATUM] = eingabe
            break

        except ValueError:
            print(terminal.MSG_DATUM_UNGUELTIG)

    # Kündigungsfrist
    while True:
        eingabe = input(
            f"Kündigungsfrist in Tagen [{ziel[config.KEY_FRIST]}]: "
            ).strip()
        if not eingabe:
            break
        try:
            neue_frist = int(eingabe)
            if neue_frist < 0:
                print(terminal.MSG_POSITIVE_ZAHL)
            else:
                ziel[config.KEY_FRIST] = neue_frist
                break
        except ValueError:
            print(terminal.MSG_POSITIVE_ZAHL)

    # Notiz (Vituschan Jeyatharan)
    eingabe = input(f"Notiz [{ziel[config.KEY_NOTIZ]}]: ").strip()
    if eingabe:
        ziel[config.KEY_NOTIZ] = eingabe
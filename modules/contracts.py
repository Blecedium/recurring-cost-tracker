"""Vertragsverwaltung und bearbeitung"""


from datetime import date
from modules import terminal
from modules import storage
from modules import config


def vertrag_erfassen(vertraege):
    """US-01: Erfasst einen Vertrag und fügt diesen der Liste hinzu"""
    terminal.bildschirm_leeren()
    terminal.zeige_titel("Neuen Vertrag erfassen")

    neue_id = fortlaufende_id_erstellen(vertraege)
    name = vertragnamen_erfassen()
    kategorie = kategorie_erfassen()
    betrag = betrag_erfassen() 
    rhythmus = zahlungsrhythmus_erfassen()
    ablaufdatum = ablaufdatum_erfassen()
    frist_tage = kuendigungsfrist_erfassen()
    notiz = notitz_erfassen()

    # Vertrag dem Dictionarie hinzufügen
    neuer_vertrag = {
        config.KEY_ID: neue_id,
        config.KEY_NAME: name,
        config.KEY_KATEGORIE: kategorie,
        config.KEY_BETRAG: betrag,
        config.KEY_RHYTHMUS: rhythmus,
        config.KEY_ABLAUFDATUM: ablaufdatum,
        config.KEY_FRIST: frist_tage,
        config.KEY_NOTIZ: notiz
    }

    vertraege.append(neuer_vertrag)
    storage.daten_speichern(vertraege)
    print(f"Vertrag {name} erfolgreich erfasst.")
    terminal.warte_2s()


def uebersicht_anzeigen(vertraege):
    """US-02 Formatierte Tabellenanzeige aller Verträge"""
    terminal.bildschirm_leeren()
    terminal.zeige_titel("Gesamtübersicht aller Verträge")
    if not vertraege:
        print(terminal.MSG_KEINE_VERTRAEGE)
        terminal.warte_2s()
        return

    # Verträge in einer Liste mit Überschriften ausgegeben
    terminal.zeige_tabelle(vertraege)

    # Warten auf Input
    terminal.pause_enter()


def vertrag_bearbeiten(vertraege):
    """US-03 Bearbeiten eines bestehenden Vertrag"""
    terminal.bildschirm_leeren()
    terminal.zeige_titel("Vertrag bearbeiten")

    if not vertraege:
        print(terminal.MSG_KEINE_VERTRAEGE)
        terminal.warte_2s()
        return

    # Übersicht für die Aktuellen Verträge anzeigen
    terminal.zeige_tabelle(vertraege)

    ziel = vertrag_suchen_id(vertraege)
    if not ziel:
        return
    
    print(f"\nBearbeite Vertrag '{ziel[config.KEY_NAME]}'. "
          f"[Enter = alten Wert behalten]\n")

    vertragsdaten_aktualisieren(ziel)

    storage.daten_speichern(vertraege)
    print(f"\nVertrag '{ziel[config.KEY_NAME]}' erfolgreich aktualisiert.")
    terminal.warte_2s()


def vertrag_loeschen(vertraege):
    """US-09: Löscht einen Vertrag nach ID"""
    terminal.bildschirm_leeren()
    terminal.zeige_titel("Vertrag löschen")

    if not vertraege:
        print(terminal.MSG_KEINE_VERTRAEGE)
        terminal.warte_2s()
        return

    # Übersicht aller Verträge anzeigen
    print("\nVorhandene Verträge:")
    terminal.zeige_tabelle(vertraege)

    # Prüfung Eingabe (Zahl)
    ziel = vertrag_suchen_id(vertraege)
    if not ziel:
        return

    bestaetigung = (input(f"Möchtest du '{ziel[config.KEY_NAME]}' "
                          f"wirklich löschen? (j/n): ").strip().lower())

    if bestaetigung == "j":
        vertraege.remove(ziel)
        storage.daten_speichern(vertraege)
        print("Vertrag erfolgreich gelöscht.")
        terminal.warte_2s()
    else:
        print("Löschen abgebrochen.")
        terminal.warte_2s()


def fortlaufende_id_erstellen(vertraege):
    """Erstellt eine Fortlaufende ID für den Vertrag"""
    neue_id = max([v[config.KEY_ID] for v in vertraege], default=0) + 1
    return neue_id


def vertragnamen_erfassen():
    """Erfasst einen neuen Namen für einen Vertrag"""
    name = input("Name des Vertages / Abo: ").strip()
    while not name:
        print("Der Name darf nicht leer sein!")
        name = input("Name des Vertrages / Abo: ").strip()
    return name


def kategorie_erfassen():
    """Erfasst eine neue Kategorie für einen Vertrag"""
    kategorie = input("Kategorie (z.B. Streaming, Krankenkasse) "
    "[Standard: Sonstiges]: ").strip().capitalize()
    if not kategorie:
        kategorie = "Sonstiges"
    return kategorie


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


def zahlungsrhythmus_erfassen():
    """Erfasst einen neuen Zahlungsrhythmus für """
    rhythmus_eingabe = input(
        "Zahlungsrhythmus ([m]onatlich / [j]ährlich) [Standard: m]: "
        ).strip().lower()
    if rhythmus_eingabe in ["j", "jährlich", "jaehrlich"]:
        rhythmus = "jährlich"
    else:
        rhythmus = "monatlich"
    return rhythmus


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
            if frist_tage <0:
                print(terminal.MSG_POSITIVE_ZAHL)
            else:
                break
        except ValueError:
            print(terminal.MSG_UNGUELTIGE_EINGABE)
    return frist_tage


def notitz_erfassen():
    """Erfasst eine neue Notitz für einen Vertrag"""
    notiz = input("Kurze Notiz (z.B. Kundennummer) [optional]: ").strip()
    return notiz


def vertrag_suchen_id(vertraege):
    """Fragt nach der ID des Vertrags und gibt diesen zurück oder None"""
    try:
            ziel_id = int(input("Gib die ID des Vertrags ein: "))
    except ValueError:
        print(terminal.MSG_UNGUELTIGE_EINGABE)
        terminal.warte_2s()
        return None

    for vertrag in vertraege:
        if vertrag[config.KEY_ID] == ziel_id:
            return vertrag
    
    # Prüfung eingegebene Zahl in Vertrag IDs vorhanden
    print(f"Vertrag mit ID {ziel_id} nicht gefunden.")
    terminal.warte_2s()
    return None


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

    # Zahlungsrythmus (monatlich / jährlich)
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

    # Notiz
    eingabe = input(f"Notiz [{ziel[config.KEY_NOTIZ]}]: ").strip()
    if eingabe:
        ziel[config.KEY_NOTIZ] = eingabe
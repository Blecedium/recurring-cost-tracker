"""Vertragsverwaltung und -bearbeitung"""


from modules import terminal
from modules import storage
from modules import config
from modules import contract_input


# (Cyrill Schreyvogel)
def vertrag_erfassen(vertraege):
    """US-01: Erfasst einen Vertrag und fügt diesen der Liste hinzu"""
    terminal.bildschirm_leeren()
    terminal.zeige_titel("Neuen Vertrag erfassen")

    neue_id = fortlaufende_id_erstellen(vertraege)
    name = contract_input.vertragnamen_erfassen()
    kategorie = contract_input.kategorie_erfassen()
    betrag = contract_input.betrag_erfassen() 
    rhythmus = contract_input.zahlungsrhythmus_erfassen()
    ablaufdatum = contract_input.ablaufdatum_erfassen()
    frist_tage = contract_input.kuendigungsfrist_erfassen()
    notiz = contract_input.notitz_erfassen()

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


# (Cyrill Schreyvogel)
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


# (Cyrill Schreyvogel)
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

    contract_input.vertragsdaten_aktualisieren(ziel)

    storage.daten_speichern(vertraege)
    print(f"\nVertrag '{ziel[config.KEY_NAME]}' erfolgreich aktualisiert.")
    terminal.warte_2s()


# (Thilaxan Balachandran)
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


# (Cyrill Schreyvogel)
def fortlaufende_id_erstellen(vertraege):
    """Erstellt eine Fortlaufende ID für den Vertrag"""
    neue_id = max([v[config.KEY_ID] for v in vertraege], default=0) + 1
    return neue_id


# (Cyrill Schreyvogel)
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
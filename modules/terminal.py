"""Hilfsfunktionen für die Benutzeroberfläche und Textausgaben"""


import os
import subprocess
import time
from modules import storage
from modules import config


# Wiederkehrende Text-Variablen
MSG_KEINE_VERTRAEGE = "\nKeine Verträge vorhanden."
MSG_UNGUELTIGE_EINGABE = "\nUngültige Eingabe."
MSG_ZURUECK_MENU = "\nDrücke [Enter], um zurückzukehren..."
MSG_POSITIVE_ZAHL = "\nBitte eine gültige Zahl grösser als 0 eingeben."
MSG_MENU_ZAHLEN_UNGUELTIG = "\nUngültige Eingabe. " \
"Bitte eine Zahl (0-6) eingeben."
MSG_SUBMENU_ZAHLEN_UNGUELTIG = (
    "\nUngültige Eingabe. "
    "Bitte eine Zahl (0-5) eingeben."
)
MSG_DATUM_UNGUELTIG = (
    "\nUngültiges Format! Bitte YYYY-MM-DD "
    "eingeben (z.B. 2026-12-13)."
)


# (Cyrill Schreyvogel)
def bildschirm_leeren():
    """Funktion um das Terminal zu leeren"""
    command = "cls" if os.name == "nt" else "clear"
    subprocess.run(command, shell=True)
    print("\n")


# (Cyrill Schreyvogel)
def zeige_menu():
    """Gibt das Menu in der Konsole aus"""
    bildschirm_leeren()
    print("=" * 35)
    print("   RECURRING COST TRACKER")
    print("=" * 35)
    print("1: Neuen Vertrag erfassen")
    print("2: Verträge anzeigen (Übersicht und Filtern)")
    print("3: Vertrag bearbeiten")
    print("4: Vertrag löschen")
    print("5: Monatskosten und Budget prüfen")
    print("6: Verträge als Textdatei exportieren")
    print("0: Programm beenden")
    print("=" * 35)


# (Cyrill Schreyvogel)
def zeige_untermenu():
    """Gibt das Untermenü für die Anzeigen Funktionen aus"""
    bildschirm_leeren()
    print("=" * 35)
    print("  VERTRÄGE ANZEIGEN UND AUSWERTEN")
    print("=" * 35)
    print("1: Gesamtübersicht (alle Verträge)")
    print("2: Nach Kategorie filtern")
    print("3: Kurze Kündigungsfristen (<= 30 Tage)")
    print("4: Nach Monatskosten sortieren")
    print("5: Nach Vertragsnamen suchen")
    print("0: Zurück zum Hauptmenü")
    print("=" * 35)


# (Cyrill Schreyvogel)
def warte_2s():
    """Lässt das Terminal 2 Sek. warten"""
    time.sleep(2)


# (Cyrill Schreyvogel)
def warte_4s():
    """Lässt das Terminal 4 Sek. warten"""
    time.sleep(4)


# (Cyrill Schreyvogel)
def pause_enter():
    """Pausiert bis Enter grdrückt wird"""
    input(MSG_ZURUECK_MENU)


# (Cyrill Schreyvogel)
def zeige_titel(titel):
    """Gibt die Überschrift des Abschnittes aus"""
    print(f"\n--- {titel.upper()} ---")


# (Cyrill Schreyvogel)
def zeige_willkommen():
    """Willkommens Nachricht"""
    print("=" * 55)
    print("WILLKOMMEN BEIM RECURRING COST TRACKER")
    print("Verwalte deine laufenden Fixkosten, behalte dein Budget")
    print("=" * 55 + "\n")


# (Cyrill Schreyvogel)
def menu_auswahl_abfrage(max_option):
    """Fragt die Menuabwahl ab und wandelt diese in eine Zahl um."""
    eingabe = input(f"Bitte wähle eine Ansicht (0-{max_option}): ").strip()
    try:
        return int(eingabe)
    except ValueError:
        return -1


# (Cyrill Schreyvogel)
def zeige_tabelle(vertraege):
    """Gibt eine formatierte Tabelle der Verträge aus inkl. Details"""
    print(
        f"{'ID':<4} | {'Name':<15} | {'Kategorie':<12} | {'Betrag':<11} |"
        f" {'Rhythmus':<10} | {'Ablauf':<10} | {'Frist':<9} | {'Notiz'}"
        )
    print("=" * 102)

    for vertrag in vertraege:
        # Wenn kein Ablaufdatum existiert dann "-" (Babith Sinnathurai)
        ablauf = (
            vertrag[config.KEY_ABLAUFDATUM] 
            if vertrag.get(config.KEY_ABLAUFDATUM) else "-"
            )

        # Rythmus Standard = monatlich (Babith Sinnathurai)
        rhythmus = vertrag.get(config.KEY_RHYTHMUS, "monatlich")

        print(
            f"{vertrag[config.KEY_ID]:<4} | {vertrag[config.KEY_NAME]:<15} |"
            f" {vertrag[config.KEY_KATEGORIE]:<12} | "
            f"{vertrag[config.KEY_BETRAG]:<7.2f} CHF | {rhythmus:<10} | "
            f"{ablauf:<10} | {vertrag[config.KEY_FRIST]:<4} Tage |"
            f" {vertrag[config.KEY_NOTIZ]}")
    print("=" * 102)


# (Cyrill Schreyvogel)
def programm_ende(vertraege):
    """Gibt eine Nachricht und speichert die Verträge in der Datei."""
    print("Programm wird beendet. Tschüss!")
    storage.daten_speichern(vertraege)


# (Cyrill Schreyogel)
def leere_vertraege(vertraege):
    """Prüft, ob die Liste leer ist, also keine Verträge hat"""
    if not vertraege:
        print(MSG_KEINE_VERTRAEGE)
        warte_2s()
        return True
    return False
"""Auswertungs-, Filter- und Sortierfunktionen"""


import terminal
import contracts
import calculations


def kategorie_filtern(vertraege):
    """US-07: Nach Kategorie filtern"""
    terminal.clear_screen()
    terminal.zeige_titel("Nach Kategorie filtern")
    if not vertraege:
        print(terminal.MSG_KEINE_VERTRAEGE)
        terminal.wait_2s()
        return
    
    # Leere Liste & keine Duplikate
    gewaehlte_kat = kategorie_auswaehlen(vertraege)
    if not gewaehlte_kat:
        return

    # Gefundene Verträge in neuer Liste sammeln
    gefundene = []
    for vertrag in vertraege:
           if vertrag["kategorie"] == gewaehlte_kat:
            gefundene.append(vertrag)

    # Ergebnisse in einer Liste ausgegeben
    terminal.clear_screen()
    terminal.zeige_titel(f"Verträge in Kategorie '{gewaehlte_kat}'")
    terminal.zeige_tabelle(gefundene)

    # Warten auf Input
    terminal.pause_enter()


def kategorie_auswaehlen(vertraege):
    """Zeigt Kategorien an und lässt User eine auswählen
    gibt die Ausgewähle Kategorie dann zurück oder None"""
    kategorien = []
    for vertrag in vertraege:
        if vertrag["kategorie"] not in kategorien:
            kategorien.append(vertrag["kategorie"])

    # Verfügbare Kategorien angeben
    print("Verfügbare Kategorien")
    zaehler = 1
    for kat in kategorien:
        print(f" {zaehler}: {kat}")
        zaehler += 1

    # Benutzereingabe & Umrechnung auf Listen-Index 
    eingabe = input(f"Bitte wähle eine Kategorie (1-{len(kategorien)}): ").strip()
    try:
        index = int(eingabe) - 1
        if index < 0:
            raise IndexError
        return kategorien[index]
    except (ValueError, IndexError):
        print("Ungültige Auswahl! Bitte eine gültige Zahl aus der Liste eintragen.")
        terminal.wait_2s()
        return None


def kurze_fristen_anzeigen(vertraege):
    """US-08 Kündigungsfrist überprüfen"""
    terminal.clear_screen()
    terminal.zeige_titel("Verträge mit kurzer Kündigungsfrist (<= 30 Tage)")

    if not vertraege:
        print(terminal.MSG_KEINE_VERTRAEGE)
        terminal.wait_2s()
        return

    # Filtern nach Frist <= 30 Tage
    kurze_fristen = []
    for vertrag in vertraege:
        if vertrag["frist_tage"] <= 30:
            kurze_fristen.append(vertrag)

    if not kurze_fristen:
        print("Keine Verträge mit kurzer Kündigungsfrist vorhanden.")
    else:
        terminal.zeige_tabelle(kurze_fristen)

    terminal.pause_enter()
    

def kosten_sortieren(vertraege):
    """"Sortiert die vorhandenen Verträge nach den Monatskosten (teuerste zu oberst)"""
    terminal.clear_screen()
    terminal.zeige_titel("VERTRÄGE NACH KOSTEN SORTIERT (TEUERSTE ZUERST)")

    # Prüfen, ob die Liste leer ist
    if not vertraege:
        print(terminal.MSG_KEINE_VERTRAEGE)
        terminal.wait_2s()
        return

    sortierte_vertraege = vertraege_sortieren_kosten(vertraege)

    # Tabellenkopf mit f-Strings formatieren (< linksbündig)
    print(f"{'ID':<4} | {'Name':<15} | {'Kategorie':<12} | {'Monatsbetrag':<14} | {'Notiz'}")
    print("=" * 70)
    for v in sortierte_vertraege:
        monats_chf = calculations.monatsbetrag_berechnen(v["betrag"], v["rhythmus"])
        print(f"{v['id']:<4} | {v['name']:<15} | {v['kategorie']:<12} | {monats_chf:<10.2f} CHF | {v['notiz']}")
    print("=" * 70)

    # Pause via Input(), bis der Nutzer Enter drückt
    terminal.pause_enter()


def vertraege_sortieren_kosten(vertraege):
    """Alias vs Copy: Mit slicing [:] eine echte Kopie anlegen,
    damit die Originale-Reihenfolge der Vertäge in vertraege nicht verändert wird."""
    sortierte_vertraege = vertraege[:]

    # (Nested Loops): Verschachtelte for-Schleifen zur Sortierung
    anzahl = len(sortierte_vertraege)
    for i in range(anzahl):
        for j in range(i + 1, anzahl):
            # Monatskosten über calculations funktion berechnen
            preis_j = calculations.monatsbetrag_berechnen(
                sortierte_vertraege[j]["betrag"], sortierte_vertraege[j]["rhythmus"]
                )
            preis_i = calculations.monatsbetrag_berechnen(
                sortierte_vertraege[i]["betrag"], sortierte_vertraege[i]["rhythmus"]
                )

            # Wenn hinterer Vertrag teurer, tauschen
            if preis_j > preis_i:
                temp = sortierte_vertraege[i]
                sortierte_vertraege[i] = sortierte_vertraege[j]
                sortierte_vertraege[j] = temp
    return sortierte_vertraege


def untermenu_anzeigen(vertraege):
    """Steuert das Untermenu für die verschiedenen Ansichten"""

    # Falls keine Verträge vorhanden sind, direkt abweisen
    if not vertraege:
        print(terminal.MSG_KEINE_VERTRAEGE)
        terminal.wait_2s()
        return

    # Eingabe aufforderung und prüfung der Eingabe
    while True:
        terminal.show_submenu()
        choice_input = input("Bitte wähle eine Ansicht (0-5): ").strip()
        try:
            sub_choice = int(choice_input)
        except ValueError:
            print(terminal.MSG_SUBMENU_ZAHLEN_UNGUELTIG)
            terminal.wait_2s()
            continue

        if sub_choice == 1:
            contracts.uebersicht_anzeigen(vertraege)
        elif sub_choice == 2:
            kategorie_filtern(vertraege)
        elif sub_choice == 3:
            kurze_fristen_anzeigen(vertraege)
        elif sub_choice == 4:
            kosten_sortieren(vertraege)
        elif sub_choice == 5:
            vertrag_suchen(vertraege)
        elif sub_choice == 0:
            break
        else:
            print(terminal.MSG_SUBMENU_ZAHLEN_UNGUELTIG)
            terminal.wait_2s()


def vertrag_suchen(vertraege):
    """US-11: Nach dem Namen eines Abos suchen"""
    terminal.clear_screen()
    print("\n--- VERTRAG NACH NAMEN SUCHEN ---")

    if not vertraege:
        print("Keine Verträge vorhanden.")
        input("\nDrücke [ENTER], um zum Hauptmenü zurückzukehren...")
        return
    suchbegriff = input("Suchbegriff eingeben (z.B. Spotify): ").strip().lower()
    
    while not suchbegriff:
        print("Der Suchbegriff darf nicht leer sein!")
        suchbegriff = input("Suchbegriff eingeben (z.B. Spotify): ").strip().lower()

    gefundene = []
    for vertrag in vertraege:
        if suchbegriff in vertrag["name"].lower():
            gefundene.append(vertrag)

    print()
    if not gefundene:
        print(f'Kein Vertrag mit dem Suchbegriff "{suchbegriff}" gefunden.')
    else:
        print(f"--- Suchergebnisse für '{suchbegriff}' ---")
        print(f"{'ID':<4} | {'Name':<15} | {'Kategorie':<12} | {'Betrag':<10} | {'Frist':<8} | {'Notiz'}")
        print("=" * 70)
        for v in gefundene:
            print(f"{v['id']:<4} | {v['name']:<15} | {v['kategorie']:<12} | {v['betrag']:<7.2f} CHF | {v['frist_tage']:<4} Tage | {v['notiz']}")

    input("\nDrücke [ENTER], um zum Hauptmenü zurückzukehren...")
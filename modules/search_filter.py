"""Auswertungs-, Filter- und Sortierfunktionen"""


from modules import terminal
from modules import contracts
from modules import calculations
from modules import config


# (Thilaxan Balachandran)
def kategorie_filtern(vertraege):
    """US-07: Nach Kategorie filtern"""
    terminal.bildschirm_leeren()
    terminal.zeige_titel("Nach Kategorie filtern")
    if not vertraege:
        print(terminal.MSG_KEINE_VERTRAEGE)
        terminal.warte_2s()
        return
    
    # Leere Liste & keine Duplikate
    gewaehlte_kat = kategorie_auswaehlen(vertraege)
    if not gewaehlte_kat:
        return

    # Gefundene Verträge in neuer Liste sammeln
    gefundene = []
    for vertrag in vertraege:
           if vertrag[config.KEY_KATEGORIE] == gewaehlte_kat:
            gefundene.append(vertrag)

    # Ergebnisse in einer Liste ausgegeben
    terminal.bildschirm_leeren()
    terminal.zeige_titel(f"Verträge in Kategorie '{gewaehlte_kat}'")
    terminal.zeige_tabelle(gefundene)

    # Warten auf Input
    terminal.pause_enter()


# (Thilaxan Balachandran)
def kategorie_auswaehlen(vertraege):
    """Zeigt Kategorien an und lässt User eine auswählen
    gibt die Ausgewähle Kategorie dann zurück oder None"""
    kategorien = []
    for vertrag in vertraege:
        if vertrag[config.KEY_KATEGORIE] not in kategorien:
            kategorien.append(vertrag[config.KEY_KATEGORIE])

    # Verfügbare Kategorien angeben
    print("Verfügbare Kategorien")
    zaehler = 1
    for kat in kategorien:
        print(f" {zaehler}: {kat}")
        zaehler += 1

    # Benutzereingabe & Umrechnung auf Listen-Index 
    eingabe = input(f"Bitte wähle eine Kategorie "
                    f"(1-{len(kategorien)}): ").strip()
    try:
        index = int(eingabe) - 1
        if index < 0:
            raise IndexError
        return kategorien[index]
    except (ValueError, IndexError):
        print(
            "Ungültige Auswahl! Bitte eine gültige Zahl "
            "aus der Liste eintragen."
            )
        terminal.warte_2s()
        return None


# (Thilaxan Balachandran)
def kurze_fristen_anzeigen(vertraege):
    """US-08 Kündigungsfrist überprüfen"""
    terminal.bildschirm_leeren()
    terminal.zeige_titel("Verträge mit kurzer Kündigungsfrist (<= 30 Tage)")

    if not vertraege:
        print(terminal.MSG_KEINE_VERTRAEGE)
        terminal.warte_2s()
        return

    # Filtern nach Frist <= 30 Tage
    kurze_fristen = []
    for vertrag in vertraege:
        if vertrag[config.KEY_FRIST] <= 30:
            kurze_fristen.append(vertrag)

    if not kurze_fristen:
        print("Keine Verträge mit kurzer Kündigungsfrist vorhanden.")
    else:
        terminal.zeige_tabelle(kurze_fristen)

    terminal.pause_enter()
    

# (Vituschan Jeyatharan)
def kosten_sortieren(vertraege):
    """"Sortiert die vorhandenen Verträge 
    nach den Monatskosten (teuerste zu oberst)"""
    terminal.bildschirm_leeren()
    terminal.zeige_titel("VERTRÄGE NACH KOSTEN SORTIERT (TEUERSTE ZUERST)")

    # Prüfen, ob die Liste leer ist
    if not vertraege:
        print(terminal.MSG_KEINE_VERTRAEGE)
        terminal.warte_2s()
        return

    sortierte_vertraege = vertraege_sortieren_kosten(vertraege)

    # Tabellenkopf mit f-Strings formatieren (< linksbündig)
    print(
        f"{'ID':<4} | {'Name':<15} | {'Kategorie':<12} | "
        f"{'Monatsbetrag':<14} | {'Notiz'}"
        )
    print("=" * 70)
    for v in sortierte_vertraege:
        monats_chf = calculations.monatsbetrag_berechnen(
            v[config.KEY_BETRAG], v[config.KEY_RHYTHMUS]
            )
        print(
            f"{v[config.KEY_ID]:<4} | {v[config.KEY_NAME]:<15} | "
            f"{v[config.KEY_KATEGORIE]:<12} | {monats_chf:<10.2f} CHF | "
            f"{v[config.KEY_NOTIZ]}"
            )
    print("=" * 70)

    # Pause via Input(), bis der Nutzer Enter drückt
    terminal.pause_enter()


# (Vituschan Jeyatharan)
def vertraege_sortieren_kosten(vertraege):
    """Alias vs Copy: Mit slicing [:] eine echte Kopie anlegen,
    damit die Originale-Reihenfolge der Vertäge 
    in vertraege nicht verändert wird."""
    sortierte_vertraege = vertraege[:]

    # (Nested Loops): Verschachtelte for-Schleifen zur Sortierung
    anzahl = len(sortierte_vertraege)
    for i in range(anzahl):
        for j in range(i + 1, anzahl):
            # Monatskosten über calculations funktion berechnen
            preis_j = calculations.monatsbetrag_berechnen(
                sortierte_vertraege[j][config.KEY_BETRAG], 
                sortierte_vertraege[j][config.KEY_RHYTHMUS]
                )
            preis_i = calculations.monatsbetrag_berechnen(
                sortierte_vertraege[i][config.KEY_BETRAG], 
                sortierte_vertraege[i][config.KEY_RHYTHMUS]
                )

            # Wenn hinterer Vertrag teurer, tauschen
            if preis_j > preis_i:
                temp = sortierte_vertraege[i]
                sortierte_vertraege[i] = sortierte_vertraege[j]
                sortierte_vertraege[j] = temp
    return sortierte_vertraege


# (Cyrill Schreyvogel)
def untermenu_anzeigen(vertraege):
    """Steuert das Untermenu für die verschiedenen Ansichten"""

    # Falls keine Verträge vorhanden sind, direkt abweisen
    if not vertraege:
        print(terminal.MSG_KEINE_VERTRAEGE)
        terminal.warte_2s()
        return

    # Eingabe aufforderung und prüfung der Eingabe
    while True:
        terminal.zeige_untermenu()
        auswahl = terminal.menu_auswahl_abfrage(5)

        if auswahl == 1:
            contracts.uebersicht_anzeigen(vertraege)
        elif auswahl == 2:
            kategorie_filtern(vertraege)
        elif auswahl == 3:
            kurze_fristen_anzeigen(vertraege)
        elif auswahl == 4:
            kosten_sortieren(vertraege)
        elif auswahl == 5:
            vertrag_suchen(vertraege)
        elif auswahl == 0:
            break
        else:
            print(terminal.MSG_SUBMENU_ZAHLEN_UNGUELTIG)
            terminal.warte_2s()


# (Vituschan Jeyatharan)
def vertrag_suchen(vertraege):
    """US-11: Nach dem Namen eines Abos suchen"""
    terminal.bildschirm_leeren()
    terminal.zeige_titel("VERTRAG NACH NAMEN SUCHEN")

    if not vertraege:
        print(terminal.MSG_KEINE_VERTRAEGE)
        terminal.pause_enter()
        return
    suchbegriff = input(
        "Suchbegriff eingeben (z.B. Spotify): "
        ).strip().lower()
    
    while not suchbegriff:
        print(terminal.MSG_UNGUELTIGE_EINGABE)
        suchbegriff = input(
            "Suchbegriff eingeben (z.B. Spotify): "
            ).strip().lower()

    gefundene = []
    for vertrag in vertraege:
        if suchbegriff in vertrag[config.KEY_NAME].lower():
            gefundene.append(vertrag)

    print()
    if not gefundene:
        print(f"Kein Vertrag mit dem Suchbegriff '{suchbegriff}' gefunden.")
    else:
        terminal.zeige_titel(f"Suchergebnisse für '{suchbegriff}'")
        terminal.zeige_tabelle(gefundene)

    terminal.pause_enter()
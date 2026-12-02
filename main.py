"""Recurring Cost Tracker - Hauptprogramm"""


<<<<<<< HEAD
import calculations
import config
import contracts
import search_filter
import storage
import terminal
=======
from modules import calculations
from modules import contracts
from modules import search_filter
from modules import storage
from modules import terminal
>>>>>>> 3694455e36d92657adf8deb14410994d5a9f61de


def main():
    """Zur Steuerung der Konsole und für den Kontrollfluss."""
    terminal.bildschirm_leeren()
    terminal.zeige_willkommen()

    vertraege = storage.daten_laden()
    config.MAX_BUDGET = storage.budget_laden()

    # US-04: Erinnerung vor dem Menu anzeigen
    hat_warnung = calculations.ablauf_erinnerung_pruefen(vertraege)
    if hat_warnung:
        terminal.pause_enter()
    else:
        terminal.warte_4s()

    while True:
        terminal.zeige_menu()
        auswahl = terminal.menu_auswahl_abfrage(5)

        if auswahl == 1:
            contracts.vertrag_erfassen(vertraege)
        elif auswahl == 2:
            search_filter.untermenu_anzeigen(vertraege)
        elif auswahl == 3:
            contracts.vertrag_bearbeiten(vertraege)
        elif auswahl == 4:
            contracts.vertrag_loeschen(vertraege)
        elif auswahl == 5:
            calculations.monatsauswertung_anzeigen(vertraege)
        elif auswahl == 0:
            terminal.programm_ende(vertraege)
            break
        else:
            print(terminal.MSG_MENU_ZAHLEN_UNGUELTIG)
            terminal.warte_2s()

if __name__ == "__main__":
    main()
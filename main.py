"""Recurring Cost Tracker - Hauptprogramm"""


from modules import calculations
from modules import contracts
from modules import search_filter
from modules import storage
from modules import terminal


def main():
    """Zur Steuerung der Konsole und für den Kontrollfluss."""
    terminal.clear_screen()
    terminal.zeige_willkommen()

    vertraege = storage.daten_laden()

    # US-04: Erinnerung vor dem Menu anzeigen
    hat_warnung = calculations.ablauf_erinnerung_pruefen(vertraege)
    if hat_warnung:
        terminal.pause_enter()
    else:
        terminal.wait_4s()

    while True:
        terminal.show_menu()
        choice = terminal.menu_auswahl_abfrage(5)

        if choice == 1:
            contracts.vertrag_erfassen(vertraege)
        elif choice == 2:
            search_filter.untermenu_anzeigen(vertraege)
        elif choice == 3:
            contracts.vertrag_bearbeiten(vertraege)
        elif choice == 4:
            contracts.vertrag_loeschen(vertraege)
        elif choice == 5:
            calculations.monatsauswertung_anzeigen(vertraege)
        elif choice == 0:
            terminal.programm_ende(vertraege)
            break
        else:
            print(terminal.MSG_MENU_ZAHLEN_UNGUELTIG)
            terminal.wait_2s()

if __name__ == "__main__":
    main()
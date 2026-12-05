"""Finanzmathematische Logik und Datumsberechnungen"""


from datetime import date
from modules import config
from modules import storage
from modules import terminal


# (Babith Sinnathurai)
def tage_bis_datum(ablaufdatum_str):
    """Berechnet die verbleibenden Tage bis zum Ablaufdatum.
    Liest das Format 'YYYY-MM-DD' ein."""
    try:
        teile = ablaufdatum_str.split("-")
        jahr = int(teile[0])
        monat = int(teile[1])
        tag = int(teile[2])

        ablauf = date(jahr, monat, tag)
        heute = date.today()
        return (ablauf - heute).days
    except (ValueError, IndexError, AttributeError):
        return 999


# (Babith Sinnathurai)
def ablauf_erinnerung_pruefen(vertraege):
    """Liegt das Ablaufdatum eines Abos in 7 oder weniger Tagen 
    in der Zukunft, wird direkt beim Start der Anwendung vor 
    dem Hauptmenü eine Warnmeldung ausgegeben."""
    warnungen_vorhanden = False
    for vertrag in vertraege:
        if (
            config.KEY_ABLAUFDATUM not in vertrag 
            or not vertrag[config.KEY_ABLAUFDATUM]
            ):
            continue

        verbleibende_tage = tage_bis_datum(vertrag[config.KEY_ABLAUFDATUM])

        # liegt in 7 oder weniger Tagen in der Zukunft (0 bis 7 Tage)
        if 0 <= verbleibende_tage <= 7:
            print(
                f"Warnung: Das Abonnement '{vertrag[config.KEY_NAME]}' läuft "
                f"in {verbleibende_tage} Tagen ab "
                f"am {vertrag[config.KEY_ABLAUFDATUM]}!"
                )
            warnungen_vorhanden = True
    if warnungen_vorhanden:
        print("=" * 35)
    return warnungen_vorhanden


# (Babith Sinnathurai)
def monatsbetrag_berechnen(betrag, rhythmus):
    """US-05: Rechnet nicht-monatliche Verträge auf Monatsbetrag um."""
    rhythmus_bereinigt = rhythmus.strip().lower()
    if rhythmus_bereinigt == "jährlich" or rhythmus_bereinigt == "jaerlich":
        return betrag / 12.0
    # Standard: monatlich
    else:
        return betrag


# (Babith Sinnathurai)
def monatsueberblick_anzeigen(vertraege):
    """
    Finanzielle Monatsauswertung:
    - Umrechnung auf Monatsbeträge
    - Gruppierung nach Kategorie mit Zwischensummen
    - Gesamttotal aller Fixkosten
    """
    if len(vertraege) == 0:
        print(terminal.MSG_KEINE_VERTRAEGE)
        return 0.0

    # Alle eindeutigen Kategorien sammeln
    kategorien = set()
    for vertrag in vertraege:
        kategorien.add(vertrag[config.KEY_KATEGORIE])

    gesamttotal = 0.0
    terminal.zeige_titel("Finanzieller Monatsüberblick")

    for kat in sorted(kategorien):
        print(f"\nKategorie: {kat}")
        zwischensumme = 0.0

        for vertrag in vertraege:
            if vertrag[config.KEY_KATEGORIE] == kat:
                monatlicher_anteil = monatsbetrag_berechnen(
                    vertrag[config.KEY_BETRAG], vertrag[config.KEY_RHYTHMUS])
                zwischensumme += monatlicher_anteil
                print(
                    f"  - {vertrag[config.KEY_NAME]}: CHF "
                    f"{monatlicher_anteil:.2f}/Mt. "
                    f"({vertrag[config.KEY_BETRAG]:.2f} "
                    f"{vertrag[config.KEY_RHYTHMUS]})"
                    )

        print(f"--> Zwischensumme {kat}: CHF {zwischensumme:.2f}")
        gesamttotal += zwischensumme

    print("-" * 35)
    print(f"Gesamttotal Monatskosten: CHF {gesamttotal:.2f}")
    print("=" * 35 + "\n")

    return gesamttotal


# (Vituschan Jeyatharan)
def budget_anpassen():
    """Fragt das gewünschte Maximalbudget beim Benutzer im Terminal ab.
    Drückt der Benutzer nur [Enter] wird "Aktuelles Maximalbudget" genutzt."""
    print(f"Aktuelles Maximalbudget: CHF {config.MAX_BUDGET:.2f}")

    while True:
        eingabe = input(
            "Neues Maximalbudget in CHF eingeben "
            "(oder [Enter] zum Beibehalten): "
            ).strip()

        if eingabe == "":
            return config.MAX_BUDGET

        try:
            neues_budget = float(eingabe)
            if neues_budget <= 0:
                print("Fehler: Das Budget muss grösser als 0 CHF sein.")
            else:
                config.MAX_BUDGET = neues_budget
                storage.budget_speichern(config.MAX_BUDGET)
                print(
                    f"Maximalbudget wurde auf CHF "
                    f"{config.MAX_BUDGET:.2f} gesetzt."
                    )
                return config.MAX_BUDGET
        except ValueError:
            print(
                "Ungültige Eingabe! Bitte eine Zahl eingeben (z. B. 250.00)."
                )


# (Babith Sinnathurai)
def budget_pruefen(vertraege, max_budget):
    """US-06: Warnung bei >= 90 % Auslastung des Monatsbudgets."""
    if max_budget <= 0:
        return

    monatliche_gesamtkosten = 0.0

    for vertrag in vertraege:
        monatliche_gesamtkosten += monatsbetrag_berechnen(
            vertrag[config.KEY_BETRAG], vertrag[config.KEY_RHYTHMUS]
        )

    grenzwert = max_budget * 0.90

    if monatliche_gesamtkosten >= grenzwert:
        print(
            "Achtung: Nur noch weniger als 10 % des Monatsbudgets verfügbar!"
            )


# (Cyrill Schreyvogel)
def monatsauswertung_anzeigen(vertraege):
    """Kombinierte Funktion
    Monats- und Budgetauswertung"""
    terminal.bildschirm_leeren()
    budget_anpassen()
    print()
    monatsueberblick_anzeigen(vertraege)
    budget_pruefen(vertraege, config.MAX_BUDGET)
    terminal.pause_enter()
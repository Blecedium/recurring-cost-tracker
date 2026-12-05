"""Exportfunktionen für die Verträge"""
from modules import config
from modules import terminal


# (Thilaxan Balachandran)
def vertrag_als_text_formatieren(vertrag):
    """Formatiert einen einzelnen Vertrag als lesbaren Textblock."""
    # .get() verhindert einen KeyError, falls optionale Felder im Dictionary fehlen.
    ablauf = (
            vertrag[config.KEY_ABLAUFDATUM]
            if vertrag.get(config.KEY_ABLAUFDATUM) else "-"
    )
    notiz = (
        vertrag[config.KEY_NOTIZ]
        if vertrag.get(config.KEY_NOTIZ) else "-"
    )

    # In lesbaren Text umwandeln
    return (
        f"ID:              {vertrag[config.KEY_ID]}\n"
        f"Name:            {vertrag[config.KEY_NAME]}\n"
        f"Kategorie:       {vertrag[config.KEY_KATEGORIE]}\n"
        # Betrag auf 2 Nachkommastellen runden für einheitliche CHF-Darstellung
        f"Betrag:          CHF {vertrag[config.KEY_BETRAG]:.2f} " 
        f"({vertrag[config.KEY_RHYTHMUS]})\n"
        f"Ablaufdatum:     {ablauf}\n"
        f"Kündigungsfrist: {vertrag[config.KEY_FRIST]} Tage\n"
        f"Notiz:           {notiz}\n"
        # Trennlinie zur optischen Abgrenzung zwischen den einzelnen Verträgen
        + "-" * 60 + "\n"   
    )


# (Thilaxan Balachandran)
def daten_als_txt_exportieren(vertraege):
    """Exportiert alle Verträge übersichtlich in eine Textdatei."""
    terminal.bildschirm_leeren()
    terminal.zeige_titel("Verträge als Textdatei exportieren")

    # Export abbrechen, um keine leere Textdatei zu erzeugen
    if not vertraege:
        print(terminal.MSG_KEINE_VERTRAEGE)
        terminal.warte_2s()
        return


    with open(config.EXPORT_PFAD, "w", encoding="utf-8") as datei:
    # am Ende automatisch. 'datei.write()' schreibt den Text direkt in die Datei.
        datei.write("=" * 60 + "\n")
        datei.write("          RECURRING COST TRACKER - VERTRAGSEXPORT\n")
        datei.write("=" * 60 + "\n\n")
        for vertrag in vertraege:
            datei.write(vertrag_als_text_formatieren(vertrag))

# Rückmeldung für den Nutzer, wo die Datei gespeichert wurde
    print(f"Alle Verträge wurden erfolgreich nach '{config.EXPORT_PFAD}' exportiert.")
    terminal.warte_2s()
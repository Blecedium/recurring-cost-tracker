# Control Flow & Decision Logic

Dieses Dokument beschreibt den Kontrollfluss (Control Flow) und die Entscheidungslogik (Decision Logic) für das Konsolenprogramm **Recurring Cost Tracker**

## Ablaufdiagramm (Flow Sketch)

```text
======================================================================
               FLOW SKETCH: RECURRING COST TRACKER
======================================================================

 [1. PROGRAMMSTART]
        │
        ▼
 [2. INITIALISIERUNG / OUTPUT]
        │  • Begrüssung anzeigen (terminal.zeige_willkommen)
        │  • Gespeicherte Verträge aus vertraege.json laden (storage.daten_laden)
        │  • Ablaufdaten prüfen und Warnung bei <= 7 Tagen ausgeben (US-04)
        │
        ▼
 ┌───► [3. HAUPTSCHLEIFE: WHILE TRUE (main.py)]
 │      │
 │      ▼
 │   [4. INPUT: MENÜ ANZEIGEN & AUSWAHL ABFRAGEN]
 │      │  • Zeige Optionen:
 │      │      1: Neuen Vertrag erfassen (US-01, US-12)
 │      │      2: Verträge anzeigen (Übersicht und Filtern)
 │      │      3: Vertrag bearbeiten (US-03, US-12)
 │      │      4: Vertrag löschen (US-09)
 │      │      5: Monatskosten und Budget prüfen (US-05, US-06)
 │      │      6: Verträge als Textdatei exportieren
 │      │      0: Programm beenden
 │      │  • Abfrage: choice = input("Bitte wähle eine Option (0-6): ")
 │      │
 │      ▼
 │   [5. PROCESSING: DECISION LOGIC (IF - ELIF - ELSE)]
 │      │
 │      ├── IF choice == 1:
 │      │     └─► Vertragsdaten abfragen -> Validieren -> In JSON speichern
 │      │
 │      ├── ELIF choice == 2:
 │      │     └─► UNTERMENÜ SCHLEIFE: WHILE TRUE (search_filter.py)
 │      │           ├── 1: Gesamtübersicht aller Verträge (US-02)
 │      │           ├── 2: Nach Kategorie filtern (US-07)
 │      │           ├── 3: Kurze Kündigungsfristen <= 30 Tage (US-08)
 │      │           ├── 4: Nach Monatskosten sortieren (US-10)
 │      │           ├── 5: Nach Vertragsnamen suchen (US-11)
 │      │           ├── 0: Zurück zum Hauptmenü
 │      │           └── ELSE / ValueError: Fehlermeldung (Zahl 0-5 eingeben)
 │      │
 │      ├── ELIF choice == 3:
 │      │     └─► ID abfragen -> Bestehende Daten aktualisieren -> Speichern
 │      │
 │      ├── ELIF choice == 4:
 │      │     └─► ID abfragen -> Sicherheitsabfrage (j/n) -> Löschen & Speichern
 │      │
 │      ├── ELIF choice == 5:
 │      │     └─► Budget prüfen/anpassen -> Monatsauswertung & 90%-Warnung
 │      │
 │      ├── ELIF choice == 6:
 │      │
 │      │     └─► Alle Verträge formatieren -> In vertraege_export.txt speichern
 │      ├── ELIF choice == 0:
 │      │     └─► Verabschiedung -> Daten speichern -> break (Schleife beenden)
 │      │
 │      └── ELSE / ValueError:
 │            └─► Fehlermeldung ("Ungültige Eingabe. Bitte eine Zahl (0-6) eingeben.")
 │
 └──────┴─► [Zurück zum Hauptmenü]

        │
        ▼ (nach Auswahl 0)
 [6. PROGRAMMENDE]
        │
      [STOP]
======================================================================
```

## Erläuterung der Programmsteuerung

1. **Kontrollfluss (Control Flow):**  
   Das Programm wird über eine zentrale `while True`-Schleife in `main.py` gesteuert. Dadurch bleibt das Hauptmenü nach jeder Aktion aktiv und wiederholt sich so lange, bis der Nutzer bewusst `0` eingibt und die Schleife mit `break` beendet wird. Für die verschiedenen Ansichts-, Filter- und Suchfunktionen (Option `2`) existiert eine zweite `while True`-Schleife als Untermenü in `search_filter.py`.

2. **Entscheidungslogik (Decision Logic):**  
   Die Auswertung der Menüauswahl erfolgt über eine strukturierte `if - elif - else`-Verzweigung. Jede Option ruft die zugehörige Programmfunktion auf. Bei falschen Eingaben fängt der `else`-Zweig den Fehler ab und verhindert einen Programmabsturz.

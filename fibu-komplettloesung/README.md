# Komplettlösung FIBU-Workshop – Muster zu Testzwecken GmbH 2026

Referenzlösung zur Aufgabe in [`marisudo/2026-dhbw-fibu-workshop`](https://github.com/marisudo/2026-dhbw-fibu-workshop) (`AUFGABE.md`).

## Abgabedateien

| Datei | Inhalt |
|---|---|
| `journal.csv` | 288 Buchungssätze / 846 Zeilen, Format laut Aufgabe 4.2, alle 271 Belege |
| `gewinn-und-verlust.md` | GuV nach § 275 Abs. 2 HGB (Gesamtkostenverfahren) |
| `auswertung.html` | Grafische Auswertung für den Mandanten (reines SVG/CSS/JS, offline, Hell/Dunkel) |
| `mandantenschreiben.md` | 13 Auffälligkeiten (A1–A13) mit Beleg, Rechtsnorm, Euro-Wirkung und Bitte an den Mandanten |
| `kennzahlen.md` | Die acht Pflichtzahlen |
| `fibu-analyse.md` | Abstimmung, Ergebnistreiber, Sensitivität, offene Punkte |
| `regelwerk.md` | Kontierungsregeln mit `regel_id` und Statusdefinition |
| `bilanz.md` | Kür: vorläufige Bilanz 31.12.2026 und Antwort auf die Kür-Frage |
| `pruefung-rechnungsnummern.md` | Prüfprotokoll: Sind die viermal nummerierten Belege dieselben Rechnungen? (Ja, Kopien mit verschobenem Datum) |
| `offene-fragen.md` | **Laufend gepflegt:** offene Mandantenfragen, Fragezeichen in der Lösung, Entscheidungen für den Auftraggeber |

## Die acht Zahlen

| # | Größe | Wert |
|---|---|---:|
| 1 | Belege / gebucht / beanstandet | 271 / 271 / 12 (zusätzlich 143 „offen“) |
| 2 | Umsatzerlöse 8400 | 91.860,58 € |
| 3 | Material 3400 | 165.564,29 € |
| 4 | Vorsteuer 1576 | 32.144,69 € |
| 5 | Umsatzsteuer 1776 | 17.453,48 € |
| 6 | USt-Zahllast | −14.691,21 € (Erstattung) |
| 7 | Vorläufiges Ergebnis | −95.460,92 € |
| 8 | Auffälligkeiten | 13 |

## Präsentation (5 Minuten) – Stichpunkte

1. **Zahlen:** siehe oben. Zentrale Erkenntnis: Das Ergebnis wird zur Hälfte von viermal verwendeten Rechnungsnummern bestimmt. Ohne die Wiederholungen läge es bei rund −46,6 Tsd. €. Eine Inventur fehlt.
2. **Grafik:** Verkauf und Einkauf je Monat. Der Einkauf liegt in fast jedem Monat über dem Verkauf. Juni, September und Dezember sind leer.
3. **Top-3-Auffälligkeiten:**
   - Wohnraum-Mietvertrag mit vGA-Risiko (19.920 €)
   - doppelte Lieferanten-Rechnungsnummern (97.981 € Aufwand, 18.616 € Vorsteuer)
   - doppelte eigene Rechnungsnummern (46.591 € Umsatz)
4. **Wo die KI in die Irre führen kann:**
   - Kopierer „Bürobedarf“ wird naheliegend auf 4930 oder 0480 (GWG) gebucht. Richtig ist 0490 mit AfA, weil der Preis je Gerät 899,99 € über 800 € liegt.
   - Die Mietvertrags-PDF wird schnell als „Miete 4210, fertig“ gebucht. Der Vertrag betrifft aber Wohnraum.
   - Die naive Dublettenprüfung (gleiche Datei, gleiches Datum) findet nichts. Erst die Prüfung „gleicher Lieferant + gleiche Nummer“ zeigt die Quartalskopien.

## Vorgehen und genutzte Skills

Die Skills wurden über den *find-skills*-Skill gesucht. Die CLI-Suche `npx skills find` war in dieser Umgebung blockiert, die Suche lief daher über die skills.sh-Such-API. Eingesetzt wurden die folgenden Skills, jeweils gelesen und angewandt, nicht blind übernommen:

| Skill | Quelle | Wofür genutzt |
|---|---|---|
| `journal-entry-prep` | anthropics/knowledge-work-plugins (finance) | Prüfliste je Buchung: Soll = Haben, Dubletten, Periode, Aktivierung vs. Aufwand, Belegreferenz |
| `financial-statements`, `reconciliation` | anthropics/knowledge-work-plugins (finance) | Aufbau der Abstimmung (Journal ↔ GuV ↔ USt), Stichprobenlogik, Kategorisierung offener Posten |
| `germany-einvoice` | openaccountants/openaccountants | XRechnung-/UBL-Felder, Prüfung §§ 14, 14a UStG vor Vorsteuerabzug nach § 15 UStG |
| `germany-bookkeeping` | openaccountants/openaccountants | GWG-Grenzen § 6 Abs. 2/2a EStG, Buchführungs- und Aufzeichnungspflichten §§ 146, 147 AO |
| `germany-financial-statements` | openaccountants/openaccountants | GuV-Gliederung § 275 Abs. 2 HGB |
| `germany-vat-return` | openaccountants/openaccountants | Zahllast-Logik (USt − Vorsteuer) |
| `dataviz` | eingebaut | Diagrammform, CVD-geprüfte Palette (Validator gelaufen), Hover, Tabellenansicht, Dark Mode |

Die openaccountants-Skills haben wenige Installationen und verweisen bei Einzelfragen oft an „Partner-Accountants“. Sie dienten daher nur als Gerüst für Normzitate. Die fachliche Würdigung erfolgte eigenständig.

## Reproduzieren

```bash
git clone https://github.com/marisudo/2026-dhbw-fibu-workshop.git
python3 -I _werkzeug/fibu_build.py 2026-dhbw-fibu-workshop/Belege .   # journal.csv + _werkzeug/zahlen.json
python3 -I _werkzeug/build_html.py 13                                  # auswertung.html
```

Das Skript prüft beim Lauf selbst Folgendes:

- Belege: netto + USt = brutto, Positionssumme = netto, Steuersatz 19 %
- Journal: Soll = Haben je Buchungssatz, Saldensumme 0
- Vollständigkeit: jeder der 271 Belege steht im Journal

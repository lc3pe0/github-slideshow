# FIBU-Analyse 2026 – Muster zu Testzwecken GmbH

## 1. Vollständigkeit und Abstimmung

- **Belegabgleich:** Der Bestand umfasst 271 Belege: 118 AR, 151 ER und 2 PDF. Alle 271 stehen im Journal. Das Skript bricht ab, wenn eine Belegdatei fehlt.
  - 124 Belege sind mit Wirkung gebucht: 52 AR, 70 ER und 2 PDF.
  - 147 Belege sind Rechnungskopien. Sie stehen als Nullbuchung mit Verweis auf das Original im Journal (Prüfung: `pruefung-rechnungsnummern.md`).
  - Status je Beleg: 116 `gebucht`, 2 `offen`, 153 `beanstandet`.
- **Soll = Haben:** Alle 285 Buchungssätze (693 Zeilen) sind einzeln ausgeglichen. Die Saldensumme über alle Konten ist 0,00 €. Das Skript prüft beides automatisch am geschriebenen `journal.csv`.
- **Beleg ↔ Journal:** In jedem Beleg ist netto + USt = brutto, und die Summe der Positionen ergibt den Nettobetrag. Der Steuersatz ist durchgängig 19 %. Bei drei Stichproben haben wir die Buchung von Hand nachgerechnet:
  - AR 20JJ03046 (`Invoice_549060_UBL.xml`): 315,55 + 59,95 = 375,50 ✓
  - ER Kumpfmühle 27476 (22.02.): 6.722,50 + 1.277,28 = 7.999,78 ✓
  - ER Dietrich 78997: 480,76 + 91,34 (auf 1548) = 572,10 ✓

  Bei drei Kopien haben wir den Verweis auf das Original geprüft: 20JJ03052 (Apr/Jul/Okt), Spanexempel 6831 (Aug) und Kumpfmühle 27476 (Mai/Aug/Nov). Alle zeigen 0,00 € und nennen die richtige Originaldatei ✓.
- **GuV ↔ Journal:** Die Summe der Erfolgskonten ergibt Erträge von 45.269,65 € und Aufwendungen von 91.847,77 €, also −46.578,12 €. Das entspricht Posten 17 der GuV.
- **USt ↔ Journal:** Konto 1776 (8.601,23 €) entspricht der Summe der USt der 52 Original-AR. Konto 1576 (13.747,07 €) zuzüglich 1548 (164,26 €) ergibt 13.911,33 €, die USt der 70 Original-ER. Die Zahllast beträgt 8.601,23 − 13.747,07 = **−5.145,84 €** (Erstattung).

## 2. Ergebnis und Ursachen

| Treiber | EUR | Anteil am Aufwand |
|---|---:|---:|
| Materialaufwand (3400) | 70.458,98 | 76,7 % |
| Miete Wohnung (4210) | 19.920,00 | 21,7 % |
| Grundsteuer, Abgaben, Kfz, AfA | 1.468,79 | 1,6 % |
| **Umsatzerlöse (8400)** | **45.269,65** | |

- **Erstes Quartal dominiert:** Von Januar bis März entstehen 73 % des Umsatzes (32.860,62 €) und 88 % des Materialeinkaufs (62.076,08 €). Von April bis November folgen nur noch 12.409,03 € Umsatz und 8.382,90 € Material. Juni, September und Dezember sind ohne jeden Beleg. Entweder ist das Geschäft eingebrochen, oder es fehlen Belege (A5).
- **Material:** Der Materialeinsatz ist 1,6-mal so hoch wie der Umsatz. Ohne Lageraufbau ist das für eine Schreinerei nicht plausibel. Die Inventur ist der wichtigste offene Ergebnisposten (A4). Größter Lieferant ist Farben-Fritzebeispiel mit 17.639,40 € netto, das sind 39 % des Umsatzes. Darin steckt die fragliche Doppellieferung Rg. 2001 über 4.984,00 € (A10).
- **Miete:** Die Miete entspricht 44 % des Umsatzes und betrifft eine Wohnung (A1). Würde sie als nicht betrieblich an einen Gesellschafter weiterbelastet, verbesserte sich das HGB-Ergebnis um 19.920 €.
- **Kunden:** 11 Kunden. Die zwei größten sind Beispielrückers mit 7,0 Tsd. € und Exempelbauer Büromöbel mit 6,8 Tsd. €, zusammen 31 % des Umsatzes.
- **Fehlende Posten:** Es gibt keinen Personalaufwand, keine Energie, keine Versicherungen, keine Werkstattmiete und keine Zinsen. Das Ergebnis ist also auf der Aufwandsseite unvollständig und zugleich wegen fehlender Bestände zu schlecht.

## 3. Offene Punkte und mögliche Auswirkungen

| Punkt | Ergebnis | USt / Vorsteuer | Offene Posten |
|---|---:|---:|---|
| A1 Miete Wohnung (vGA, Vertrag nicht unterschrieben) | +19.920 € bei Weiterbelastung oder falls der Vertrag nie geschlossen wurde; steuerlich +19.920 € außerbilanziell bei vGA | – | Kaution 3.000 € (1500/1700) |
| A2 ER-Kopien, falls doch echt | −95.473,73 € | +18.616,38 € VSt | 1600 +116.597,22 € |
| A3 AR-Kopien, falls versandt | – | **Risiko +8.852,25 € USt** (§ 14c Abs. 2 UStG) | – |
| A3 AR-Kopien, falls doch echt | +46.590,93 € | +8.852,25 € USt | 1400 +55.443,18 € |
| A4 Inventur | + Bestand (unbekannt) | – | – |
| A6 Kopierer | je entfallendem Gerät −899,99 € AK, AfA anteilig | −171,00 € VSt/Gerät | 1600 |
| A7 Grundabgaben | bis +1.174,56 € | – | 1600 |
| A8 Dietrich | – | +164,26 € VSt nach Berichtigung | – |
| A9 Kraftstoff | bis +58,52 € | −11,12 € VSt | – |
| A10 Farben-Fritze 2001 | +420 € (Preis) bis +4.984 € (Doppel) | bis −946,96 € VSt | 1600 |

**Grenzen der Aussage:**

- Ohne Bankauszüge ist nicht bekannt, was bezahlt wurde. Die Forderungen (53.870,88 €) und Verbindlichkeiten (108.223,36 € aus L+L zuzüglich 3.000 € Kaution) sind Bruttowerte ohne Zahlungsabgleich. Ob auf die Kopien gezahlt wurde, lässt sich so nicht feststellen.
- Ohne Inventur fehlt die Bestandsveränderung.
- Ab April fehlen erkennbar Belege.

**Für eine belastbare Aussage brauchen wir:**

- Kontoauszüge 2026
- Inventur zum 31.12.2026
- die Erklärung zu den Rechnungskopien
- Lohnunterlagen und laufende Betriebskosten
- die Bestätigung zur Wohnung (A1) und zum Grundstück (A7)

Bis dahin ist −46.578,12 € ein vorsichtig ermitteltes, aber unvollständiges Ergebnis.

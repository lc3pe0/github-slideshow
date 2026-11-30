# FIBU-Analyse 2026 – Muster zu Testzwecken GmbH

## 1. Vollständigkeit und Abstimmung

- **Belegabgleich:** Der Bestand umfasst 271 Belege: 118 AR, 151 ER und 2 PDF. Alle 271 stehen im Journal. Das Skript bricht ab, wenn eine Belegdatei fehlt. Pro Beleg ergibt sich: 116 `gebucht`, 143 `offen`, 12 `beanstandet`. Es gibt keinen ungebuchten Beleg.
- **Soll = Haben:** Alle 288 Buchungssätze (846 Zeilen) sind einzeln ausgeglichen. Die Saldensumme über alle Konten ist 0,00 €. Das Skript prüft beides automatisch am geschriebenen `journal.csv`, nicht an Zwischenwerten.
- **Beleg ↔ Journal:** In jedem Beleg ist netto + USt = brutto, und die Summe der Positionen ergibt den Nettobetrag. Der Steuersatz ist durchgängig 19 %. Bei drei Stichproben haben wir die Buchung von Hand nachgerechnet:
  - AR 20JJ03046 (`Invoice_549060_UBL.xml`): 315,55 + 59,95 = 375,50 ✓
  - ER Kumpfmühle 27476 (22.02.): 6.722,50 + 1.277,28 = 7.999,78 ✓
  - ER Dietrich 78997: 480,76 + 91,34 (auf 1548) = 572,10 ✓
- **GuV ↔ Journal:** Die Summe der Erfolgskonten ergibt Erträge von 91.860,58 € und Aufwendungen von 187.321,50 €, also −95.460,92 €. Das entspricht Posten 17 der GuV.
- **USt ↔ Journal:** Konto 1776 (17.453,48 €) entspricht der Summe der USt aller AR. Konto 1576 (32.144,69 €) zuzüglich 1548 (383,02 €) ergibt 32.527,71 €, die Summe der USt aller ER-XML. Die Zahllast beträgt 17.453,48 − 32.144,69 = **−14.691,21 €** (Erstattung).

## 2. Ergebnis und Ursachen

| Treiber | EUR | Anteil am Aufwand |
|---|---:|---:|
| Materialaufwand (3400) | 165.564,29 | 88,4 % |
| Miete Wohnung (4210) | 19.920,00 | 10,6 % |
| Grundsteuer, Abgaben, Kfz, AfA | 1.837,21 | 1,0 % |
| **Umsatzerlöse (8400)** | **91.860,58** | |

- Der Materialeinsatz ist 1,8-mal so hoch wie der Umsatz. Für eine Schreinerei ist das ohne Lageraufbau nicht plausibel. Allein Farben-Fritzebeispiel liefert für 57.503,40 € netto, das sind 63 % des Jahresumsatzes, überwiegend Lasur (je Quartal 200 Stück Eiche, zweimal).
- Die Erlöse verteilen sich auf 11 Kunden. Die zwei größten, Laubangermuster mit 17,6 Tsd. € und Exempelbauer Büromöbel mit 16,2 Tsd. €, machen 37 % aus.
- Auffällig sind Posten, die **fehlen**: Es gibt keinen Personalaufwand, keine Energie, keine Versicherungen, keine Werkstattmiete und keine Zinsen. Das Ergebnis ist also unvollständig auf der Aufwandsseite und zugleich durch fehlende Bestände zu schlecht.
- **Sensitivität Rechnungsnummern (A2/A3):** Zählt man jede Rechnungsnummer nur einmal, sinken die Erlöse auf 45.269,65 € und der Materialaufwand auf rund 70.459 €. Das Ergebnis läge dann bei **rund −46,6 Tsd. €** statt −95,5 Tsd. €. Die Doppelnummern bestimmen damit über die Hälfte des Verlusts.

## 3. Offene Punkte und mögliche Auswirkungen

| Punkt | Ergebnis | USt / Vorsteuer | Offene Posten |
|---|---:|---:|---|
| A1 Miete Wohnung (vGA) | HGB unverändert, steuerlich +19.920 € außerbilanziell | – | Kaution 3.000 € |
| A2 ER-Wiederholungen | bis +97.980,84 € | bis −18.616,38 € VSt | 1600 sinkt um bis zu 116.597,22 € |
| A3 AR-Wiederholungen | bis −46.590,93 € | USt bleibt geschuldet (§ 14c UStG) | 1400 |
| A4 Inventur | + Bestand (unbekannt) | – | – |
| A6 Kopierer | je entfallendem Gerät +899,99 € AK, AfA anteilig | −171,00 € VSt/Gerät | 1600 |
| A7 Grundabgaben | bis +1.174,56 € | – | 1600 |
| A8 Dietrich | – | +383,02 € VSt nach Berichtigung | – |
| A9 Kraftstoff | bis +234,08 € | −44,48 € VSt | – |
| A10 Farben-Fritze 2001 | +1.680 € (Preis) bis +19.936 € (Doppel) | bis −3.787,84 € VSt | 1600 |

**Grenzen der Aussage:**

- Ohne Bankauszüge ist nicht bekannt, was bezahlt wurde. Die Forderungen (109.314,06 €) und Verbindlichkeiten (227.820,58 €) sind Bruttowerte ohne Zahlungsabgleich.
- Ohne Inventur fehlt die Bestandsveränderung.
- Für drei Monate fehlen Belege vollständig.

**Für eine belastbare Aussage brauchen wir:**

- Kontoauszüge 2026
- Inventur zum 31.12.2026
- Lohnunterlagen
- die laufenden Betriebskosten
- die Klärung der Doppelnummern
- die Bestätigung zur Wohnung (A1) und zum Grundstück (A7)

Bis dahin ist −95.460,92 € die Untergrenze eines vorsichtig ermittelten Ergebnisses, keine Prognose.

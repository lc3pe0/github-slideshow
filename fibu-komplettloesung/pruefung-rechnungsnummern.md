# Prüfprotokoll: Viermal verwendete Rechnungsnummern

**Frage (N2):** Sind die Belege mit gleicher Rechnungsnummer *dieselben Rechnungen*, oder ist nur die *Nummer doppelt* vergeben und es handelt sich um eigenständige Lieferungen?

**Ergebnis:** Es sind inhaltlich **dieselben Rechnungen**. Die Kopien 2–4 sind keine eigenständigen Geschäftsvorfälle, sondern Vervielfältigungen der Januar-/Februar-Rechnungen, bei denen nur die drei Datumsfelder um genau drei Monate verschoben wurden. Vier unabhängige Prüfungen weisen in dieselbe Richtung.

Prüfwerkzeug: `_werkzeug/pruef_kopien.py`. Betroffen sind 49 Nummerngruppen mit je 4 Belegen, also 196 Belege, davon 147 Kopien:

| | Gruppen | Kopien |
|---|---:|---:|
| Ausgangsrechnungen | 22 | 66 |
| Eingangsrechnungen | 27 | 81 |

---

## Prüfung 1 – Vollständiger Feldvergleich der XML-Dateien

Jede XRechnung wurde in alle Einzelfelder zerlegt, über rund 60–120 Felder je Beleg. Verglichen wurden die vier Belege einer Gruppe Feld für Feld, zusätzlich bytegenau nach Ausblenden aller Datumsangaben.

| Feld | Unterschied in wie vielen der 49 Gruppen |
|---|---:|
| `IssueDate` (Rechnungsdatum) | 49 |
| `DueDate` (Fälligkeit) | 49 |
| `Delivery/ActualDeliveryDate` (Lieferdatum) | 49 |
| **alle übrigen Felder** (Nummer, Parteien, Anschriften, USt-IdNr., IBAN, Positionen, Mengen, Preise, Summen, Skonto-Text, BuyerReference …) | **0** |

**Alle 49 Gruppen sind bytegleich bis auf die Datumsangaben.** Selbst Eigenheiten sind identisch übernommen:

- Cent-Rundungsfehler, z. B. 5 × 112,61 = 563,03 statt 563,05
- Tippfehler wie „Firnier“ und „wieß“
- Positionen wie „Zuschnitt auf Sondermaß 5,00 €“
- der Skonto-Hinweis mit identischem Basisbetrag

## Prüfung 2 – Muster der Datumsverschiebung

- In allen 49 Gruppen liegen die Rechnungsdaten exakt **0 / +3 / +6 / +9 Monate** auseinander, in 47 Gruppen am selben Kalendertag. Die zwei Ausnahmen sind Monatsenden: 31.01. wird zum 30.04.
- Das Lieferdatum ist in jeder Kopie gleich dem Rechnungsdatum.
- Die Fälligkeit folgt in allen Gruppen der Regel „Rechnungsdatum + Zahlungsziel“ des Originals. Zwei Kopien brechen das Muster. Hier wurde die Verschiebung offenbar unvollständig vorgenommen:

| Beleg | Rechnungsdatum | Fälligkeit | erwartet |
|---|---|---|---|
| Holzhandel Spanexempel 6831 (Kopie 3) | 03.08.2026 | **18.06.2026** | 18.09.2026 |
| Eigene Rechnung 20JJ03052 (Kopie 3) | 25.07.2026 | **26.07.2026** | 26.08.2026 |

Der zweite Fall war bisher nicht als Auffälligkeit erfasst. Er ist jetzt in A11 ergänzt.

Ein echter Lieferant, der jedes Quartal neu liefert, würde neue Lieferscheine, ein neues Lieferdatum unabhängig vom Rechnungsdatum und abweichende Mengen erzeugen. 49 verschiedene Geschäftsbeziehungen mit exakt gleichen Bestellungen im exakt gleichen Rhythmus sind wirtschaftlich nicht plausibel. Das gilt besonders für die 22 eigenen Kunden, die jeweils dieselbe Küche viermal bestellt hätten.

## Prüfung 3 – Nummernkreise der Aussteller (stärkstes Indiz)

Rechnungsnummern steigen bei jedem Aussteller mit der Zeit. Die Prüfung lautet: Trägt eine Kopie eine Nummer, die **kleiner** ist als Nummern, die derselbe Aussteller **vorher schon vergeben** hat?

| | Kopien | davon mit „rückwärts laufender“ Nummer |
|---|---:|---:|
| gesamt | 147 | **139 (95 %)** |

Beispiele:

- **Eigene Rechnungen:** Im März ist der Nummernkreis bei 20JJ03085 angekommen, am 05.04. bei 20JJ03087. Trotzdem tragen die April-/Mai-„Rechnungen“ die Nummern 20JJ03046 bis 03067 aus Januar/Februar.
- **Kreditortestrium GmbH:** März 27531–29840, 10.04. bereits 32109, November 39991. Die Kopien im April bis November tragen 17006–22087.
- **Sägewerk Kumpfmühle Test:** März bis 32775. Die Kopien im April bis November tragen 16849 und 27476.

Die übrigen 8 Kopien sind die der Tankstelle, bei der es keine Vergleichsnummer gibt, sowie frühe Kopien bei Bürobedarf, Dietrich und Unkastester, bevor eine höhere Nummer auftaucht. Sie zeigen dasselbe Muster, lassen sich aber nicht unabhängig belegen.

## Prüfung 4 – Lückenloser eigener Nummernkreis

Ohne Kopien bleiben **52 verschiedene Ausgangsrechnungsnummern: 20JJ03046 bis 20JJ03097, lückenlos.** Das ist der vollständige, plausible Nummernkreis des Jahres. Für die 66 Kopien ist darin kein Platz. Hätte es 66 weitere echte Rechnungen gegeben, müssten sie eigene Nummern ab 03098 tragen.

---

## Würdigung

1. **Die Kopien sind keine geeigneten Buchungsbelege.** Ein Beleg muss einen tatsächlichen Geschäftsvorfall nachweisen. Grundlage sind das Belegprinzip (§ 238 Abs. 1 HGB) sowie die Grundsätze der Richtigkeit und Nachvollziehbarkeit (§ 146 Abs. 1 AO, GoBD). Ein Dokument, das erkennbar durch Datumsänderung aus einem anderen entstanden ist, weist keinen eigenen Vorfall nach.
2. **Eingangsseite:** Vorsteuer setzt eine Rechnung über eine *tatsächlich ausgeführte* Leistung voraus (§ 15 Abs. 1 Nr. 1 UStG). Für die Kopien ist das nicht belegt, daher kein Aufwand und keine Vorsteuer.
3. **Ausgangsseite:** Ohne Lieferung gibt es keinen Umsatz nach HGB (§ 252 Abs. 1 Nr. 4 HGB). **Aber:** Wurden diese Dokumente tatsächlich an Kunden versandt, schuldet die GmbH die ausgewiesene Steuer trotzdem, und zwar so lange, bis die Rechnungen berichtigt sind (unberechtigter Steuerausweis, § 14c Abs. 2 UStG). Das ist eine Rückfrage an den Mandanten, kein Grund, die Kopien als Umsatz zu buchen.
4. **Nicht völlig auszuschließen** ist eine „Abo-Lieferung“ mit fehlerhaftem Rechnungsprogramm beim Aussteller. Dagegen sprechen Prüfung 3 und 4 deutlich, und der Mandant müsste Lieferscheine und Zahlungen nachweisen.
5. **Hinweis für den Workshop:** Das Muster passt dazu, dass die DATEV-Testbelege für Januar bis März quartalsweise fortgeschrieben wurden, um ein Geschäftsjahr zu füllen. Ob das von den Autoren als Auffälligkeit gedacht ist oder nur als Bauweise des Datensatzes, lässt sich aus den Belegen nicht ableiten. Fachlich ist der Befund in beiden Fällen derselbe.

## Auswirkung der Umbuchung

| Größe | vorher (alle gebucht) | ohne Kopien (jetzt) | Differenz |
|---|---:|---:|---:|
| Belege mit Buchung | 271 | 124 (52 AR, 70 ER, 2 PDF) | −147 |
| Umsatzerlöse 8400 | 91.860,58 | 45.269,65 | −46.590,93 |
| Material 3400 | 165.564,29 | 70.458,98 | −95.105,31 |
| Kopierer (0490) | 6 Stück / 5.399,94 | 3 Stück / 2.699,97 | −2.699,97 |
| AfA 4830 | 428,57 | 235,71 | −192,86 |
| Kraftstoff 4530 | 234,08 | 58,52 | −175,56 |
| Vorsteuer 1576 | 32.144,69 | 13.747,07 | −18.397,62 |
| Vorsteuer zurückgestellt 1548 | 383,02 | 164,26 | −218,76 |
| Umsatzsteuer 1776 | 17.453,48 | 8.601,23 | −8.852,25 |
| **USt-Zahllast** | **−14.691,21** | **−5.145,84** | +9.545,37 |
| **Vorläufiges Ergebnis** | **−95.460,92** | **−46.578,12** | **+48.882,80** |

Zusätzlich besteht ein **Risiko nach § 14c Abs. 2 UStG von bis zu 8.852,25 € USt**, falls die 66 Ausgangs-Kopien an Kunden versandt wurden.

Folgewirkungen auf andere Auffälligkeiten:

- **A6 Kopierer:** Es bleiben 3 statt 6 Geräte. A6 wird damit plausibler, ist aber weiter zu bestätigen.
- **A9 Kraftstoff:** Es bleibt 1 Tankbeleg statt 4.
- **A10 Farben-Fritzebeispiel 2001:** Die Frage der Doppellieferung bleibt für die Originale vom 14.02. und 16.02. bestehen.
- **A12 Eigenkapital:** −6.578,12 € statt −55.460,92 €. Das ist weiterhin mehr als die Hälfte des Stammkapitals, § 49 Abs. 3 GmbHG bleibt einschlägig.

## Empfehlung und Umsetzung

Die 147 Kopien **nicht als Geschäftsvorfälle buchen**. Sie erhalten im Journal den Status `beanstandet` und eine Nullbuchung bzw. einen Verweis auf das Original, damit jeder Beleg im Journal auffindbar bleibt (Belegfunktion). Den Mandanten fragen wir, ob die Dokumente an Kunden bzw. von Lieferanten tatsächlich versandt wurden (§ 14c UStG) und wer sie erzeugt hat.

**Umgesetzt am 30.11.2026** nach Freigabe durch den Auftraggeber (Entscheidung N2):

- Regeln `AR-KOPIE` und `ER-KOPIE`, je Kopie eine Nullbuchung mit Verweis auf die Originaldatei.
- Bei den 139 Kopien mit rückwärts laufender Nummer nennt die Begründung zusätzlich die zuvor vergebene höhere Nummer.
- Alle Abgabedateien zeigen jetzt die Werte der Spalte „ohne Kopien“.

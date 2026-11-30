# Kontierungs-Regelwerk – Muster zu Testzwecken GmbH, Geschäftsjahr 2026

Grundlagen: Kontenplan laut Aufgabe (angelehnt an SKR03), Soll-Versteuerung, voller Vorsteuerabzug, HGB-Rechnungslegung als Kapitalgesellschaft (§ 238, § 264 HGB). Das Regelwerk wurde festgelegt, **bevor** gebucht wurde. Jede Zeile im `journal.csv` verweist über `regel_id` auf eine Regel unten.

## Befund aus der Sichtung (vor dem Buchen)

| Merkmal | Ergebnis |
|---|---|
| Belege | 118 AR (XRechnung UBL), 151 ER (XRechnung UBL), 2 PDF-Dauerbelege = **271** |
| Zeitraum | 03.01.2026 – 22.11.2026; **keine Belege im Juni, September, Dezember** |
| Steuersätze | ausschließlich 19 % (Kategorie S), keine Gutschriften, keine Fremdwährung |
| Rechnerische Prüfung | In jedem Beleg ist netto + USt = brutto, und die Summe der Positionen ergibt den Nettobetrag. Abweichungen gibt es nur bei Menge × Einzelpreis gegenüber dem Positionsbetrag, um 1–2 Cent (Rundung der Einzelpreise). |
| Struktur | 22 AR- und 27 ER-Rechnungsnummern kommen je **viermal** vor. Die Prüfung (`pruefung-rechnungsnummern.md`) ergibt: Die Exemplare 2–4 sind Kopien mit verschobenem Datum. Seit dem 30.11.2026 werden sie als Nullbuchung geführt (Entscheidung N2). |

## Statusdefinition

| Status | Bedeutung |
|---|---|
| `gebucht` | Standardfall, eindeutig nach Regel gebucht |
| `geklaert` | Sonderfall, von uns fachlich gewürdigt und abschließend gebucht (z. B. AfA) |
| `offen` | gebucht, aber Rückfrage beim Mandanten erforderlich (Ergebnis kann sich ändern) |
| `beanstandet` | Beleg oder Sachverhalt formell/materiell mangelhaft; Buchung nur unter Vorbehalt bzw. mit zurückgestellter Vorsteuer; im Mandantenschreiben beanstandet |

Hat ein Beleg mehrere Buchungssätze, zählt für die Belegstatistik der schwerste Status. `beanstandet` umfasst sowohl unter Vorbehalt gebuchte Belege (6) als auch nicht gebuchte Kopien mit Nullbuchung (147).

## Regeln

| regel_id | Sachverhalt | Buchungssatz | Rechtsgrundlage / Begründung | Status |
|---|---|---|---|---|
| **AR-19** | Ausgangsrechnung 19 %, Rechnungsnummer erstmals verwendet | 1400 an 8400 (netto) + 1776 (USt) | Soll-Versteuerung § 13 Abs. 1 Nr. 1a UStG; Realisation bei Lieferung § 252 Abs. 1 Nr. 4 HGB | gebucht |
| **AR-KOPIE** | Kopie einer früheren Ausgangsrechnung: bytegleich bis auf Rechnungs-, Liefer- und Fälligkeitsdatum (+3/+6/+9 Monate) | **Nullbuchung** 1400 0,00 an 8400 0,00, Verweis auf die Originaldatei | Kein eigener Geschäftsvorfall (Belegprinzip § 238 Abs. 1 HGB, § 146 Abs. 1 AO, keine Realisation § 252 Abs. 1 Nr. 4 HGB). Bei Versand an Kunden USt-Risiko § 14c Abs. 2 UStG | beanstandet |
| **ER-MAT** | Eingangsrechnung Holz, Platten, Furnier, Lacke, Lasuren (erste Verwendung der Nummer) | 3400 (netto) + 1576 (VSt) an 1600 | Materialaufwand § 275 Abs. 2 Nr. 5a HGB; Vorsteuer § 15 Abs. 1 Nr. 1 UStG | gebucht |
| **ER-KOPIE** | Kopie einer früheren Eingangsrechnung, Merkmale wie AR-KOPIE | **Nullbuchung** Aufwands- bzw. Anlagekonto 0,00 an 1600 0,00, Verweis auf das Original | Kein Aufwand, keine Vorsteuer (§ 15 Abs. 1 Nr. 1 UStG: Leistung nicht nachgewiesen). Zahlung per Bankabgleich klären | beanstandet |
| **ER-MAT-PREIS** | Farben-Fritzebeispiel Rg. 2001: gleiche Mengen wie Rg. 1895 zwei Tage zuvor, höherer Preis | wie ER-MAT | Doppellieferung / Preisabweichung klären | offen |
| **ER-MAT-EMPF** | Leistungsempfänger falsch bezeichnet („Muster GmbH“) | 3400 + **1548** an 1600 | § 14 Abs. 4 Nr. 1 UStG; Vorsteuer erst nach Berichtigung (§ 31 Abs. 5 UStDV) – bis dahin zurückgestellt, nicht in der Zahllast | beanstandet |
| **ER-ANL** | Kopiergerät(e), je Stück 899,99 € netto | 0490 + 1576 an 1600 | Selbständig nutzbares, bewegliches Anlagegut > 800 € → kein GWG (§ 6 Abs. 2 EStG), Aktivierung § 246 Abs. 1, § 253 Abs. 1 HGB; **nicht** 4930 Bürobedarf, **nicht** 0480 GWG | beanstandet (Existenz der 3 Geräte nachweisen) |
| **AFA-BGA** | Abschreibung der aktivierten Kopierer zum 31.12. | 4830 an 0490 | Linear, ND 7 Jahre (AfA-Tabelle AV, Fundstelle 6.14.10 „Vervielfältigungsgeräte“, am BMF-Original geprüft), monatsgenau ab Anschaffungsmonat (§ 253 Abs. 3 HGB, § 7 Abs. 1 S. 4 EStG) | geklaert |
| **ER-KFZ** | Tankstellenbeleg (Benzin) | 4530 + 1576 an 1600 | Laufende Kfz-Kosten; kein Fahrzeug im Bestand erkennbar → Rückfrage | offen |
| **DB-MIETE** | Mietvertrag, Monatsmiete 1.660 € (Sollstellung zum Monatsersten, 12×) | 4210 an 1600 | Wohnraummiete umsatzsteuerfrei § 4 Nr. 12a UStG, keine Option möglich (§ 9 Abs. 2 UStG) → keine Vorsteuer; Wohnraum „zu Wohnzwecken“ → vGA-Risiko § 8 Abs. 3 S. 2 KStG | beanstandet |
| **DB-KAUT** | Mietkaution 3.000 € | 1500 an **1700** | Rückzahlbare Sicherheit, kein Aufwand; bis zur Zahlung sonstige Verbindlichkeit gegenüber dem Vermieter, keine Lieferverbindlichkeit | beanstandet |
| **DB-GRST** | Grundabgabenbescheid 2026 | 4340 (Grundsteuer 921,99) + 4980 (Straßenreinigung/Abfall 252,57) an 1600 | Hoheitliche Abgaben ohne USt; Grundsteuer = sonstige Steuern § 275 Abs. 2 Nr. 16 HGB; Adresse und Eigentum unklar | beanstandet |

## Bewusst nicht gebucht

- **Skonto:** Die AR- und ER-Belege enthalten Skontokonditionen. Ohne Bankauszüge wissen wir nicht, ob Skonto gezogen wurde, daher keine Skontobuchung.
- **Zahlungen** (Bank 1200, Kasse 1000): Es liegen keine Kontoauszüge vor, daher bleiben alle Forderungen und Verbindlichkeiten offen.
- **Bestandsveränderung/Inventur:** Es liegt keine Inventur vor (§ 240 HGB). Der gesamte Wareneingang wird als Aufwand gezeigt.
- **Betriebskosten-Vorauszahlung** laut Mietvertrag: Der Vertrag nennt keinen Betrag.

## Neu angelegte Konten

| Konto | Bezeichnung | Grund |
|---|---|---|
| 1700 | Sonstige Verbindlichkeiten | Verpflichtung zur Leistung der Mietkaution (DB-KAUT). Sie ist keine Verbindlichkeit aus Lieferungen und Leistungen und wird daher nach § 266 Abs. 3 C.8 HGB gesondert ausgewiesen. |
| 1548 | Vorsteuer, Abzug zurückgestellt | Vorsteuer aus formell mangelhaften Rechnungen (falscher Empfänger) separat halten, bis die berichtigte Rechnung vorliegt. Danach Umbuchung 1576 an 1548. |

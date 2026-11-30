# Offene Fragen und Fragezeichen

Diese Liste wird bei jeder Änderung an der Lösung fortgeschrieben. Eine Frage gilt erst als erledigt, wenn sie beantwortet ist. Dabei kommen Antwort, Datum und Auswirkung in den **Verlauf** am Ende.

Es gibt vier Arten von Punkten:

- **N** – Entscheidungen des Auftraggebers
- **M** – Fragen an den Mandanten
- **L** – Fragezeichen in unserer eigenen Lösung
- **B** – Buchungsstand

Status: 🟢 beantwortet / erledigt · 🟡 aus den Unterlagen teilweise beantwortet, der Rest nur durch den Mandanten · 🔴 nur durch den Mandanten beantwortbar

**Stand 30.11.2026:**

- Alle Entscheidungen (N) und alle Lösungs-Fragezeichen (L) sind beantwortet.
- Die Mandantenfragen (M) haben wir so weit beantwortet, wie es die Unterlagen hergeben. Was offen bleibt, braucht Unterlagen oder Auskünfte, die nur der Mandant hat.

---

## N – Entscheidungen des Auftraggebers

| # | Frage | Antwort | Status |
|---|---|---|---|
| N1 | Darf die Lösung im öffentlichen Repository liegen? | Ja, in Ordnung. | 🟢 |
| N2 | Sollen die viermal nummerierten Belege ausgebucht werden? | Ja. Prüfung: Es sind dieselben Rechnungen, nur mit verschobenem Datum (`pruefung-rechnungsnummern.md`). Umgesetzt: 147 Nullbuchungen. | 🟢 |
| N3 | Zählweise Kennzahl 1 | 271 / 124 / 153 passt. | 🟢 |
| N4 | Stimmen die 13 Auffälligkeiten mit der Liste der Autoren überein? | Eine Liste der Autoren gibt es nicht: Das Workshop-Repository hat nur den Branch `main`, und darin liegen nur Aufgabe, README und Belege. Abgleich mit den Hinweisen der Aufgabe: Der Kontenplan enthält genau die Konten für die eingebauten Fallen. 0480/0490/4830/4930 gehören zum Kopierer (A6), 4210 zum Mietvertrag (A1), 4340 zum Grundabgabenbescheid (A7) und 4530 zum Tankbeleg (A9). Die Kür nennt den Lagerbestand (A4) und die fehlenden Bankauszüge (A5). Hinzu kommen der falsche Empfänger (A8) und die Kopien (A2/A3). Die geforderten „mindestens sieben“ sind damit sicher abgedeckt. Konto 4930 Bürobedarf bleibt bewusst leer, es ist ein Köder für die Kopierer. | 🟢 |
| N5 | Einheitliche Vorsteuer-Linie? | **Beibehalten, mit klarer Regel:** Ist die *Rechnung formal mangelhaft* (§ 14 Abs. 4 UStG, z. B. falscher Empfänger), wird die Vorsteuer bis zur Berichtigung zurückgestellt. Ist die Rechnung formal in Ordnung und bestehen nur *Plausibilitätszweifel* (Kopierer, Kraftstoff), wird die Vorsteuer abgezogen und der Punkt beanstandet. Grundlage: § 15 Abs. 1 Nr. 1 S. 2 UStG knüpft den Abzug an den Besitz einer ordnungsgemäßen Rechnung. | 🟢 |

## M – Fragen an den Mandanten

| # | Frage | Was die Unterlagen zeigen (eigene Prüfung) | Was nur der Mandant beantworten kann | Status |
|---|---|---|---|---|
| M1 | Wer nutzt die Wohnung Nr. 5? | Der Vertrag lautet „zu Wohnzwecken“, 200 m², 4 Zimmer, Stellplatz 7, Mieterin ist die GmbH. **Neu:** Der Vertrag ist **nicht unterschrieben und nicht datiert** (S. 6), die Anlagen 1–3 fehlen, die Objektadresse lautet „Musterhobel 5“ statt „Musterhobelweg 5“. Die PDF wurde am 05.05.2026 erzeugt, Mietbeginn war der 01.01.2026. Eine betriebliche Nutzung ist aus dem Vertrag nicht erkennbar, er verbietet sie sogar ohne Erlaubnis (§ 9 Nr. 1). | wer dort wohnt; ob der Vertrag geschlossen wurde; unterschriebenes Exemplar | 🟡 |
| M2 | Wo ist die Werkstatt? | In keinem Beleg gibt es eine Werkstattmiete, ein Grundstück der GmbH, Energie- oder Nebenkosten. Allein der Grundabgabenbescheid (Abfalltonne 120 l, Straßenreinigung) deutet auf ein weiteres Objekt hin (vgl. M11). | Ort, Eigentum bzw. Mietvertrag | 🔴 |
| M3 | Betriebskosten-Vorauszahlung zur Wohnung? | § 2 nennt keinen Betrag, Anlage 1 (Betriebskosten) fehlt. | Betrag | 🔴 |
| M4 | Wurde die Kaution gezahlt? | § 5: 3.000 €, Form offen (Sparbuch, Bürgschaft oder Überweisung). Gebucht 1500 an 1700. | Zahlung und Form | 🔴 |
| M5 | Wie sind die 81 Lieferanten-Kopien entstanden, und wurden sie bezahlt? | Sie sind bytegleich zum Original, nur das Datum ist um +3, +6 oder +9 Monate verschoben. 73 von 81 tragen eine Nummer, die rückwärts läuft. Damit steht fest: keine eigenen Lieferungen. | Herkunft der Dokumente, Zahlungen (Bank) | 🟡 |
| M6 | Wurden die 66 eigenen Kopien an Kunden versandt? | Alle 66 laufen in der Nummer rückwärts. Der echte Nummernkreis 20JJ03046 bis 03097 ist ohne sie lückenlos. | Versand, Zahlungseingänge | 🟡 |
| M7 | Inventur zum 31.12.2026? | Es gibt keine Unterlage. Hinweis: Im 1. Quartal wurde Material für 62.076,08 € gekauft, ab April nur noch für 8.382,90 €. | Inventurliste | 🔴 |
| M8 | Warum ab April kaum Belege und Juni, September, Dezember ganz leer? | **Neu geprüft:** Die DATEV-Belegnummern der ER (550816–550966) sind lückenlos. Bei den AR (549060–549181) **fehlen 4 IDs** (549113, 549151, 549178, 549179). Der Rechnungsnummernkreis selbst ist lückenlos, die Lücken betreffen also keine echten Rechnungsnummern. Wahrscheinlich wurden dort Dokumente gelöscht oder nicht exportiert. | Geschäftsverlauf; Inhalt der 4 fehlenden DATEV-IDs | 🟡 |
| M9 | Kontoauszüge, Kasse, Löhne, laufende Kosten? | Keine davon liegt vor. | alle Unterlagen | 🔴 |
| M10 | Stehen die drei gebuchten Kopierer im Betrieb? | Rg. 1088 (1 Gerät) und Rg. 4002 (2 Geräte) sind formal in Ordnung (Empfänger, USt-IdNr., Nummer). Es sind keine Seriennummern angegeben. Nutzungsdauer 7 Jahre laut AfA-Tabelle AV 6.14.10 bestätigt. | Existenz und Standort, Zahlung | 🟡 |
| M11 | Welches Grundstück betrifft der Bescheid aus Musterhausen? | Der Empfänger ist die GmbH, aber unter der Adresse „Musterhobelweg 5, 99999 Musterhausen“ (Platzhalter-PLZ). Die „Stadt Musterhausen“ hat eine Nürnberger Telefonnummer (0911), das Konto liegt bei der Deutschen Bank München. Der Bescheid ist als Rechnung aufgemacht (Rechnungsnummer 2026001, 0 % USt, leere Leitweg-ID). Grundsteuerschuldner ist, wem das Grundstück zugerechnet ist (§ 10 GrStG). Grundbesitz der GmbH ist nirgends belegt. | Grundstück, Eigentümer, Kaufvertrag | 🟡 |
| M12 | Berichtigte Rechnungen von Dietrich? | Nach § 31 Abs. 2 UStDV genügt es, wenn der Empfänger *eindeutig feststellbar* ist. Die Anschrift stimmt. „Muster GmbH“ ist aber eine andere Firmenbezeichnung (§ 14 Abs. 4 Nr. 1 UStG verlangt den *vollständigen* Namen). Bei einer anderen „Muster GmbH“ wäre die Rechnung nicht eindeutig zuzuordnen. Eine Berichtigung nach § 31 Abs. 5 UStDV ist einfach und wirkt zurück. | Berichtigung anfordern | 🟡 |
| M13 | Welches Fahrzeug wurde betankt? | Ein Original-Tankbeleg (13.01., 44 l E10). Im Bestand gibt es kein Fahrzeug, keine Kfz-Steuer und keine Versicherung. | Fahrzeug, Halter, Fahrtenbuch | 🔴 |
| M14 | Farben-Fritzebeispiel Rg. 2001: Doppellieferung? Preise? | **Neu geprüft:** Die Mengen sind identisch mit Rg. 1895 zwei Tage zuvor. Der Preis 20,60 € (statt 18,50 €) für Lasur Eiche gibt es auch in Rg. 1734 (+210 €). Eine Mengenstaffel erklärt das nicht. Weitere Preisabweichung: Redloffbeispiel Furnier Eiche hell 100 cm 73,78 € gegenüber 95,63 € (+30 %, Rg. 1009, +65,55 €). Bei den eigenen Preisen gibt es kleine Schwankungen (Einbauherd Keramik 416,63 € gegenüber 495,79 €, Unterschrank 80 weiß 243,70 € gegenüber 247,06 €), die als Rabatt oder Preisänderung erklärbar sind. | Lieferscheine, Preisvereinbarung | 🟡 |
| M15 | Fälligkeit passt nicht zum Rechnungsdatum (Spanexempel 6831, 20JJ03052) | Beide Belege sind Kopien. Die Fälligkeit wurde beim Verschieben des Datums nicht mitgeändert, ein weiteres Indiz für nachträglich erzeugte Kopien. Ohne Buchungswirkung. | – | 🟢 |
| M16 | Gesellschafterversammlung nach § 49 Abs. 3 GmbHG? | Wortlaut geprüft: Die Pflicht greift, wenn sich aus einer Jahres- *oder Zwischenbilanz* ergibt, dass die Hälfte des Stammkapitals verloren ist. Vorläufige Bilanz: nicht durch Eigenkapital gedeckter Fehlbetrag 6.578,12 €. | Einberufung durch die Geschäftsführung; Inventur kann das Bild ändern | 🟡 |
| M17 | Wurden die Kopien eigener Rechnungen versandt (§ 14c UStG)? | Wortlaut geprüft: § 14c Abs. 2 S. 2 UStG erfasst auch, wer abrechnet, „obwohl er … eine Lieferung … nicht ausführt“. Eine Berichtigung ist nur möglich, wenn die Gefährdung des Steueraufkommens beseitigt ist (S. 3–5). | Versand ja oder nein; gegebenenfalls Storno gegenüber den Kunden | 🔴 |

## L – Fragezeichen in unserer Lösung

| # | Fragezeichen | Antwort | Status |
|---|---|---|---|
| L1 | Sind wirklich alle 147 Belege Kopien? Bei 8 davon belegt keine rückwärts laufende Nummer den Befund. | Alle 147 sind bytegleich zum Original bis auf das Datum, und alle folgen demselben Rhythmus von +3, +6 und +9 Monaten. Das reicht als Nachweis. Die 8 Fälle sind die Tankstelle und frühe Kopien bei Bürobedarf, Dietrich und Unkastester, bei denen es noch keine höhere Vergleichsnummer gab. | 🟢 |
| L2 | Dietrich „Muster GmbH“: Ist die Vorsteuer wirklich zurückzustellen? | Nach § 31 Abs. 2 UStDV ist der Abzug **vertretbar**, weil die Anschrift stimmt. Wir bleiben **vorsichtig** bei der Zurückstellung: § 14 Abs. 4 Nr. 1 UStG verlangt den vollständigen Namen, „Muster GmbH“ ist eine andere Firma, der Betrag ist klein (164,26 €), und die Berichtigung wirkt zurück. Das Risiko ist damit minimal. | 🟢 |
| L3 | Uneinheitliche Vorsteuer-Linie | siehe N5: Die Regel ist begründet und wird einheitlich angewandt. | 🟢 |
| L4 | Nutzungsdauer Kopierer 7 Jahre | **Am BMF-Original geprüft:** AfA-Tabelle AV, Fundstelle 6.14.10 „Vervielfältigungsgeräte“, 7 Jahre. Alternative bei einem Multifunktionsgerät am PC: 6.14.3.2 Peripheriegeräte, 3 Jahre. Das Gerät heißt aber „Digitalkopiergerät“, daher bleibt es bei 7 Jahren. | 🟢 |
| L5 | Miete als Aufwand, obwohl Wohnraum? | Handelsrechtlich schuldet die GmbH die Miete, wenn der Vertrag besteht. Deshalb ist sie Aufwand. Eine vGA wird außerbilanziell korrigiert. Erst wenn eine Weiterbelastung an den Gesellschafter vereinbart ist, entsteht eine Forderung (offener Vorgang B8). | 🟢 |
| L6 | Mietsollstellung gegen 1600? | Ja, richtig: Die Gebrauchsüberlassung ist eine Leistung, die Miete daher eine Verbindlichkeit aus L+L (§ 266 Abs. 3 C.4 HGB). Monatliche Sollstellung zum Fälligkeitstag (§ 3 Vertrag). | 🟢 |
| L7 | Kaution gegen 1600? | **Korrigiert:** Neues Konto 1700 „Sonstige Verbindlichkeiten“. Die Kaution ist keine Gegenleistung für eine Lieferung oder Leistung. | 🟢 |
| L8 | Grundabgaben gebucht trotz unklarem Bezug? | Der Bescheid ist an die GmbH adressiert. Nach dem Vorsichtsprinzip wird er gebucht und beanstandet. Die weiteren Ungereimtheiten stehen in der Begründung (PLZ 99999, Vorwahl 0911, Rechnungsform). | 🟢 |
| L9 | Grundsteuer in GuV-Posten 16 | richtig, § 275 Abs. 2 Nr. 16 HGB „sonstige Steuern“ | 🟢 |
| L10 | Negatives Eigenkapital in der Bilanz | **Korrigiert:** Ausweis als „Nicht durch Eigenkapital gedeckter Fehlbetrag“ auf der Aktivseite (§ 268 Abs. 3 HGB, Wortlaut geprüft). | 🟢 |
| L11 | Bilanzannahme „nichts bezahlt“ | Ohne Kontoauszüge ist das die einzige belegbare Annahme. Sie ist ausdrücklich gekennzeichnet und bleibt bis B1. | 🟢 |
| L12 | Zählt A13 als Auffälligkeit? | Ja. Cent-Differenzen und die Platzhalter „20JJ“ und „0PROD“ zeigen einen Fehler im Rechnungsprogramm. Zusammen mit A3 ist das relevant. | 🟢 |
| L13 | Fälligkeitsfehler als Auffälligkeit (A11)? | Ja, als Indiz für die Kopien. Er ist ohne eigene Buchungswirkung und so im Mandantenschreiben dargestellt. | 🟢 |
| L14 | Normzitate ungeprüft | **Am Gesetzeswortlaut geprüft (gesetze-im-internet.de):** § 13 Abs. 1 Nr. 1a, § 14 Abs. 4 Nr. 1 und 4, § 14c Abs. 2, § 15 Abs. 1 Nr. 1, § 9 Abs. 2 UStG; § 31 Abs. 2 und 5 UStDV; § 6 Abs. 2 EStG (800 €); § 8 Abs. 3 S. 2 KStG; § 268 Abs. 3 HGB; § 49 Abs. 3 GmbHG; § 10 GrStG. Alle tragen die Aussage. Präzisiert wurden § 10 GrStG (Zurechnung statt nur Eigentum) und der Hinweis zur Überschuldung (§ 19 InsO). | 🟢 |
| L15 | Lieferdatum = Rechnungsdatum | So steht es in allen Belegen (BT-72). Es gibt keine andere Information. | 🟢 |
| L16 | Nullbuchung mit 0,00 € statt Storno-Paar? | Bleibt so. Ein Storno-Paar würde die Kopien als zunächst *gebucht* darstellen und Soll und Haben je um 172.040,40 € aufblähen. Die 0,00-Zeile hält jeden Beleg im Journal (Belegfunktion), der Betrag steht nachrichtlich in der Begründung. | 🟢 |
| L17 | Ist der Einbruch ab April echt? | Aus den Unterlagen nicht entscheidbar. Für fehlende Belege sprechen die 4 fehlenden DATEV-IDs und die fehlenden laufenden Kosten. Für einen echten Rückgang spricht der Lageraufbau im 1. Quartal. Das bleibt eine Mandantenfrage (M8). Die Darstellung ist neutral formuliert. | 🟢 |

## B – Buchungsstand

**Belege:** Alle 271 Belege stehen im Journal. Kein Beleg ist unbearbeitet.

| Gruppe | Belege | Buchungswirkung |
|---|---:|---|
| `gebucht`, abschließend | 116 | ja |
| `offen`, gebucht mit Rückfrage | 2 | ja: Tankbeleg 31559 (A9), Farben-Fritzebeispiel 2001 (A10) |
| `beanstandet`, unter Vorbehalt gebucht | 6 | ja: Mietvertrag (A1), Grundabgabenbescheid (A7), 2 × Dietrich (A8), 2 × Kopierer (A6) |
| `beanstandet`, Kopie, Nullbuchung | 147 | nein (A2, A3) |

**Noch nicht gebuchte Vorgänge** (es fehlen Unterlagen oder ein Auslöser):

| # | Vorgang | Fehlende Grundlage | Status |
|---|---|---|---|
| B1 | Zahlungsein- und -ausgänge, Ausgleich von 1400 und 1600, Bank 1200 | Kontoauszüge (M9) | 🔴 |
| B2 | Skonto (AR: 2 % in 10 Tagen; ER: 2–3 %) | Kontoauszüge | 🔴 |
| B3 | Bestandsveränderung bzw. Vorräte zum 31.12. | Inventur (M7) | 🔴 |
| B4 | Zahlung der Kaution (1700 an 1200) | Zahlungsnachweis (M4) | 🔴 |
| B5 | Betriebskosten-Vorauszahlungen zur Wohnung | Betrag (M3) | 🔴 |
| B6 | Umbuchung 1548 an 1576 (164,26 €) | berichtigte Dietrich-Rechnungen (M12) | 🔴 |
| B7 | ggf. Verbindlichkeit nach § 14c UStG bis 8.852,25 € | Antwort zum Versand (M17) | 🔴 |
| B8 | ggf. Weiterbelastung der Miete bzw. Ausbuchung, falls kein Vertrag besteht | Antwort zu M1 | 🔴 |
| B9 | Personal, Energie, Versicherungen, Werkstattmiete, Kfz | Belege (M2, M9) | 🔴 |
| B10 | Steuerrückstellungen (KSt/GewSt) | entfällt bei Verlust | 🟢 keine erforderlich |

---

## Verlauf

| Datum | Änderung |
|---|---|
| 30.11.2026 | Liste angelegt: 5 Entscheidungen (N), 16 Mandantenfragen (M), 14 Fragezeichen in der Lösung (L). |
| 30.11.2026 | **N1 erledigt:** Das öffentliche Repository ist in Ordnung. |
| 30.11.2026 | **N2 geprüft** (`pruefung-rechnungsnummern.md`): Die 147 Belege sind bytegleich bis auf das Datum, 139 tragen rückwärts laufende Nummern, der eigene Nummernkreis ist ohne Kopien lückenlos. Neu: Fälligkeitsfehler in 20JJ03052 (A11). |
| 30.11.2026 | **N2 umgesetzt:** 147 Nullbuchungen (`AR-KOPIE`/`ER-KOPIE`). Neue Zahlen: Umsatz 45.269,65 €, Material 70.458,98 €, Zahllast −5.145,84 €, Ergebnis −46.578,12 €. |
| 30.11.2026 | Abschnitt B (Buchungsstand) ergänzt. |
| 30.11.2026 | **N3 erledigt:** Zählweise 271 / 124 / 153 bestätigt. |
| 30.11.2026 | **Alle N- und L-Punkte beantwortet.** Eigene Prüfung der Dokumente und Quellen: (1) Der Mietvertrag ist **nicht unterschrieben**, undatiert, ohne Anlagen und hat eine abweichende Objektadresse; ergänzt in A1. (2) Im Grundabgabenbescheid gibt es weitere Ungereimtheiten (PLZ, Vorwahl, Rechnungsform); ergänzt in A7. (3) Im AR-Export fehlen 4 DATEV-Belegnummern; ergänzt in A5. (4) Preisvergleich je Artikel: Der Lasurpreis 20,60 € steht auch in Rg. 1734, Redloff-Furnier ist 30 % teurer; ergänzt in A10. (5) Nutzungsdauer Kopierer am BMF-Original bestätigt (6.14.10, 7 Jahre). (6) 11 Normen am Gesetzeswortlaut geprüft. (7) Konto 1700 für die Kaution neu angelegt, Bilanz mit Fehlbetrag nach § 268 Abs. 3 HGB. Die Kennzahlen bleiben unverändert. M-Fragen mit Prüfergebnis ergänzt: M15 erledigt, 9 teilweise beantwortet, 7 nur durch den Mandanten beantwortbar. |

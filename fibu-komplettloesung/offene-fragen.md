# Offene Fragen und Fragezeichen

Diese Liste wird bei jeder Änderung an der Lösung fortgeschrieben. Eine Frage wird erst gestrichen, wenn sie beantwortet ist. Dabei kommen Antwort, Datum und Auswirkung in den **Verlauf** am Ende.

Es gibt drei Arten von offenen Punkten:

- **M** – Fragen an den Mandanten (fachlich; sie stehen auch im Mandantenschreiben)
- **L** – Fragezeichen in unserer eigenen Lösung (Annahmen, Ermessensentscheidungen, Unsicherheiten)
- **N** – Entscheidungen, die du als Auftraggeber bzw. Dozent treffen musst

Status: 🔴 offen, wirkt stark auf die Zahlen · 🟠 offen · 🟢 erledigt

---

## N – Entscheidungen für dich

| # | Frage | Warum wichtig | Status |
|---|---|---|---|
| N1 | ~~Die Lösung liegt in einem öffentlichen Repository. Soll das so bleiben?~~ | Antwort: **in Ordnung** | 🟢 |
| N2 | **Viermal verwendete Rechnungsnummern:** Sollen die Kopien ausgebucht werden? Laut `pruefung-rechnungsnummern.md` sind es dieselben Rechnungen, nur mit verschobenem Datum. | Prüfung abgeschlossen. Empfehlung: die 147 Kopien als `beanstandet` ohne Erfolgswirkung führen. Ergebnis dann −46.578,12 € statt −95.460,92 €, Zahllast −5.145,84 €. **Umbuchung noch nicht durchgeführt, wartet auf deine Freigabe.** | 🔴 |
| N3 | **Kennzahl 1 „davon gebucht“:** Sollen „offen“ gekennzeichnete Belege als gebucht zählen? | Derzeit gilt 271 / 271 / 12. Bei enger Auslegung ergäbe sich 271 / 116 / 12. | 🟠 |
| N4 | **Stimmen die 13 Auffälligkeiten mit eurer Liste überein?** Die Aufgabe nennt „mindestens sieben“, die Liste der Autoren kennen wir nicht. | Bewertung von Kriterium „Auffälligkeiten“ (25 %) | 🟠 |
| N5 | **Einheitliche Vorsteuer-Linie?** Siehe L3. Soll die Vorsteuer bei allen zweifelhaften Belegen zurückgestellt werden oder nur bei formellen Mängeln? | Ändert die Zahllast um bis zu ca. 1,1 Tsd. € (Kopierer und Kraftstoff) | 🟠 |

## M – Fragen an den Mandanten

| # | Frage | Beleg(e) | Mögliche Auswirkung | Status |
|---|---|---|---|---|
| M1 | Wer nutzt die Wohnung Nr. 5 (200 m², „zu Wohnzwecken“)? Gibt es einen Vertrag mit einem Gesellschafter? | `26_BAKO_ER_Mietvertrag.pdf` | 19.920 €/Jahr; vGA außerbilanziell | 🔴 |
| M2 | Wo ist die Werkstatt, und gibt es dafür einen Mietvertrag? | – (fehlt) | Aufwand fehlt, Ergebnis wird schlechter | 🔴 |
| M3 | Wie hoch sind die Betriebskosten-Vorauszahlungen zur Wohnung? | Mietvertrag § 2 | Aufwand fehlt | 🟠 |
| M4 | Wurde die Kaution von 3.000 € gezahlt, und in welcher Form? | Mietvertrag § 5 | Bilanz (1500 / 1200) | 🟠 |
| M5 | Wie sind die 81 Lieferanten-„Kopien“ entstanden? Nach unserer Prüfung sind es keine eigenen Lieferungen. Wurden sie bezahlt? (Abgleich mit Bank) | Regel `ER-MAT-NR` im Journal | bis 97.980,84 € Aufwand, 18.616,38 € Vorsteuer | 🔴 |
| M6 | Wurden die 66 eigenen Rechnungskopien an Kunden versandt? Wer hat sie erzeugt? | Regel `AR-19-NR` | Umsatz 46.590,93 € entfällt; bei Versand USt-Risiko nach § 14c Abs. 2 UStG bis 8.852,25 € | 🔴 |
| M7 | Inventur zum 31.12.2026: Wie viel Material, Halbfertiges und Fertiges war auf Lager? | – (fehlt) | Ergebnis wird besser, Betrag unbekannt | 🔴 |
| M8 | Warum gibt es keine Belege für Juni, September und Dezember? | – | Vollständigkeit, Schätzungsrisiko | 🔴 |
| M9 | Wo sind Kontoauszüge, Kasse, Löhne, Geschäftsführervergütung, Energie, Versicherungen und Telefon? | – (fehlt) | Vollständigkeit; Zahlungen und Skonto nicht buchbar | 🔴 |
| M10 | Gibt es tatsächlich sechs Kopierer im Betrieb, und wo stehen sie? | Bürobedarf Test 1088 (4×), 4002 | je Gerät 899,99 € Anschaffungskosten und 171 € Vorsteuer | 🟠 |
| M11 | Welches Grundstück betrifft der Bescheid aus Musterhausen, und wem gehört es? | `26_BAKO_ER_Grundabgabenbescheid.pdf` | 1.174,56 €; ggf. fehlt ein Grundstück in der Bilanz | 🟠 |
| M12 | Liegen berichtigte Rechnungen von Dietrich Tonexempel vor? | 60528 (4×), 78997 | +383,02 € Vorsteuer | 🟠 |
| M13 | Welches Fahrzeug wurde betankt? Gibt es ein Fahrtenbuch oder die 1-%-Regel? | Mustertankstelle 31559 (4×) | 234,08 € + 44,48 € Vorsteuer | 🟠 |
| M14 | Farben-Fritzebeispiel Rg. 2001: Ist das eine Doppellieferung? Woher kommt der Preis 20,60 statt 18,50 €? | 2001 (4×) vs. 1895 | 1.680 € bis 19.936 € Aufwand | 🟠 |
| M15 | Fälligkeit passt nicht zum Rechnungsdatum: Spanexempel 6831 (03.08., fällig 18.06.) und eigene Rg. 20JJ03052 (25.07., fällig 26.07.) | beide sind Kopien | Periodenzuordnung; Indiz für nachträgliche Datumsänderung | 🟠 |
| M16 | Einberufung der Gesellschafterversammlung (§ 49 Abs. 3 GmbHG), falls sich der Verlust bestätigt | – | rechtliche Pflicht der Geschäftsführung | 🟠 (hängt an M5–M7) |

## L – Fragezeichen in unserer Lösung

| # | Unsicherheit | Was wir gemacht haben | Alternative / Risiko | Status |
|---|---|---|---|---|
| L1 | **Doppelnummern** (= N2): Die Prüfung zeigt, dass alle Felder außer den drei Datumsangaben identisch sind und 139 von 147 Nummern rückwärts laufen. | im Journal noch alles gebucht, Status `offen` | Journal und Kennzahlen überzeichnen Umsatz und Material, solange N2 nicht umgesetzt ist | 🔴 |
| L2 | **Dietrich „Muster GmbH“:** Ist die Kurzbezeichnung wirklich schädlich? Die Anschrift stimmt. Nach Abschn. 14.5 Abs. 2 UStAE genügt eine eindeutige Identifizierbarkeit. | Vorsteuer konservativ auf 1548 zurückgestellt | Vorsteuer wäre evtl. sofort abziehbar (+383,02 € Erstattung) | 🟠 |
| L3 | **Uneinheitliche Vorsteuer-Linie:** Bei Kopierern und Kraftstoff haben wir die Vorsteuer trotz Zweifeln abgezogen, bei Dietrich nicht. | Begründung: Dietrich hat einen *formellen* Mangel, Kopierer und Kraftstoff haben *Plausibilitätszweifel* | vertretbar, aber in der Präsentation angreifbar (= N5) | 🟠 |
| L4 | **Nutzungsdauer Kopierer 7 Jahre:** aus dem Gedächtnis (AfA-Tabelle AV), Fundstelle nicht verifiziert | 7 Jahre, monatsgenau | bei anderer ND ändert sich die AfA 2026 (428,57 €) | 🟠 |
| L5 | **Miete als Aufwand bei der GmbH:** Wenn ein Gesellschafter wohnt, wäre ggf. eine Forderung oder Weiterbelastung richtiger. | 4210, Status `beanstandet` | HGB-Ergebnis +19.920 € bei Weiterbelastung | 🟠 |
| L6 | **Mietsollstellung ohne Rechnung:** Wir haben 12 Monatsmieten zum Monatsersten gebucht, Gegenkonto 1600. | aus dem Dauerbeleg abgeleitet | Gegenkonto eher „sonstige Verbindlichkeiten“, das ist nicht im Kontenplan | 🟠 |
| L7 | **Kaution gegen 1600 gebucht:** Die Kaution ist keine Lieferverbindlichkeit. | mangels Zahlungsinfo als Platzhalter gebucht | Bei Zahlung wäre 1500 an 1200 richtig. | 🟠 |
| L8 | **Grundabgaben:** gebucht, obwohl der betriebliche Bezug unklar ist; Straßenreinigung und Abfall auf 4980; Datum = Bescheiddatum 02.01. | Status `beanstandet` | ggf. komplett nicht betrieblich (−1.174,56 € Aufwand) | 🟠 |
| L9 | **Grundsteuer in GuV-Posten 16** („sonstige Steuern“) | nach § 275 Abs. 2 Nr. 16 HGB | manche Praxis zeigt sie in Posten 8; das ändert die Ergebniszeile nicht | 🟢 vertretbar |
| L10 | **Negatives Eigenkapital in der Bilanz** auf der Passivseite gezeigt statt als Aktivposten nach § 268 Abs. 3 HGB | zur Abstimmung vereinfacht, Fußnote gesetzt | für eine formale Bilanz umstellen | 🟠 |
| L11 | **Bilanz-Annahme „nichts bezahlt“** | Bank bleibt bei 40.000 € | unrealistisch, ersetzen sobald Kontoauszüge vorliegen | 🟠 |
| L12 | **Auffälligkeit A13** (Cent-Rundungen, Platzhalter „20JJ“, „0PROD“) ist eher kosmetisch. Zählt sie als „Auffälligkeit“? | mitgezählt | ohne A13 wären es 12 | 🟠 |
| L13 | **Fälligkeitsfehler (Spanexempel, 20JJ03052):** Beide sind Kopien, bei denen die Datumsverschiebung unvollständig ist. Vermutlich ein Effekt beim Erzeugen der Testdaten, fachlich aber ein Indiz für nachträgliche Datumsänderung. | als Teil von A11 gezählt | – | 🟠 |
| L15 | **Lieferdatum = Rechnungsdatum in jeder Kopie:** Wir übernehmen das Rechnungsdatum als Leistungsdatum, eine andere Information gibt es nicht. | Buchungsdatum = Rechnungsdatum | – | 🟢 vertretbar |
| L14 | **Skills:** Die openaccountants-Skills haben wenige Installationen und verweisen oft an Berater. Normzitate haben wir nicht einzeln gegen gesetze-im-internet.de geprüft. | zitiert: §§ 14, 15 UStG, § 6 EStG, §§ 240, 275 HGB, § 8 KStG, § 49 GmbHG u. a. | Zitierfehler sind möglich, vor einer echten Verwendung prüfen | 🟠 |

---

## Verlauf

| Datum | Änderung |
|---|---|
| 30.11.2026 | Liste angelegt: 5 Entscheidungen (N), 16 Mandantenfragen (M), 14 Fragezeichen in der Lösung (L). Noch keine Frage beantwortet. |
| 30.11.2026 | **N1 erledigt:** Das öffentliche Repository ist in Ordnung. |
| 30.11.2026 | **N2 geprüft** (`pruefung-rechnungsnummern.md`): Die 147 Belege sind inhaltlich dieselben Rechnungen wie die Originale (bytegleich bis auf Rechnungs-, Liefer- und Fälligkeitsdatum, um +3/+6/+9 Monate verschoben). 139 tragen rückwärts laufende Nummern, der eigene Nummernkreis ist ohne Kopien lückenlos (03046 bis 03097). Neu gefunden: Fälligkeitsfehler in Rg. 20JJ03052 (in A11 ergänzt). M5, M6 und M15 sind umformuliert, L15 ist neu. Die Umbuchung wartet auf Freigabe. |

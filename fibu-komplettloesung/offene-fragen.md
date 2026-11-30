# Offene Fragen und Fragezeichen

Diese Liste wird bei jeder Änderung an der Lösung fortgeschrieben. Eine Frage wird erst gestrichen, wenn sie beantwortet ist. Dabei kommen Antwort, Datum und Auswirkung in den **Verlauf** am Ende.

Es gibt drei Arten von offenen Punkten:

- **M** – Fragen an den Mandanten (fachlich; sie stehen auch im Mandantenschreiben)
- **L** – Fragezeichen in unserer eigenen Lösung (Annahmen, Ermessensentscheidungen, Unsicherheiten)
- **N** – Entscheidungen, die du als Auftraggeber bzw. Dozent treffen musst

Status: 🔴 offen, wirkt stark auf die Zahlen · 🟠 offen · 🟢 erledigt

---

## B – Buchungsstand: Was ist gebucht, was steht noch aus?

**Belege:** Alle 271 Belege stehen im Journal. Kein Beleg ist unbearbeitet.

| Gruppe | Belege | Buchungswirkung |
|---|---:|---|
| `gebucht`: Standardfälle, abschließend | 116 | ja |
| `offen`: gebucht, Rückfrage kann den Betrag ändern | 2 | ja: Tankbeleg 31559 (A9), Farben-Fritzebeispiel 2001 (A10) |
| `beanstandet`, unter Vorbehalt gebucht | 6 | ja: Mietvertrag (A1), Grundabgabenbescheid (A7), 2 × Dietrich (A8), 2 × Kopierer (A6) |
| `beanstandet`, Kopie, Nullbuchung | 147 | nein (A2, A3) |

**Noch nicht gebuchte Vorgänge.** Hierfür fehlen Unterlagen oder ein Auslöser:

| # | Vorgang | Fehlende Grundlage | Status |
|---|---|---|---|
| B1 | Zahlungsein- und -ausgänge, Ausgleich von 1400 und 1600, Bank 1200 | Kontoauszüge | 🔴 |
| B2 | Skonto (AR: 2 % in 10 Tagen; ER: 2–3 %) | Kontoauszüge | 🟠 |
| B3 | Bestandsveränderung bzw. Vorräte zum 31.12. | Inventur (A4) | 🔴 |
| B4 | Zahlung der Kaution (1500 an 1200 statt gegen 1600) | Zahlungsnachweis (A1) | 🟠 |
| B5 | Betriebskosten-Vorauszahlungen zur Wohnung | Betrag fehlt im Mietvertrag (A1) | 🟠 |
| B6 | Umbuchung 1548 an 1576 (164,26 €) | berichtigte Dietrich-Rechnungen (A8) | 🟠 |
| B7 | ggf. Verbindlichkeit/Rückstellung § 14c UStG bis 8.852,25 € | Antwort zum Versand der AR-Kopien (A3) | 🔴 |
| B8 | ggf. Weiterbelastung der Miete an einen Gesellschafter bzw. vGA-Korrektur | Antwort zur Nutzung der Wohnung (A1) | 🟠 |
| B9 | Personal, Energie, Versicherungen, Werkstattmiete, Kfz | Belege fehlen (A5) | 🔴 |
| B10 | Steuerrückstellungen (KSt/GewSt) | entfällt bei Verlust; erst nach Klärung von A1 (vGA) beurteilbar | 🟢 derzeit keine |

---

## N – Entscheidungen für dich

| # | Frage | Warum wichtig | Status |
|---|---|---|---|
| N1 | ~~Die Lösung liegt in einem öffentlichen Repository. Soll das so bleiben?~~ | Antwort: **in Ordnung** | 🟢 |
| N2 | ~~Viermal verwendete Rechnungsnummern: Sollen die Kopien ausgebucht werden?~~ | Antwort: **ja**. Umgesetzt am 30.11.2026: 147 Nullbuchungen (`AR-KOPIE`/`ER-KOPIE`), alle Abgaben aktualisiert | 🟢 |
| N3 | **Kennzahl 1 „davon gebucht“:** Wir zählen nur Belege mit Buchungswirkung, also 271 / 124 / 153. „Beanstandet“ enthält sowohl unter Vorbehalt gebuchte Belege (6) als auch die nicht gebuchten Kopien (147). Ist diese Zählweise so gewünscht? | Eine Alternative wäre 271 / 124 / 6 + 147 Kopien getrennt ausweisen | 🟠 |
| N4 | **Stimmen die 13 Auffälligkeiten mit eurer Liste überein?** Die Aufgabe nennt „mindestens sieben“, die Liste der Autoren kennen wir nicht. | Bewertung von Kriterium „Auffälligkeiten“ (25 %) | 🟠 |
| N5 | **Einheitliche Vorsteuer-Linie?** Siehe L3. Soll die Vorsteuer bei allen zweifelhaften Belegen zurückgestellt werden oder nur bei formellen Mängeln? | Ändert die Zahllast um bis zu 524,12 € (Kopierer 513,00 + Kraftstoff 11,12) | 🟠 |

## M – Fragen an den Mandanten

| # | Frage | Beleg(e) | Mögliche Auswirkung | Status |
|---|---|---|---|---|
| M1 | Wer nutzt die Wohnung Nr. 5 (200 m², „zu Wohnzwecken“)? Gibt es einen Vertrag mit einem Gesellschafter? | `26_BAKO_ER_Mietvertrag.pdf` | 19.920 €/Jahr; vGA außerbilanziell | 🔴 |
| M2 | Wo ist die Werkstatt, und gibt es dafür einen Mietvertrag? | – (fehlt) | Aufwand fehlt, Ergebnis wird schlechter | 🔴 |
| M3 | Wie hoch sind die Betriebskosten-Vorauszahlungen zur Wohnung? | Mietvertrag § 2 | Aufwand fehlt | 🟠 |
| M4 | Wurde die Kaution von 3.000 € gezahlt, und in welcher Form? | Mietvertrag § 5 | Bilanz (1500 / 1200) | 🟠 |
| M5 | Wie sind die 81 Lieferanten-Kopien entstanden? Sie sind nicht gebucht. Wurden sie bezahlt? (Abgleich mit Bank) | Regel `ER-MAT-NR` im Journal | falls doch echt: +97.980,84 € Aufwand, +18.616,38 € Vorsteuer | 🔴 |
| M6 | Wurden die 66 eigenen Rechnungskopien an Kunden versandt? Wer hat sie erzeugt? | Regel `AR-19-NR` | Umsatz 46.590,93 € nicht gebucht; bei Versand USt-Risiko nach § 14c Abs. 2 UStG bis 8.852,25 € | 🔴 |
| M7 | Inventur zum 31.12.2026: Wie viel Material, Halbfertiges und Fertiges war auf Lager? | – (fehlt) | Ergebnis wird besser, Betrag unbekannt | 🔴 |
| M8 | Warum gibt es ab April kaum noch Belege (Umsatz Apr–Nov 12.409,03 €) und für Juni, September und Dezember gar keine? | – | Vollständigkeit, Schätzungsrisiko | 🔴 |
| M9 | Wo sind Kontoauszüge, Kasse, Löhne, Geschäftsführervergütung, Energie, Versicherungen und Telefon? | – (fehlt) | Vollständigkeit; Zahlungen und Skonto nicht buchbar | 🔴 |
| M10 | Gibt es die drei gebuchten Kopierer im Betrieb, und wo stehen sie? | Bürobedarf Test 1088 (Original 20.01.), 4002 | je Gerät 899,99 € Anschaffungskosten und 171 € Vorsteuer | 🟠 |
| M11 | Welches Grundstück betrifft der Bescheid aus Musterhausen, und wem gehört es? | `26_BAKO_ER_Grundabgabenbescheid.pdf` | 1.174,56 €; ggf. fehlt ein Grundstück in der Bilanz | 🟠 |
| M12 | Liegen berichtigte Rechnungen von Dietrich Tonexempel vor? | 60528 (Original 11.01.), 78997 | +164,26 € Vorsteuer | 🟠 |
| M13 | Welches Fahrzeug wurde betankt? Gibt es ein Fahrtenbuch oder die 1-%-Regel? | Mustertankstelle 31559 (Original 13.01.) | 58,52 € + 11,12 € Vorsteuer | 🟠 |
| M14 | Farben-Fritzebeispiel Rg. 2001: Ist das eine Doppellieferung? Woher kommt der Preis 20,60 statt 18,50 €? | 2001 vom 16.02. vs. 1895 vom 14.02. | 420 € bis 4.984 € Aufwand | 🟠 |
| M15 | Fälligkeit passt nicht zum Rechnungsdatum: Spanexempel 6831 (03.08., fällig 18.06.) und eigene Rg. 20JJ03052 (25.07., fällig 26.07.) | beide sind Kopien, nicht gebucht | keine Buchungswirkung; Indiz für nachträgliche Datumsänderung | 🟠 |
| M16 | Einberufung der Gesellschafterversammlung (§ 49 Abs. 3 GmbHG): Das Eigenkapital ist auch nach der Bereinigung negativ (−6.578,12 €). | – | rechtliche Pflicht der Geschäftsführung | 🔴 |
| M17 | Wurden die 66 Kopien Ihrer eigenen Rechnungen an Kunden versandt? Falls ja: schriftlich stornieren | AR-KOPIE | § 14c-Risiko 8.852,25 €; aus der Erstattung würde eine Zahllast von 3.706,41 € | 🔴 |

## L – Fragezeichen in unserer Lösung

| # | Unsicherheit | Was wir gemacht haben | Alternative / Risiko | Status |
|---|---|---|---|---|
| L1 | **Doppelnummern:** Die Kopien sind ausgebucht. Rest-Unsicherheit: 8 der 147 Kopien lassen sich nicht über rückwärts laufende Nummern belegen (Tankstelle, frühe Kopien bei Bürobedarf, Dietrich und Unkastester). Sie folgen aber demselben Muster. | Nullbuchung wie die übrigen | Es bleibt ein kleines Restrisiko, dass einzelne echte Folgelieferungen darunter sind | 🟠 |
| L2 | **Dietrich „Muster GmbH“:** Ist die Kurzbezeichnung wirklich schädlich? Die Anschrift stimmt. Nach Abschn. 14.5 Abs. 2 UStAE genügt eine eindeutige Identifizierbarkeit. | Vorsteuer konservativ auf 1548 zurückgestellt | Vorsteuer wäre evtl. sofort abziehbar (+383,02 € Erstattung) | 🟠 |
| L3 | **Uneinheitliche Vorsteuer-Linie:** Bei Kopierern (3 Geräte) und Kraftstoff haben wir die Vorsteuer trotz Zweifeln abgezogen, bei Dietrich nicht. | Begründung: Dietrich hat einen *formellen* Mangel, Kopierer und Kraftstoff haben *Plausibilitätszweifel* | vertretbar, aber in der Präsentation angreifbar (= N5) | 🟠 |
| L4 | **Nutzungsdauer Kopierer 7 Jahre:** aus dem Gedächtnis (AfA-Tabelle AV), Fundstelle nicht verifiziert | 7 Jahre, monatsgenau | bei anderer ND ändert sich die AfA 2026 (235,71 €) | 🟠 |
| L5 | **Miete als Aufwand bei der GmbH:** Wenn ein Gesellschafter wohnt, wäre ggf. eine Forderung oder Weiterbelastung richtiger. | 4210, Status `beanstandet` | HGB-Ergebnis +19.920 € bei Weiterbelastung | 🟠 |
| L6 | **Mietsollstellung ohne Rechnung:** Wir haben 12 Monatsmieten zum Monatsersten gebucht, Gegenkonto 1600. | aus dem Dauerbeleg abgeleitet | Gegenkonto eher „sonstige Verbindlichkeiten“, das ist nicht im Kontenplan | 🟠 |
| L7 | **Kaution gegen 1600 gebucht:** Die Kaution ist keine Lieferverbindlichkeit. | mangels Zahlungsinfo als Platzhalter gebucht | Bei Zahlung wäre 1500 an 1200 richtig. | 🟠 |
| L8 | **Grundabgaben:** gebucht, obwohl der betriebliche Bezug unklar ist; Straßenreinigung und Abfall auf 4980; Datum = Bescheiddatum 02.01. | Status `beanstandet` | ggf. komplett nicht betrieblich (−1.174,56 € Aufwand) | 🟠 |
| L9 | **Grundsteuer in GuV-Posten 16** („sonstige Steuern“) | nach § 275 Abs. 2 Nr. 16 HGB | manche Praxis zeigt sie in Posten 8; das ändert die Ergebniszeile nicht | 🟢 vertretbar |
| L10 | **Negatives Eigenkapital in der Bilanz** auf der Passivseite gezeigt statt als Aktivposten nach § 268 Abs. 3 HGB | zur Abstimmung vereinfacht, Fußnote gesetzt | für eine formale Bilanz umstellen | 🟠 |
| L11 | **Bilanz-Annahme „nichts bezahlt“** | Bank bleibt bei 40.000 € | unrealistisch, ersetzen sobald Kontoauszüge vorliegen | 🟠 |
| L12 | **Auffälligkeit A13** (Cent-Rundungen, Platzhalter „20JJ“, „0PROD“) ist eher kosmetisch. Zählt sie als „Auffälligkeit“? | mitgezählt | ohne A13 wären es 12 | 🟠 |
| L13 | **Fälligkeitsfehler (Spanexempel, 20JJ03052):** Beide sind Kopien, bei denen die Datumsverschiebung unvollständig ist. Vermutlich ein Effekt beim Erzeugen der Testdaten, fachlich aber ein Indiz für nachträgliche Datumsänderung. | als Teil von A11 gezählt | – | 🟠 |
| L16 | **Nullbuchung mit 0,00 € in Soll und Haben:** Das Journalformat sieht keine Vermerkzeile vor. Wir verwenden 0,00 €, damit jeder Beleg im Journal steht. Prüfer oder Dozent könnten Storno-Paare (Buchung + Gegenbuchung) erwarten. | 0,00-Buchung, Betrag nur in der Begründung | Format-Auslegung | 🟠 |
| L17 | **Monatsbild ab April:** Nach der Bereinigung gibt es ab April kaum Geschäft. Das kann echt sein oder auf fehlende Belege hindeuten. | so dargestellt, Rückfrage A5 | Interpretation in Grafik und Analyse hängt daran | 🟠 |
| L15 | **Lieferdatum = Rechnungsdatum in jeder Kopie:** Wir übernehmen das Rechnungsdatum als Leistungsdatum, eine andere Information gibt es nicht. | Buchungsdatum = Rechnungsdatum | – | 🟢 vertretbar |
| L14 | **Skills:** Die openaccountants-Skills haben wenige Installationen und verweisen oft an Berater. Normzitate haben wir nicht einzeln gegen gesetze-im-internet.de geprüft. | zitiert: §§ 14, 15 UStG, § 6 EStG, §§ 240, 275 HGB, § 8 KStG, § 49 GmbHG u. a. | Zitierfehler sind möglich, vor einer echten Verwendung prüfen | 🟠 |

---

## Verlauf

| Datum | Änderung |
|---|---|
| 30.11.2026 | Liste angelegt: 5 Entscheidungen (N), 16 Mandantenfragen (M), 14 Fragezeichen in der Lösung (L). Noch keine Frage beantwortet. |
| 30.11.2026 | **N1 erledigt:** Das öffentliche Repository ist in Ordnung. |
| 30.11.2026 | **N2 geprüft** (`pruefung-rechnungsnummern.md`): Die 147 Belege sind inhaltlich dieselben Rechnungen wie die Originale (bytegleich bis auf Rechnungs-, Liefer- und Fälligkeitsdatum, um +3/+6/+9 Monate verschoben). 139 tragen rückwärts laufende Nummern, der eigene Nummernkreis ist ohne Kopien lückenlos (03046 bis 03097). Neu gefunden: Fälligkeitsfehler in Rg. 20JJ03052 (in A11 ergänzt). M5, M6 und M15 sind umformuliert, L15 ist neu. Die Umbuchung wartet auf Freigabe. |
| 30.11.2026 | **N2 umgesetzt:** 147 Kopien als Nullbuchung (`AR-KOPIE`/`ER-KOPIE`), Status `beanstandet`. Neue Zahlen: Umsatz 45.269,65 €, Material 70.458,98 €, Zahllast −5.145,84 €, Ergebnis −46.578,12 €, Eigenkapital −6.578,12 €. Alle Abgaben und die Grafik sind aktualisiert. M5, M6, M8, M10, M12–M16 sind angepasst; M17, L16 und L17 sind neu; L1, L3 und L4 sind aktualisiert. |
| 30.11.2026 | Abschnitt **B – Buchungsstand** ergänzt: Alle 271 Belege stehen im Journal (116 gebucht, 2 offen, 6 unter Vorbehalt, 147 Kopien als Nullbuchung). Die noch nicht buchbaren Vorgänge sind als B1–B10 aufgelistet. |

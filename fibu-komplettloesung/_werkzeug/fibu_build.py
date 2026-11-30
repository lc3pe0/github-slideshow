#!/usr/bin/env python3
"""Erzeugt journal.csv und zahlen.json fuer das Mandat Muster zu Testzwecken GmbH 2026.

Aufruf:  python3 -I fibu_build.py <Pfad zu Belege/> <Ausgabeordner>

Regelwerk: siehe ../regelwerk.md. Jede Regel-ID im Skript entspricht einer Regel dort.
"""
import sys, os, glob, json, csv, collections
import xml.etree.ElementTree as ET
from decimal import Decimal as D, ROUND_HALF_UP

NS = {'cbc': 'urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2',
      'cac': 'urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2'}
BELEGE, OUT = sys.argv[1], sys.argv[2]
q = lambda x: D(x).quantize(D('0.01'), ROUND_HALF_UP)
MANDANT = 'Muster zu Testzwecken GmbH'

KONTEN = {
    '0490': 'Sonstige Betriebs- und Geschäftsausstattung',
    '1400': 'Forderungen aus Lieferungen und Leistungen',
    '1500': 'Sonstige Vermögensgegenstände',
    '1548': 'Vorsteuer, Abzug zurückgestellt (neu)',
    '1576': 'Abziehbare Vorsteuer 19 %',
    '1600': 'Verbindlichkeiten aus Lieferungen und Leistungen',
    '1700': 'Sonstige Verbindlichkeiten (neu)',
    '1776': 'Umsatzsteuer 19 %',
    '3400': 'Wareneingang / Fertigungsmaterial 19 % Vorsteuer',
    '4210': 'Miete (unbewegliche Wirtschaftsgüter)',
    '4340': 'Sonstige Betriebssteuern',
    '4530': 'Laufende Kfz-Betriebskosten',
    '4830': 'Abschreibungen auf Sachanlagen',
    '4980': 'Sonstige betriebliche Aufwendungen',
    '8400': 'Erlöse 19 % USt',
}


def t(e, p):
    x = e.find(p, NS)
    return x.text.strip() if x is not None and x.text else None


def lese(datei, typ):
    r = ET.parse(datei).getroot()
    d = dict(typ=typ, datei=os.path.basename(datei), nr=t(r, 'cbc:ID'), datum=t(r, 'cbc:IssueDate'),
             faellig=t(r, 'cbc:DueDate'),
             lieferant=t(r, 'cac:AccountingSupplierParty/cac:Party/cac:PartyLegalEntity/cbc:RegistrationName'),
             kunde=t(r, 'cac:AccountingCustomerParty/cac:Party/cac:PartyLegalEntity/cbc:RegistrationName'),
             netto=D(t(r, 'cac:LegalMonetaryTotal/cbc:TaxExclusiveAmount')),
             ust=D(t(r, 'cac:TaxTotal/cbc:TaxAmount')),
             brutto=D(t(r, 'cac:LegalMonetaryTotal/cbc:TaxInclusiveAmount')),
             saetze=[t(s, 'cac:TaxCategory/cbc:Percent') for s in r.findall('cac:TaxTotal/cac:TaxSubtotal', NS)],
             pos=[dict(menge=D(t(l, 'cbc:InvoicedQuantity')), name=t(l, 'cac:Item/cbc:Name'),
                       betrag=D(t(l, 'cbc:LineExtensionAmount')), preis=D(t(l, 'cac:Price/cbc:PriceAmount')))
                  for l in r.findall('cac:InvoiceLine', NS)])
    assert d['netto'] + d['ust'] == d['brutto'], d['datei']
    assert sum(p['betrag'] for p in d['pos']) == d['netto'], d['datei']
    assert d['saetze'] == ['19'], d['datei']
    return d


ar = [lese(f, 'AR') for f in sorted(glob.glob(os.path.join(BELEGE, 'AR_XRechnung', '*.xml')))]
er = [lese(f, 'ER') for f in sorted(glob.glob(os.path.join(BELEGE, 'ER_XRechnung', '*.xml')))]
pdfs = sorted(os.path.basename(f) for f in glob.glob(os.path.join(BELEGE, 'ER_XRechnung', '*.pdf')))
assert len(ar) == 118 and len(er) == 151 and len(pdfs) == 2

# Wiederholte Rechnungsnummern: erste Verwendung (chronologisch) vs. Wiederholung
def wiederholungen(belege, schluessel):
    gruppen = collections.defaultdict(list)
    for d in belege:
        gruppen[schluessel(d)].append(d)
    for g in gruppen.values():
        g.sort(key=lambda d: (d['datum'], d['datei']))
        for i, d in enumerate(g):
            d['nr_anzahl'] = len(g)
            d['nr_erste'] = g[0]
            d['nr_index'] = i
wiederholungen(ar, lambda d: d['nr'])
wiederholungen(er, lambda d: (d['lieferant'], d['nr']))

zeilen = []
belegstatus = {}  # belegdatei -> status (schwerster)
RANG = {'gebucht': 0, 'geklaert': 1, 'offen': 2, 'beanstandet': 3}
bid = 0


def de(x):
    return f"{q(x):.2f}".replace('.', ',')


def buche(datum, belegnr, datei, posten, text, regel, begr, status):
    """posten: Liste (konto, soll, haben, begruendung_zusatz)"""
    global bid
    bid += 1
    s = sum(q(p[1] or 0) for p in posten)
    h = sum(q(p[2] or 0) for p in posten)
    assert s == h, (datei, s, h)
    for konto, soll, haben, zusatz in posten:
        zeilen.append(dict(buchung_id=bid, datum=datum, belegnr=belegnr, belegdatei=datei, konto=konto,
                           kontobezeichnung=KONTEN[konto], soll=de(soll) if soll is not None else '',
                           haben=de(haben) if haben is not None else '', buchungstext=text.replace(';', ','), regel_id=regel,
                           begruendung=(begr + (f' {zusatz}' if zusatz else '')).replace(';', ','), status=status))
    alt = belegstatus.get(datei)
    if alt is None or RANG[status] > RANG[alt]:
        belegstatus[datei] = status


def de_datum(iso):
    return f"{iso[8:10]}.{iso[5:7]}.{iso[0:4]}"


# ---------------- Kopien (Rechnungsnummer bereits verwendet) ----------------
# Pruefung: _werkzeug/pruef_kopien.py / pruefung-rechnungsnummern.md – alle Wiederholungen sind bytegleich zum
# Original bis auf Rechnungs-, Liefer- und Faelligkeitsdatum (+3/+6/+9 Monate). Keine eigenen Geschaeftsvorfaelle.
# Entscheidung N2 (Auftraggeber, 30.11.2026): als Nullbuchung mit Status 'beanstandet' fuehren.
def nummer(x):
    z = ''.join(c for c in x if c.isdigit())
    return int(z) if z else None


def rueckwaerts(d):
    """Hoechste Nummer, die derselbe Aussteller vor diesem Datum vergeben hat, falls groesser als die eigene."""
    pool = ar if d['typ'] == 'AR' else [x for x in er if x['lieferant'] == d['lieferant']]
    frueher = [x['nr'] for x in pool if x['datum'] < d['datum'] and nummer(x['nr']) > nummer(d['nr'])]
    return max(frueher, key=nummer) if frueher else None


def kopie(d, konto_soll, konto_haben, art):
    o = d['nr_erste']
    begr = (f"Kopie der Rechnung {d['nr']} vom {de_datum(o['datum'])} (Datei {o['datei']}): Inhalt bytegleich, nur "
            f"Rechnungs-, Liefer- und Fälligkeitsdatum um {d['nr_index'] * 3} Monate verschoben"
            + (f", Nummer liegt unter der bereits zuvor vergebenen Nr. {rueckwaerts(d)} desselben Ausstellers" if rueckwaerts(d) else "")
            + ". Kein eigener Geschäftsvorfall nachgewiesen (Belegprinzip "
            "§ 238 Abs. 1 HGB, § 146 Abs. 1 AO). Nullbuchung ohne Erfolgs- und USt-Wirkung, "
            f"Belegbetrag {de(d['brutto'])} brutto / {de(d['netto'])} netto nur nachrichtlich.")
    if d['faellig'] and (d['faellig'] < d['datum'] or (d['typ'] == 'AR' and d['faellig'][:7] == d['datum'][:7])):
        begr += f" Zusätzlich passt die Fälligkeit {de_datum(d['faellig'])} nicht zum Datumsmuster der übrigen Exemplare."
    if d['typ'] == 'AR':
        begr += (" Falls an den Kunden versandt: ausgewiesene USt von "
                 f"{de(d['ust'])} EUR wird nach § 14c Abs. 2 UStG bis zur Berichtigung geschuldet – Rückfrage.")
    else:
        begr += " Keine Vorsteuer (§ 15 Abs. 1 Nr. 1 UStG: keine nachgewiesene Leistung). Zahlung? Abgleich mit Bank."
    regel = 'AR-KOPIE' if d['typ'] == 'AR' else 'ER-KOPIE'
    partner = d['kunde'] if d['typ'] == 'AR' else d['lieferant']
    vorgaenge.append((d['datum'], 0 if d['typ'] == 'AR' else 1, lambda: buche(
        d['datum'], d['nr'], d['datei'], [(konto_soll, D('0'), None, ''), (konto_haben, None, D('0'), '')],
        f"{d['typ']} {d['nr']} {partner} – Kopie {art}, nicht gebucht", regel, begr, 'beanstandet')))


# ---------------- Ausgangsrechnungen ----------------
vorgaenge = []
for d in ar:
    text = f"AR {d['nr']} {d['kunde']}"
    if d['nr_index'] > 0:
        kopie(d, '1400', '8400', 'Ausgangsrechnung')
        continue
    regel, status = 'AR-19', 'gebucht'
    begr = 'Ausgangsrechnung 19 % USt, Soll-Versteuerung (§ 13 Abs. 1 Nr. 1a UStG), Forderung zum Rechnungsdatum.'
    if d['nr_anzahl'] > 1:
        begr += (f" Rechnungsnummer erscheint im Bestand noch {d['nr_anzahl'] - 1}-mal als Kopie mit verschobenem "
                 "Datum (dort Nullbuchung).")
    vorgaenge.append((d['datum'], 0, lambda d=d, text=text, regel=regel, begr=begr, status=status: buche(
        d['datum'], d['nr'], d['datei'], [
            ('1400', d['brutto'], None, ''),
            ('8400', None, d['netto'], 'Nettoentgelt lt. Beleg.'),
            ('1776', None, d['ust'], 'USt lt. Beleg.')],
        text, regel, begr, status)))

# ---------------- Eingangsrechnungen ----------------
KOPIERER_ND = 7  # Jahre, AfA-Tabelle AV Fundstelle 6.14.10 'Vervielfaeltigungsgeraete' (BMF), geprueft 30.11.2026
anlagen = []
for d in er:
    text = f"ER {d['nr']} {d['lieferant']}"
    pos_namen = ', '.join(sorted({p['name'] for p in d['pos']}))
    if d['nr_index'] > 0:
        ist_kopierer = d['lieferant'] == 'Bürobedarf Test'
        ist_tank = d['lieferant'] == 'Mustertankstelle Schmidt'
        kopie(d, '0490' if ist_kopierer else ('4530' if ist_tank else '3400'), '1600', 'Eingangsrechnung')
        continue
    hinweis_nr = (f" Rechnungsnummer {d['nr']} erscheint im Bestand noch {d['nr_anzahl'] - 1}-mal als Kopie mit "
                  "verschobenem Datum (dort Nullbuchung).") if d['nr_anzahl'] > 1 else ''
    status = 'gebucht'

    if d['lieferant'] == 'Bürobedarf Test' and all('kopier' in p['name'].lower() for p in d['pos']):
        # Kopiergeraete: je Stueck > 800 EUR netto -> kein GWG, aktivieren
        stueckpreis = d['pos'][0]['preis']
        stueck = sum(p['menge'] for p in d['pos'])
        regel = 'ER-ANL'
        begr = (f"{int(stueck)} Digitalkopiergerät(e) à {de(stueckpreis)} EUR netto. Selbständig nutzbares bewegliches "
                "Anlagegut; Anschaffungskosten je Gerät über 800 EUR, daher kein GWG (§ 6 Abs. 2 EStG) und kein Bürobedarf – "
                "Aktivierung (§ 246, § 253 Abs. 1 HGB). Vorsteuer § 15 Abs. 1 Nr. 1 UStG. Beanstandet: Existenz und betriebliche Nutzung "
                "der Geräte nachweisen (3 Kopierer im Jahr für eine Schreinerei ungewöhnlich)."
                + hinweis_nr)
        anlagen.append(d)
        vorgaenge.append((d['datum'], 1, lambda d=d, text=text, begr=begr: buche(
            d['datum'], d['nr'], d['datei'], [
                ('0490', d['netto'], None, ''), ('1576', d['ust'], None, ''), ('1600', None, d['brutto'], '')],
            text + ' Kopiergerät', 'ER-ANL', begr, 'beanstandet')))
        continue

    if d['lieferant'] == 'Mustertankstelle Schmidt':
        begr = ("Kraftstoff (Benzin E10) als laufende Kfz-Kosten mit Vorsteuer gebucht. Offen: im Belegbestand ist kein "
                "Firmenfahrzeug (Kauf, Leasing, Kfz-Steuer, Versicherung) erkennbar – betriebliches Fahrzeug und "
                "Privatnutzung klären (§ 4 Abs. 4 EStG, § 15 Abs. 1 UStG)." + hinweis_nr)
        vorgaenge.append((d['datum'], 1, lambda d=d, text=text, begr=begr: buche(
            d['datum'], d['nr'], d['datei'], [
                ('4530', d['netto'], None, ''), ('1576', d['ust'], None, ''), ('1600', None, d['brutto'], '')],
            text + ' Kraftstoff', 'ER-KFZ', begr, 'offen')))
        continue

    if d['kunde'] != MANDANT:
        begr = (f"Materialeinkauf ({pos_namen}) als Aufwand gebucht. Beanstandet: Leistungsempfänger lautet "
                f"'{d['kunde']}' statt '{MANDANT}' (§ 14 Abs. 4 Nr. 1 UStG). Vorsteuer bis zur Rechnungsberichtigung "
                "(§ 31 Abs. 5 UStDV) auf 1548 zurückgestellt, nicht in der Zahllast." + hinweis_nr)
        vorgaenge.append((d['datum'], 1, lambda d=d, text=text, begr=begr: buche(
            d['datum'], d['nr'], d['datei'], [
                ('3400', d['netto'], None, ''), ('1548', d['ust'], None, ''), ('1600', None, d['brutto'], '')],
            text + ' Material', 'ER-MAT-EMPF', begr, 'beanstandet')))
        continue

    regel = 'ER-MAT'
    begr = (f"Fertigungsmaterial ({pos_namen}), 19 % Vorsteuer abziehbar (§ 15 Abs. 1 Nr. 1 UStG). "
            "Verbrauch/Bestand mangels Inventur nicht abgegrenzt.") + hinweis_nr
    if d['faellig'] and d['faellig'] < d['datum']:
        begr += f" Formfehler: Fälligkeit {de_datum(d['faellig'])} liegt vor dem Rechnungsdatum – Rückfrage."
        regel, status = 'ER-MAT-DAT', 'offen'
    if d['lieferant'] == 'Farben-Fritzebeispiel' and d['nr'] == '2001':
        begr += (" Auffällig: identische Mengen wie Rechnung 1895 zwei Tage zuvor (Doppellieferung?), Lasur Eiche "
                 "20,60 statt 18,50 EUR/Stück (+420,00 EUR netto). Der Preis 20,60 erscheint auch in Rg. 1734, sonst 18,50 – "
                 "Preisvereinbarung prüfen.")
        regel, status = 'ER-MAT-PREIS', 'offen'
    vorgaenge.append((d['datum'], 1, lambda d=d, text=text, begr=begr, regel=regel, status=status: buche(
        d['datum'], d['nr'], d['datei'], [
            ('3400', d['netto'], None, ''), ('1576', d['ust'], None, ''), ('1600', None, d['brutto'], '')],
        text + ' Material', regel, begr, status)))

# ---------------- Dauerbelege (PDF) ----------------
MV = '26_BAKO_ER_Mietvertrag.pdf'
GA = '26_BAKO_ER_Grundabgabenbescheid.pdf'
assert MV in pdfs and GA in pdfs
miet_begr = ("Monatliche Miete lt. Mietvertrag § 2 (Grundmiete 1.600,00 + Stellplatz 60,00), Sollstellung zum "
             "Monatsersten (§ 3). Wohnraummiete steuerfrei (§ 4 Nr. 12a UStG), keine Vorsteuer. Beanstandet: Vertrag "
             "über Wohnraum 'zu Wohnzwecken' (200 m², 4 Zimmer) – betriebliche Veranlassung nicht belegt, bei Nutzung "
             "durch Gesellschafter verdeckte Gewinnausschüttung (§ 8 Abs. 3 S. 2 KStG). Betriebskosten-Vorauszahlung "
             "im Vertrag nicht beziffert. Vertrag weder datiert noch unterschrieben (S. 6), Anlagen 1–3 fehlen, Objektadresse "
             "'Musterhobel 5' statt 'Musterhobelweg 5'. Gebucht nach Vorsichtsprinzip (§ 252 Abs. 1 Nr. 4 HGB), da Mietbeginn 01.01.2026 "
             "vereinbart; unterschriebenes Exemplar und Zahlungsnachweis anfordern.")
for m in range(1, 13):
    datum = f"2026-{m:02d}-01"
    vorgaenge.append((datum, 2, lambda datum=datum, m=m: buche(
        datum, f"MV-2026-{m:02d}", MV, [('4210', D('1660.00'), None, ''), ('1600', None, D('1660.00'), '')],
        f"Miete {m:02d}/2026 Wohnung Nr. 5 + Stellplatz 7, Vermieter W. Mustermann", 'DB-MIETE', miet_begr, 'beanstandet')))
vorgaenge.append(('2026-01-01', 3, lambda: buche(
    '2026-01-01', 'MV-KAUTION', MV, [('1500', D('3000.00'), None, ''), ('1700', None, D('3000.00'), '')],
    'Mietkaution lt. Mietvertrag § 5, Vermieter W. Mustermann', 'DB-KAUT',
    'Kaution ist rückzahlbare Sicherheit, kein Aufwand – Ausweis als sonstiger Vermögensgegenstand. Zahlung/Form '
    '(Sparbuch, Bürgschaft, Überweisung) unbekannt; Bis zum Zahlungsnachweis als sonstige Verbindlichkeit gegenüber dem Vermieter (keine Lieferung/Leistung, daher nicht 1600). Beanstandet wie Mietvertrag.',
    'beanstandet')))
ga_begr = ("Grundabgabenbescheid 2026 Stadt Musterhausen, 0 % USt (hoheitliche Abgaben, keine Vorsteuer). "
           "Beanstandet: Bescheid adressiert an 'Musterhobelweg 5, 99999 Musterhausen', Firmensitz ist 90451 Nürnberg; "
           "Grundsteuer trifft den Eigentümer (§ 10 GrStG), die GmbH ist laut Mietvertrag aber Mieterin – "
           "Grundbesitz der GmbH nicht belegt. Weitere Ungereimtheiten: "
           "PLZ 99999 und Telefonnummer mit Nürnberger Vorwahl 0911 für eine 'Stadt Musterhausen', Bescheid als 'Rechnung' mit "
           "Rechnungsnummer und 0 % USt gestaltet.")
vorgaenge.append(('2026-01-02', 4, lambda: buche(
    '2026-01-02', '2026001', GA, [
        ('4340', D('921.99'), None, 'Pos. 1 Grundsteuer.'),
        ('4980', D('252.57'), None, 'Pos. 2+3 Straßenreinigung 35,57 + Abfallbeseitigung 217,00.'),
        ('1600', None, D('1174.56'), 'Festsetzung, fällig in 12 Raten à 97,88.')],
    'Grundabgabenbescheid 2026 Stadt Musterhausen', 'DB-GRST', ga_begr, 'beanstandet')))

# ---------------- Abschreibungen (Jahresabschlussbuchung) ----------------
afa_summe = D('0')
anlagenverzeichnis = []
for d in sorted(anlagen, key=lambda d: d['datum']):
    monate = 12 - int(d['datum'][5:7]) + 1
    stueck = int(sum(p['menge'] for p in d['pos']))
    afa = q(d['netto'] / (KOPIERER_ND * 12) * monate)
    afa_summe += afa
    anlagenverzeichnis.append(dict(datei=d['datei'], nr=d['nr'], datum=d['datum'], stueck=stueck, ak=str(d['netto']),
                                   monate=monate, afa=str(afa), rbw=str(d['netto'] - afa)))
    vorgaenge.append(('2026-12-31', 5, lambda d=d, afa=afa, monate=monate: buche(
        '2026-12-31', f"AfA-{d['nr']}-{d['datum'][5:7]}", d['datei'], [('4830', afa, None, ''), ('0490', None, afa, '')],
        f"AfA 2026 Kopiergerät(e) aus ER {d['nr']} vom {de_datum(d['datum'])}", 'AFA-BGA',
        f"Lineare AfA § 253 Abs. 3 HGB / § 7 Abs. 1 EStG, Nutzungsdauer {KOPIERER_ND} Jahre (AfA-Tabelle AV Fundstelle 6.14.10 Vervielfältigungsgeräte), "
        f"zeitanteilig {monate}/12 ab Anschaffungsmonat: {de(d['netto'])} / {KOPIERER_ND * 12} Monate × {monate} = {de(afa)}.",
        'geklaert')))

for _, _, f in sorted(vorgaenge, key=lambda v: (v[0], v[1])):
    f()

# ---------------- Ausgabe ----------------
FELDER = ['buchung_id', 'datum', 'belegnr', 'belegdatei', 'konto', 'kontobezeichnung', 'soll', 'haben',
          'buchungstext', 'regel_id', 'begruendung', 'status']
with open(os.path.join(OUT, 'journal.csv'), 'w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, FELDER, delimiter=';', quoting=csv.QUOTE_MINIMAL, lineterminator='\n')
    w.writeheader()
    w.writerows(zeilen)

# ---------------- Kontrollrechnung aus dem geschriebenen Journal ----------------
salden = collections.defaultdict(lambda: D('0'))
je_buchung = collections.defaultdict(lambda: D('0'))
monat = collections.defaultdict(lambda: collections.defaultdict(lambda: D('0')))
with open(os.path.join(OUT, 'journal.csv'), encoding='utf-8') as fh:
    for z in csv.DictReader(fh, delimiter=';'):
        s = D(z['soll'].replace(',', '.')) if z['soll'] else D('0')
        h = D(z['haben'].replace(',', '.')) if z['haben'] else D('0')
        salden[z['konto']] += s - h
        je_buchung[z['buchung_id']] += s - h
        monat[z['datum'][:7]][z['konto']] += s - h
assert all(v == 0 for v in je_buchung.values())
assert sum(salden.values()) == 0
alle_belege = [d['datei'] for d in ar + er] + pdfs
assert set(alle_belege) == set(belegstatus), 'nicht jeder Beleg im Journal'

erl = -salden['8400']
aufw = {k: salden[k] for k in ['3400', '4210', '4340', '4530', '4830', '4980']}
ergebnis = erl - sum(aufw.values())
stat = collections.Counter(belegstatus.values())

lieferanten = collections.defaultdict(lambda: D('0'))
for d in er:
    if d['nr_index'] == 0:
        lieferanten[d['lieferant']] += d['netto']
kunden = collections.defaultdict(lambda: D('0'))
for d in ar:
    if d['nr_index'] == 0:
        kunden[d['kunde']] += d['netto']

zahlen = dict(
    belege=len(alle_belege), belege_ar=len(ar), belege_er_xml=len(er), belege_pdf=len(pdfs),
    belege_status=dict(stat), buchungssaetze=bid, journalzeilen=len(zeilen),
    salden={k: str(v) for k, v in sorted(salden.items())},
    umsatz=str(erl), material=str(salden['3400']), vorsteuer=str(salden['1576']), vorsteuer_zurueck=str(salden['1548']),
    ust=str(-salden['1776']), zahllast=str(-salden['1776'] - salden['1576']),
    aufwand={k: str(v) for k, v in aufw.items()}, ergebnis=str(ergebnis), afa=str(afa_summe),
    anlagen=anlagenverzeichnis,
    monate={m: {'umsatz': str(-v['8400']), 'material': str(v['3400']),
                'sonstiges': str(sum(v[k] for k in ['4210', '4340', '4530', '4830', '4980']))}
            for m, v in sorted(monat.items())},
    lieferanten={k: str(v) for k, v in sorted(lieferanten.items(), key=lambda x: -x[1])},
    kunden={k: str(v) for k, v in sorted(kunden.items(), key=lambda x: -x[1])},
    belege_erfolgswirksam=sum(1 for d in ar + er if d['nr_index'] == 0) + len(pdfs),
    ar_kopien_brutto=str(sum(d['brutto'] for d in ar if d['nr_index'] > 0)),
    er_kopien_brutto=str(sum(d['brutto'] for d in er if d['nr_index'] > 0)),
    ar_nr_wiederholt=sum(1 for d in ar if d['nr_index'] > 0), ar_nr_gruppen=sum(1 for d in ar if d['nr_index'] == 0 and d['nr_anzahl'] > 1),
    er_nr_wiederholt=sum(1 for d in er if d['nr_index'] > 0), er_nr_gruppen=sum(1 for d in er if d['nr_index'] == 0 and d['nr_anzahl'] > 1),
    ar_wiederholt_netto=str(sum(d['netto'] for d in ar if d['nr_index'] > 0)),
    ar_wiederholt_ust=str(sum(d['ust'] for d in ar if d['nr_index'] > 0)),
    er_wiederholt_netto=str(sum(d['netto'] for d in er if d['nr_index'] > 0)),
    er_wiederholt_ust=str(sum(d['ust'] for d in er if d['nr_index'] > 0)),
)
with open(os.path.join(OUT, '_werkzeug', 'zahlen.json'), 'w', encoding='utf-8') as fh:
    json.dump(zahlen, fh, ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in zahlen.items() if k not in ('monate', 'anlagen', 'lieferanten', 'kunden')}, ensure_ascii=False, indent=1))

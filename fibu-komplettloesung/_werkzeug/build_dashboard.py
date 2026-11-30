#!/usr/bin/env python3
"""Baut dashboard.html (eine Datei, offline) aus den Abgabedateien.

Aufruf (im Ordner fibu-komplettloesung):  python3 -I _werkzeug/build_dashboard.py
Quellen: journal.csv, _werkzeug/zahlen.json, _werkzeug/findings.json und alle .md-Abgaben.
"""
import csv, html, json, os, re

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
W = os.path.dirname(os.path.abspath(__file__))


def lies(name):
    with open(os.path.join(BASE, name), encoding='utf-8') as fh:
        return fh.read()


# ---------------- Mini-Markdown ----------------
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![*\w])\*([^*\n]+)\*(?!\*)', r'<em>\1</em>', t)
    t = re.sub(r'~~([^~]+)~~', r'<del>\1</del>', t)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    t = re.sub(r'(?<![">])(https://[^\s<)]+)', r'<a href="\1" target="_blank" rel="noopener">\1</a>', t)
    for sym, cls, word in (('🟢', 'ok', 'erledigt'), ('🟡', 'part', 'teilweise'), ('🔴', 'open', 'offen')):
        t = t.replace(sym, f'<span class="st st-{cls}" title="{word}">{word}</span>')
    return t


def zellen(line):
    s = line.strip()
    if s.startswith('|'):
        s = s[1:]
    if s.endswith('|'):
        s = s[:-1]
    return [c.strip() for c in s.split('|')]


def md(text):
    lines = text.split('\n')
    out, i = [], 0
    para = []

    def flush():
        nonlocal para
        if para:
            out.append('<p>' + inline(' '.join(para)) + '</p>')
            para = []

    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if not s:
            flush(); i += 1; continue
        if s.startswith('```') or s.startswith('~~~'):
            flush(); j = i + 1; buf = []
            while j < len(lines) and not lines[j].strip().startswith(s[:3]):
                buf.append(lines[j]); j += 1
            out.append('<pre>' + html.escape('\n'.join(buf)) + '</pre>'); i = j + 1; continue
        m = re.match(r'^(#{1,4})\s+(.*)', s)
        if m:
            flush(); n = len(m.group(1)) + 1
            out.append(f'<h{n}>{inline(m.group(2))}</h{n}>'); i += 1; continue
        if re.match(r'^-{3,}$', s):
            flush(); out.append('<hr>'); i += 1; continue
        if s.startswith('|') and i + 1 < len(lines) and re.match(r'^\|?\s*:?-{2,}', lines[i + 1].strip()):
            flush(); head = zellen(s); i += 2; rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append(zellen(lines[i])); i += 1
            num = [all(re.fullmatch(r'[−\-+]?[\d.]+,\d\d( €)?|[−\-]?\d+', r[k].replace('*', '').strip() or '0') for r in rows if k < len(r)) for k in range(len(head))]
            h = '<div class="tw"><table><thead><tr>' + ''.join(f'<th class="{"n" if num[k] else ""}">{inline(c)}</th>' for k, c in enumerate(head)) + '</tr></thead><tbody>'
            for r in rows:
                h += '<tr>' + ''.join(f'<td class="{"n" if k < len(num) and num[k] else ""}">{inline(c)}</td>' for k, c in enumerate(r)) + '</tr>'
            out.append(h + '</tbody></table></div>'); continue
        if s.startswith('>'):
            flush(); buf = []
            while i < len(lines) and lines[i].strip().startswith('>'):
                buf.append(lines[i].strip()[1:].lstrip()); i += 1
            out.append('<blockquote>' + md('\n'.join(buf)) + '</blockquote>'); continue
        if re.match(r'^([-*]|\d+\.)\s+', s) and not ln.startswith('    '):
            flush(); ordered = bool(re.match(r'^\d+\.', s)); tag = 'ol' if ordered else 'ul'
            items = []
            while i < len(lines):
                cur = lines[i]
                if re.match(r'^([-*]|\d+\.)\s+', cur.strip()) and (len(cur) - len(cur.lstrip())) < 2:
                    items.append([re.sub(r'^([-*]|\d+\.)\s+', '', cur.strip())]); i += 1
                elif cur.startswith('  ') and items:
                    items[-1].append(cur[2:] if not cur.startswith('    ') else cur[2:]); i += 1
                elif not cur.strip() and i + 1 < len(lines) and lines[i + 1].startswith('  ') and items:
                    items[-1].append(''); i += 1
                else:
                    break
            h = f'<{tag}>'
            for it in items:
                first, rest = it[0], '\n'.join(it[1:]).strip('\n')
                h += '<li>' + inline(first) + (md(rest) if rest else '') + '</li>'
            out.append(h + f'</{tag}>'); continue
        para.append(s); i += 1
    flush()
    return '\n'.join(out)


# ---------------- Daten ----------------
z = json.load(open(os.path.join(W, 'zahlen.json'), encoding='utf-8'))
findings = json.load(open(os.path.join(W, 'findings.json'), encoding='utf-8'))

journal = []
with open(os.path.join(BASE, 'journal.csv'), encoding='utf-8') as fh:
    for r in csv.DictReader(fh, delimiter=';'):
        journal.append([int(r['buchung_id']), r['datum'], r['belegnr'], r['belegdatei'], r['konto'], r['kontobezeichnung'],
                        r['soll'], r['haben'], r['buchungstext'], r['regel_id'], r['begruendung'], r['status']])

# Mandantenschreiben: A1..A13 einzeln
ms = lies('mandantenschreiben.md')
abschnitte = {}
gruppe = ''
for block in re.split(r'\n(?=## |### )', ms):
    kopf = block.split('\n', 1)[0]
    if kopf.startswith('## '):
        gruppe = kopf[3:].strip()
    m = re.match(r'### (A\d+) · (.*)', kopf)
    if m:
        rumpf = block.split('\n', 1)[1] if '\n' in block else ''
        abschnitte[m.group(1)] = {'titel': m.group(2).strip(), 'gruppe': gruppe, 'html': md(rumpf.strip().rstrip('-').strip())}

for f in findings:
    nr = f['t'].split(' ')[0]
    f['nr'] = nr
    f['detail'] = abschnitte.get(nr, {}).get('html', '')
    f['gruppe'] = abschnitte.get(nr, {}).get('gruppe', '')

def tabellen(text):
    """Markdown-Tabellen als Liste {kopf, zeilen}; jede Zelle als {html, status}."""
    out, lines, i = [], text.split('\n'), 0
    while i < len(lines):
        if lines[i].strip().startswith('|') and i + 1 < len(lines) and re.match(r'^\|?\s*:?-{2,}', lines[i + 1].strip()):
            kopf = zellen(lines[i]); i += 2; rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append([{'html': inline(c), 'status': ('ok' if '🟢' in c else 'part' if '🟡' in c else 'open' if '🔴' in c else '')} for c in zellen(lines[i])])
                i += 1
            out.append({'kopf': kopf, 'zeilen': rows})
        else:
            i += 1
    return out


# Offene Fragen: Tabellen je Abschnitt
of = lies('offene-fragen.md')
fragen = {}
for block in re.split(r'\n(?=## )', of):
    kopf = block.split('\n', 1)[0]
    m = re.match(r'## ([NMLB]) – (.*)', kopf)
    if m:
        rumpf = block.split('\n', 1)[1]
        fragen[m.group(1)] = {'titel': m.group(2), 'html': md(rumpf), 'tabellen': tabellen(rumpf)}
    elif kopf.startswith('## Verlauf'):
        rumpf = block.split('\n', 1)[1]
        fragen['V'] = {'titel': 'Verlauf', 'html': md(rumpf), 'tabellen': tabellen(rumpf)}

docs = []
for datei, titel in [('mandantenschreiben.md', 'Mandantenschreiben'), ('kennzahlen.md', 'Kennzahlen'),
                     ('gewinn-und-verlust.md', 'Gewinn- und Verlustrechnung'), ('bilanz.md', 'Bilanz (Kür)'),
                     ('fibu-analyse.md', 'FIBU-Analyse'), ('regelwerk.md', 'Regelwerk'),
                     ('pruefung-rechnungsnummern.md', 'Prüfprotokoll Rechnungskopien'), ('offene-fragen.md', 'Offene Fragen'),
                     ('README.md', 'README / Vorgehen')]:
    docs.append({'datei': datei, 'titel': titel, 'html': md(lies(datei))})

daten = {'z': z, 'journal': journal, 'findings': findings, 'fragen': fragen, 'docs': docs}

tpl = open(os.path.join(W, 'dashboard_template.html'), encoding='utf-8').read()
js = json.dumps(daten, ensure_ascii=False).replace('</', '<\\/')
out = tpl.replace('/*DATA*/null', js)
with open(os.path.join(BASE, 'dashboard.html'), 'w', encoding='utf-8') as fh:
    fh.write(out)
print('dashboard.html', len(out) // 1024, 'KB,', len(journal), 'Journalzeilen,', len(findings), 'Befunde,', len(docs), 'Dokumente')

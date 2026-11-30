import json, sys, os
base = os.path.dirname(os.path.abspath(__file__))
z = json.load(open(os.path.join(base, 'zahlen.json'), encoding='utf-8'))
f = json.load(open(os.path.join(base, 'findings.json'), encoding='utf-8'))
z['findings'] = f
z['anzahl_auffaelligkeiten'] = int(sys.argv[1])
tpl = open(os.path.join(base, 'auswertung_template.html'), encoding='utf-8').read()
out = tpl.replace('/*DATA*/null', json.dumps(z, ensure_ascii=False))
open(os.path.join(base, '..', 'auswertung.html'), 'w', encoding='utf-8').write(out)
print('ok', len(out))

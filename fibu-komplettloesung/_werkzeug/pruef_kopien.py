# Vergleicht alle Belege mit gleicher Rechnungsnummer (gleicher Aussteller) feldweise und bytegenau.
# Aufruf: python3 -I pruef_kopien.py <Pfad zu Belege/>
import sys, os, glob, collections, difflib, re, json
import xml.etree.ElementTree as ET
base=sys.argv[1]
NS={'cbc':'urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2','cac':'urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2'}
def flat(e,path=''):
    out=[]
    tag=e.tag.split('}')[1]
    p=f"{path}/{tag}"
    attrs=''.join(f"[@{k}={v}]" for k,v in sorted(e.attrib.items()))
    txt=(e.text or '').strip()
    if txt: out.append((p+attrs,txt))
    cnt=collections.Counter()
    for c in e:
        out+=flat(c,p)
    return out
groups=collections.defaultdict(list)
for sub in ['AR_XRechnung','ER_XRechnung']:
    for f in sorted(glob.glob(os.path.join(base,sub,'*.xml'))):
        r=ET.parse(f).getroot()
        seller=r.find('cac:AccountingSupplierParty/cac:Party/cac:PartyLegalEntity/cbc:RegistrationName',NS).text
        groups[(sub[:2],seller,r.find('cbc:ID',NS).text)].append((f,flat(r),open(f,'rb').read()))
difffields=collections.Counter(); bytes_same_except=collections.Counter(); res=[]
for k,v in groups.items():
    if len(v)<2: continue
    ref=v[0][1]
    fields=set()
    for f,fl,raw in v[1:]:
        if len(fl)!=len(ref): fields.add('STRUKTUR-UNTERSCHIED')
        for (p1,t1),(p2,t2) in zip(ref,fl):
            if p1!=p2: fields.add('PFAD:'+p1+'|'+p2)
            elif t1!=t2: fields.add(p1)
    for x in fields: difffields[x]+=1
    res.append((k,sorted(fields)))
print('Gruppen:',len(res))
print('Felder, die sich innerhalb einer Gruppe unterscheiden (Anzahl Gruppen):')
for x,c in difffields.most_common(): print(f'  {c:3} {x}')
# raw byte diff: replace dates then compare
same=0
for k,v in groups.items():
    if len(v)<2: continue
    norm=[re.sub(rb'\d{4}-\d{2}-\d{2}',b'DATE',raw) for _,_,raw in v]
    if len(set(norm))==1: same+=1
    else: print('roh unterschiedlich trotz Datums-Normalisierung:',k)
print('Gruppen bytegleich bis auf Datumsangaben:',same)

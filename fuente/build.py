"""Une la plantilla, los textos y los datos en docs/index.html. Uso: python3 fuente/build.py"""
import json,re,html
from pathlib import Path
R=Path(__file__).resolve().parent.parent
E={e['id']:e for e in json.load(open(R/'datos/kulturklik.json'))}
def t(s):return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s or ''))).strip().lstrip('¿') if s and '¿¿' in s else re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s or ''))).strip()
F=json.load(open(R/'datos/fotos.json'))
P={'48':'BI','20':'GI','1':'AR','31':'NA','-3':'IP'}
def cut(s,n=300):
    if len(s)<=n:return s
    s=s[:n];return s[:s.rfind(' ')]+'…'
def url(u):return u if u and re.match(r'https?://',u) else None
out=[]
for l in open(R/'fuente/t.psv'):
    f=l.rstrip('\n').split('|');assert len(f)==11,(len(f),l)
    e=E[f[0]];p=e.get('priceEs') or ''
    low=p.lower();free=bool(re.search('grat|libre',low))
    n=[float(x.replace(',','.')) for x in re.findall(r'\d+(?:[.,]\d+)?',p)]
    a=f[4].split('-') if f[4] else None
    if f[0]=='2026111705025386':L=['EU','ES']
    elif f[0]=='2026091705005953':L=['EU','ES']
    else:L=[e['language']] if e.get('language') in('ES','EU','EN') else []
    h=e.get('openingHoursEs') or ''
    if not re.search(r'\d',h) or len(h)>28:h=''
    h=h.replace('12:00:00','12:00')
    d=dict(id=f[0],c=f[2],fam=int(f[3]),a=[int(a[0]),int(a[1]) if a[1] else 99] if a else None,
      t=dict(es=f[5],eu=f[6],fr=f[7]),d=dict(es=f[8],eu=f[9],fr=f[10]),
      s=e['startDate'][:10],e=e['endDate'][:10],h=h,p=P[e['provinceNoraCode']],
      m=e['municipalityEs'].replace('\\',"'"),me=e['municipalityEu'].replace('\\',"'"),
      v=t(e.get('establishmentEs') or e.get('placeEs')),ve=t(e.get('establishmentEu') or e.get('placeEu')),
      free=int(free),min=0 if free else (min(n) if n else None),pr='' if free or not n else re.sub(r'(\s*\(|\. Con).*','',p).replace('€/','€ / '),
      ins=int(bool(re.search('inscri|invita|reserva',low))),L=L,
      sn=e.get('sourceNameEs'),su=url(e.get('sourceUrlEs')),sue=url(e.get('sourceUrlEu')),b=url(e.get('purchaseUrlEs')),
      pa=F[f[0]]['a'],pu=F[f[0]]['u'],la=round(float(e['municipalityLatitude']),3),lo=round(float(e['municipalityLongitude']),3),
      u=(e.get('publicationDate')or'')[:10],oe=cut(t(e.get('descriptionEs'))),ou=cut(t(e.get('descriptionEu'))))
    out.append(d)
    print(d['s'],d['e'],d['p'],d['m'],d['h'],'|',d['min'],d['pr'],d['ins'],d['L'],d['sn'],d['su'])
js=json.dumps(out,ensure_ascii=False,separators=(',',':')).replace('},{"id"','},\n{"id"').replace('<','\\u003c').replace('\u2028',' ')
src=open(R/'fuente/page.html').read()
W={}
for e in E.values():
    if e.get('municipalityLatitude') and e.get('municipalityEs') and e['provinceNoraCode'] in P:
        m=e['municipalityEs'].replace('\\',"'");W[m]=[P[e['provinceNoraCode']],m,(e['municipalityEu'] or m).replace('\\',"'"),round(float(e['municipalityLatitude']),3),round(float(e['municipalityLongitude']),3)]
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
src=src.replace('/*TOWNS*/',J(sorted(W.values()))).replace('/*HERO*/',J(dict(pa=F['hero']['a'],pu=F['hero']['u'])))
open(R/'docs/index.html','w').write(src.replace('/*DATA*/',js));print(len(out),len(js))

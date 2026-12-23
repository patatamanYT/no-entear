"""¿Qué cambios hacía Nunes al ir ganando? Uso: python3 -I cambios_ganando.py carpeta_con_ids.csv_y_mt/ [salida.csv]
Línea = puesto habitual según FotMob (1 defensa, 2 medio, 3 ataque). Compara con los rivales cuando ellos iban ganando."""
import re, json, sys, csv, collections
D=sys.argv[1]; L={0:'portero',1:'defensa',2:'medio',3:'ataque'}; TEAM={'lduquito':r'LDU|Liga de Quito|Liga Deportiva','ucatolica':r'Cat[oó]lica'}
def P(f): return json.loads(re.search(r'__NEXT_DATA__"[^>]*>(.*?)</script>',open(f).read(),re.S).group(1))['props']['pageProps']
R=[]; malos=[]
for g in csv.DictReader(open(D+'/ids.csv')):
    try: c=P(f"{D}/mt/{g['id']}.html")['content']; l=c['lineup']; H,A=l['homeTeam'],l['awayTeam']
    except Exception as e: malos.append((g['id'],repr(e)[:50])); continue
    pat='LDU|Liga de Quito' if g['club']=='lduquito' else 'Universidad Cat'
    # U. Católica también existe en Ecuador: con LDU se busca LDU
    loc=bool(re.search(pat,H['name'])); vis=bool(re.search(pat,A['name']))
    if loc==vis: malos.append((g['id'],H['name'],A['name'])); continue
    pos={str(p['id']):p.get('usualPlayingPositionId') for t in (H,A) for p in t['starters']+t['subs']}
    m=[0,0]; 
    for e in c['matchFacts']['events']['events']:
        if e['type']=='Goal' and e.get('newScore') and not e.get('isPenaltyShootoutEvent'): m=e['newScore']
        if e['type']=='Substitution':
            s=e['swap']; dif=(m[0]-m[1])*(1 if e['isHome'] else -1)
            R.append(dict(club=g['club'],fecha=g['fecha'],id=g['id'],rival=(A if loc else H)['name'],quien='Nunes' if e['isHome']==loc else 'rival',min=e['time'],dif=dif,marcador=f'{m[0]}-{m[1]}',entra=s[0]['name'],le=pos.get(str(s[0]['id'])),sale=s[1]['name'],ls=pos.get(str(s[1]['id'])),lesion=e.get('injuredPlayerOut')))
print('partidos con problema',malos); print('cambios',len(R),'partidos',len({r['id'] for r in R}))
for d,n in ((1,'ganando por 1'),(None,'ganando')):
  for desde in (70,80):
    for q in ('Nunes','rival'):
        x=[r for r in R if r['quien']==q and r['min']>=desde and (r['dif']==1 if d else r['dif']>0) and r['le'] is not None and r['ls'] is not None]
        k=collections.Counter('mas ofensivo' if r['le']>r['ls'] else 'mas defensivo' if r['le']<r['ls'] else 'igual' for r in x); e=collections.Counter(L[r['le']] for r in x); N=len(x) or 1
        print(n,f'{desde}+',q,'partidos',len({r['id'] for r in x}),'cambios',len(x),{a:f'{b} ({100*b//N}%)' for a,b in k.items()},'entran',dict(e))
print('\nNunes ganando por 1, 70+, entra atacante:')
for r in R:
    if r['quien']=='Nunes' and r['dif']==1 and r['min']>=70 and r['le']==3: print(r['fecha'],r['club'],r['rival'],r['marcador'],f"{r['min']}'",r['entra'],'por',r['sale'],L.get(r['ls']),'LESION' if r['lesion'] else '')
if len(sys.argv)>2:
    w=csv.DictWriter(open(sys.argv[2],'w'),R[0].keys()); w.writeheader(); w.writerows(R)

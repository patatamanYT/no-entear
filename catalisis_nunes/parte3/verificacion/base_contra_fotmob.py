import csv,glob,re,json,unicodedata
n=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()
K={'pases_clave':'Chances created','centros_precisos':'Successful crosses','regates_exitosos':'Dribbles','toques_area_rival':'Touches in opposition box','intercepciones':'Interceptions','recuperaciones':'Recoveries','entradas':'Tackles','duelos_ganados':'Duels won'}
B={n(r['jugador']):r for r in csv.DictReader(open('/home/user/no-entear/catalisis_nunes/datos/jugadores_apertura2026.csv',encoding='utf-8-sig'))}
ok=dif=0; F={}
for f in glob.glob('p*.html'):
    m=re.search(r'__NEXT_DATA__"[^>]*>(.*?)</script>',open(f).read(),re.S)
    d=json.loads(m.group(1))['props']['pageProps']; d=d.get('data',d); ml=d.get('mainLeague') or {}
    r=B.get(n(d['name'])); s={i['title']:i for g in ((d.get('firstSeasonStats') or {}).get('statsSection') or {}).get('items',[]) for i in g['items']}
    mn=[x['value'] for x in ml.get('stats',[]) if x['title']=='Minutes played']
    if 'Liga MX' not in str(ml.get('leagueName')) or '2026/2027' not in str(ml.get('season')) or not mn: print('OTRA LIGA/TEMP',d['name'],ml.get('leagueName'),ml.get('season')); continue
    F[d['name']]=(mn[0],{c:float(s[t]['statValue']) for c,t in K.items() if t in s},float(r['minutos']))
    if abs(mn[0]-float(r['minutos']))>1: print('MIN',d['name'],r['minutos'],mn[0])
    for c,t in K.items():
        a=r[c]; b=s.get(t,{}).get('statValue')
        if a in('',None) or b is None: print('falta',d['name'],c,'csv',a,'fotmob',b); continue
        if abs(float(a)-float(b))<.6: ok+=1
        else: dif+=1; print('DIF',d['name'],c,'csv',a,'fotmob',b)
print('jugadores',len(F),'datos iguales',ok,'distintos',dif)
# percentiles rehechos solo con FotMob
def pc(v,c):
    x=[q[1][c]/q[0]*90 for q in F.values() if c in q[1]]; return round(100*(sum(a<v-1e-9 for a in x)+.5*sum(abs(a-v)<1e-9 for a in x))/len(x))
for k in ('Jesús Garza','Mauro Laínez','Francisco Nevárez','Anderson Duarte'):
    q=F.get(k); print(k, [pc(q[1][c]/q[0]*90,c) for c in K] if q else 'no')

import sys; sys.path.insert(0,'.')
from lee import P
import pandas as pd,csv
I=pd.read_csv('ids.csv',dtype=str); PJ=[];EQ=[]
def v(q,k,i=0):
    s=q.get(k); 
    if s is None: return 0
    return s[i] if isinstance(s,tuple) else s
sin=[]
for club,f,i in I.values:
    try: c=P(f'mt/{i}.html'); g=c['general']; c=c['content']; ps=c['playerStats']; assert ps
    except Exception as e: sin.append((club,f,str(e)[:40])); continue
    T={g['homeTeam']['id']:g['homeTeam']['name'],g['awayTeam']['id']:g['awayTeam']['name']}
    lu=c['lineup']; pos={}
    for t in ('homeTeam','awayTeam'):
        for p in lu[t]['starters']: pos[p['id']]=(p.get('positionId'),lu[t].get('formation'),lu[t]['id'])
    st={}
    for b in c['stats']['Periods']['All']['stats']:
        for s in b['stats']: st.setdefault(s['key'],s['stats'])
    mio='LDU' if club=='lduquito' else 'Universidad Cat'
    for k,p in ps.items():
        q={x:(y['stat']['value'],y['stat']['total']) if 'total' in y['stat'] else y['stat'].get('value') for s in p['stats'] for x,y in s['stats'].items()}
        if not v(q,'Minutes played'): continue
        nun=p['teamName'].startswith(mio); po,fo,_=pos.get(p['id'],(None,None,None))
        PJ.append(dict(club=club,f=f,nunes=nun,equipo=p['teamName'],jug=p['name'],gk=p['isGoalkeeper'],pos=po,form=fo,min=v(q,'Minutes played'),pas=v(q,'Accurate passes',1),pasb=v(q,'Accurate passes'),lar=v(q,'Accurate long balls',1),larb=v(q,'Accurate long balls'),ult=v(q,'Passes into final third'),toq=v(q,'Touches')))
    for n,(t,nm) in enumerate(((g['homeTeam']['id'],g['homeTeam']['name']),(g['awayTeam']['id'],g['awayTeam']['name']))):
        EQ.append(dict(club=club,f=f,nunes=nm.startswith(mio),own=(st.get('own_half_passes') or [None]*2)[n],opp=(st.get('opposition_half_passes') or [None]*2)[n],pos=(st.get('BallPossesion') or [None]*2)[n]))
D=pd.DataFrame(PJ);E=pd.DataFrame(EQ); D.to_csv('jug.csv',index=False);E.to_csv('eq.csv',index=False); print('sin datos',len(sin),sin[:4])
print(D.groupby(['club','nunes']).f.nunique())
G=D[D.gk]; x=G.groupby(['club','nunes'])[['pas','lar','larb']].sum(); x['%largo']=100*x.lar/x.pas; x['%largo bien']=100*x.larb/x.lar; x['por partido']=x.pas/G.groupby(['club','nunes']).f.nunique(); print(x.round(1))
t=D.groupby(['club','nunes'])[['pas','lar']].sum(); t['%largo']=100*t.lar/t.pas; print(t.round(1))
print(E.groupby(['club','nunes'])[['own','opp','pos']].mean().round(1))

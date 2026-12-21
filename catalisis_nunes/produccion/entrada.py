ecu=False
import json,re,datetime as dt,zoneinfo,collections
dates=['2019-11-05','2020-09-11','2021-07-04','2025-05-25','2026-07-16']
def matches(y):
 if str(y)=='2025' and ecu:y='ecu'
 s=open('/tmp/sal'+str(y)).read()
 return json.JSONDecoder().raw_decode(s.split('"allMatches":',1)[1])[0]
def table(cut):
 y=int(cut[:4]); tz=zoneinfo.ZoneInfo('America/'+('Sao_Paulo' if y<2024 else 'Santiago' if y in (2024,2025) and not ecu else 'Guayaquil'))
 res=collections.defaultdict(lambda:[0]*6);played=[]
 for m in matches(y):
  z=m['status'];day=dt.datetime.fromisoformat(z['utcTime'].replace('Z','+00:00')).astimezone(tz).date().isoformat()
  if day>cut or not z.get('scoreStr'):continue
  a,b=map(int,z['scoreStr'].split(' - '));h,v=m['home']['name'],m['away']['name']
  if day>=str(dt.date.fromisoformat(cut)-dt.timedelta(days=2)):played.append((day,h,v))
  for n,g,f in ((h,a,b),(v,b,a)):
   r=res[n];r[0]+=3*(g>f)+(g==f);r[1]+=g>f;r[2]+=g-f;r[3]+=g;r[4]+=1;r[5]+=f
 return sorted(res.items(),key=lambda p:p[1][:4] if y<2024 else [p[1][i] for i in [0,2,3,1]],reverse=True),played
if __name__=='__main__':
 for d in dates:
  print(d,len(matches(d[:4])));res,p=table(d);print(p);print(' '.join(f'{i+1}.{n}:{r[0]}({r[4]})' for i,(n,r) in enumerate(res)))

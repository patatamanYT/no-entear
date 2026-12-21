ecu=False
import json,re,datetime as dt,zoneinfo,collections
dates=['2019-11-05','2020-09-11','2021-07-04','2025-05-25','2026-07-16']
def matches(y):
 if str(y)=='2025' and ecu:y='ecu'
 with open('referencias/fechas/'+str(y)+'.json',encoding='utf8') as archivo: return json.load(archivo)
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

for club,day,ecu,esperado in [('Athletico Paranaense','2018-06-27',False,19),('Athletico Paranaense',dates[0],False,6),('Corinthians',dates[1],False,13),('Grêmio',dates[2],False,20),('Ceará','2021-08-30',False,8),('Botafogo','2023-11-16',False,2),('Universidad Católica','2024-03-22',False,12),('Universidad Católica',dates[3],False,8),('LDU de Quito','2025-06-06',True,4),('LDU de Quito',dates[4],True,6)]:
 pos=[n for n,_ in table(day)[0]].index(club)+1
 print(day,club,pos)
 assert pos==esperado

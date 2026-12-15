# Wikimedia Commons (official API, freely licensed images only) + OSRM public demo router.
import json,os,urllib.request,urllib.parse,io,time
from PIL import Image
Q=json.load(open('tools/media/q.json'));os.makedirs('media/cand',exist_ok=True)
UA={'User-Agent':'PanoniaGamesMediaBot/1.0 (https://panonia-games.com)'}
def get(u,j=False):
    r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
    return json.loads(r) if j else r
def ii_bad(pg):
    ii=pg['imageinfo'][0];return not ii.get('mime','image/jpeg').startswith('image/jpeg') and not ii.get('thumburl','').endswith('.jpg')
meta=json.load(open('media/meta.json')) if os.path.exists('media/meta.json') else {}
for key,qs in Q['photos'].items():
    n=0
    for q in qs:
        p={'action':'query','format':'json','prop':'imageinfo','iiprop':'url|extmetadata|size|mime','iiurlwidth':1400}
        if q.startswith('Category:'): p.update({'generator':'categorymembers','gcmtitle':q,'gcmtype':'file','gcmlimit':40})
        else: p.update({'generator':'search','gsrnamespace':6,'gsrlimit':12,'gsrsearch':q})
        try: r=get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p),True)
        except Exception as e: print('api',key,e);time.sleep(3);continue
        print(key,q,len((r.get('query') or {}).get('pages',{})))
        pages=sorted((r.get('query') or {}).get('pages',{}).values(),key=lambda x:x.get('index',99))
        for pg in pages:
            if n>=6:break
            if not pg.get('imageinfo'):continue
            if ii_bad(pg):continue
            ii=pg['imageinfo'][0];em=ii.get('extmetadata',{})
            lic=em.get('LicenseShortName',{}).get('value','')
            if not any(x in lic for x in ['CC BY','CC0','Public domain','PD']) or 'NC' in lic or 'ND' in lic:continue
            if ii.get('width',0)<1600 or ii.get('width',0)<ii.get('height',0):continue
            try:
                im=Image.open(io.BytesIO(get(ii['thumburl']))).convert('RGB');im.thumbnail((1100,1100))
                im.save(f'media/cand/{key}_{n}.jpg',quality=84)
                meta[f'{key}_{n}']={'title':pg['title'],'by':em.get('Artist',{}).get('value',''),'lic':lic,'link':ii.get('descriptionurl')};n+=1
            except Exception as e: print('img',e)
            time.sleep(.4)
    print(key,n)
json.dump(meta,open('media/meta.json','w'),ensure_ascii=False,indent=1)
R={}
for k,w in Q['routes'].items():
    u='https://router.project-osrm.org/route/v1/driving/'+';'.join(f'{a},{b}' for a,b in w)+'?overview=full&geometries=geojson'
    try:
        j=get(u,True);rt=j['routes'][0];R[k]={'km':round(rt['distance']/1000,1),'h':round(rt['duration']/3600,2),'p':rt['geometry']['coordinates']};print(k,R[k]['km'])
    except Exception as e: print('osrm',k,e)
    time.sleep(1.2)
if R: json.dump(R,open('media/routes.json','w'))

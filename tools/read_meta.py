import os,time,jwt,requests,json
KEY_ID=os.environ["ASC_KEY_ID"];ISS=os.environ["ASC_ISSUER_ID"];PEM=open(os.environ["KEY_PATH"]).read()
API="https://api.appstoreconnect.apple.com"
def tok():
    n=int(time.time());return jwt.encode({"iss":ISS,"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":KEY_ID,"typ":"JWT"})
def g(p,**pa):
    r=requests.get(API+p,params=pa,headers={"Authorization":"Bearer "+tok()});r.raise_for_status();return r.json()
out={}
for name,aid in [("DA","6841949359"),("DS","6845047880")]:
    o={}
    infos=g(f"/v1/apps/{aid}/appInfos")["data"]
    o["appInfos"]=[]
    for i in infos:
        locs=g(f"/v1/appInfos/{i['id']}/appInfoLocalizations",limit=50)["data"]
        o["appInfos"].append({"state":i["attributes"].get("appStoreState") or i["attributes"].get("state"),"locs":{l["attributes"]["locale"]:{"name":l["attributes"].get("name"),"subtitle":l["attributes"].get("subtitle")} for l in locs}})
    vs=g(f"/v1/apps/{aid}/appStoreVersions",limit=5)["data"]
    o["versions"]=[]
    for v in vs:
        locs=g(f"/v1/appStoreVersions/{v['id']}/appStoreVersionLocalizations",limit=50)["data"]
        o["versions"].append({"v":v["attributes"]["versionString"],"state":v["attributes"]["appStoreState"],"locs":{l["attributes"]["locale"]:{"keywords":l["attributes"].get("keywords"),"promo":l["attributes"].get("promotionalText")} for l in locs}})
    out[name]=o
json.dump(out,open("meta.json","w"),ensure_ascii=False,indent=1)
print("ok")

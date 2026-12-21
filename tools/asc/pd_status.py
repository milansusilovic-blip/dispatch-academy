import os,time,jwt,requests
APP_ID="6845047880";KEY_ID=os.environ["ASC_KEY_ID"];ISS=os.environ["ASC_ISSUER_ID"];PEM=open(os.environ["KEY_PATH"]).read()
def tok():
    n=int(time.time());return jwt.encode({"iss":ISS,"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":KEY_ID,"typ":"JWT"})
def g(p,params=None):
    r=requests.get(p if p.startswith("http") else "https://api.appstoreconnect.apple.com"+p,params=params,headers={"Authorization":"Bearer "+tok()});return r.json()
out=[]
for v in g(f"/v1/apps/{APP_ID}/appStoreVersions",{"limit":3})["data"]:
    out.append(f"version {v['attributes']['versionString']} {v['attributes']['appStoreState']}")
for b in g("/v1/builds",{"filter[app]":APP_ID,"limit":5,"sort":"-uploadedDate"}).get("data",[]):
    out.append(f"build {b['attributes']['version']} {b['attributes'].get('processingState')} {b['attributes'].get('uploadedDate')}")
nxt=f"/v1/apps/{APP_ID}/inAppPurchasesV2";params={"limit":200}
while nxt:
    d=g(nxt,params);params=None
    for x in d.get("data",[]):out.append(f"iap {x['attributes']['productId']} {x['attributes']['state']}")
    nxt=d.get("links",{}).get("next")
for _app,_nm in [("6841949359","DA"),("6845047880","PD")]:
    for v in g(f"/v1/apps/{_app}/appStoreVersions",{"limit":3})["data"]:
        out.append(f"{_nm} version {v['attributes']['versionString']} {v['attributes'].get('appStoreState')}")
open("status.txt","w").write("\n".join(out)+"\n");print("\n".join(out))

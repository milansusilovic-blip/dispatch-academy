"""Read-only status report for Panonia Dropshipping in App Store Connect (no changes)."""
import os, time, jwt, requests
from collections import Counter
KEY_ID=os.environ["ASC_KEY_ID"]; ISS=os.environ["ASC_ISSUER_ID"]; PEM=open(os.environ["KEY_PATH"]).read()
API="https://api.appstoreconnect.apple.com"; APP="6845047880"
def tok():
    n=int(time.time()); return jwt.encode({"iss":ISS,"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":KEY_ID,"typ":"JWT"})
def get(path,**p):
    r=requests.get(API+path,params=p,headers={"Authorization":"Bearer "+tok()})
    if not r.ok: print("ERRGET",path,r.status_code,r.text[:300]); return {}
    return r.json()
a=get(f"/v1/apps/{APP}").get("data",{}).get("attributes",{})
print("APP",a.get("name"),a.get("bundleId"))
for x in get(f"/v1/apps/{APP}/appStoreVersions",limit=10).get("data",[]):
    t=x["attributes"]; print("STVERSION",t["versionString"],t.get("platform"),t["appStoreState"],t.get("appVersionState"),t.get("createdDate"))
for x in get("/v1/reviewSubmissions",**{"filter[app]":APP,"limit":10}).get("data",[]):
    t=x["attributes"]; print("STSUBMISSION",x["id"],t.get("state"),t.get("submittedDate"),t.get("platform"))
iaps=get(f"/v1/apps/{APP}/inAppPurchasesV2",limit=200).get("data",[])
print("STIAPCOUNT",len(iaps),dict(Counter(i["attributes"]["state"] for i in iaps)))
for i in sorted(iaps,key=lambda i:(i["attributes"]["state"],i["attributes"]["productId"])):
    t=i["attributes"]; print("STIAP",t["productId"],t["state"],t.get("inAppPurchaseType"))

import os,time,jwt,requests
APP_ID="6845047880";KEY_ID=os.environ["ASC_KEY_ID"];ISS=os.environ["ASC_ISSUER_ID"];PEM=open(os.environ["KEY_PATH"]).read()
def tok():
    n=int(time.time());return jwt.encode({"iss":ISS,"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":KEY_ID,"typ":"JWT"})
def g(p,params=None):
    r=requests.get("https://api.appstoreconnect.apple.com"+p,params=params,headers={"Authorization":"Bearer "+tok()});return r.json()
out=[]
for v in g(f"/v1/apps/{APP_ID}/appStoreVersions",{"limit":4})["data"]:
    out.append(f"version {v['attributes']['versionString']} {v['attributes']['appStoreState']}")
for iid in ["6846195600","6846196361"]:
    d=g(f"/v2/inAppPurchases/{iid}");out.append(f"iap {d['data']['attributes'].get('productId')} {d['data']['attributes'].get('state')}")
    for l in g(f"/v2/inAppPurchases/{iid}/inAppPurchaseLocalizations").get("data",[]):
        out.append(f"   {l['attributes']['locale']}: {l['attributes']['name']} | {l['attributes'].get('state')}")
open("status.txt","w").write("\n".join(out)+"\n");print("\n".join(out))

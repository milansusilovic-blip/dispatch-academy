import os,time,jwt,requests
KEY_ID=os.environ["ASC_KEY_ID"];ISS=os.environ["ASC_ISSUER_ID"];PEM=open(os.environ["KEY_PATH"]).read()
API="https://api.appstoreconnect.apple.com";OUT=[]
def tok():
    n=int(time.time());return jwt.encode({"iss":ISS,"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":KEY_ID,"typ":"JWT"})
def g(p,**pa): return requests.get(API+p,params=pa,headers={"Authorization":"Bearer "+tok()}).json()
for name,aid in [("DA","6841949359"),("DS","6845047880")]:
    for v in g(f"/v1/apps/{aid}/appStoreVersions",limit=2)["data"]: OUT.append(f"{name} {v['attributes']['versionString']} {v['attributes']['appStoreState']}")
d=g("/v1/apps/6841949359/inAppPurchasesV2",limit=200)["data"]
for i in d:
    if i["attributes"]["productId"] in("da_ca","da_mx","da_oo5","da_co","da_ded"): OUT.append(i["attributes"]["productId"]+" "+i["attributes"]["state"])
open("meta.json","w").write("\n".join(OUT))

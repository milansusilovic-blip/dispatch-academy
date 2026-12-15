import os, time, jwt, requests
KEY_ID=os.environ["ASC_KEY_ID"]; ISS=os.environ["ASC_ISSUER_ID"]; PEM=open(os.environ["KEY_PATH"]).read()
API="https://api.appstoreconnect.apple.com"
def tok():
    n=int(time.time()); return jwt.encode({"iss":ISS,"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":KEY_ID,"typ":"JWT"})
def get(p,params=None):
    r=requests.get(p if p.startswith("http") else API+p,params=params,headers={"Authorization":"Bearer "+tok()}); return r.json() if r.ok else {}
d=get("/v1/apps/6845047880/inAppPurchasesV2",{"limit":200})
for i in sorted(d.get("data",[]),key=lambda x:x["attributes"]["productId"]):
    a=i["attributes"]; price="?"
    s=get(f"/v2/inAppPurchases/{i['id']}/iapPriceSchedule")
    if s.get("data"):
        mp=get(f"/v1/inAppPurchasePriceSchedules/{s['data']['id']}/manualPrices",{"include":"inAppPurchasePricePoint,territory","filter[territory]":"USA"})
        for inc in mp.get("included",[]):
            if inc["type"]=="inAppPurchasePricePoints": price=inc["attributes"].get("customerPrice")
    print(f'{a["productId"]}|{a["inAppPurchaseType"]}|{a["state"]}|{a["name"]}|{price}')
b=get("/v1/builds",{"filter[app]":"6845047880","sort":"-uploadedDate","limit":3,"include":"preReleaseVersion"})
vers={x["id"]:x["attributes"]["version"] for x in b.get("included",[])}
for x in b.get("data",[]):
    print("build",x["attributes"]["version"],vers.get(x["relationships"]["preReleaseVersion"]["data"]["id"]),x["attributes"]["processingState"])

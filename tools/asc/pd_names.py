import os, time, jwt, requests
KEY_ID=os.environ["ASC_KEY_ID"]; ISS=os.environ["ASC_ISSUER_ID"]; PEM=open(os.environ["KEY_PATH"]).read()
API="https://api.appstoreconnect.apple.com"
def tok():
    n=int(time.time()); return jwt.encode({"iss":ISS,"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":KEY_ID,"typ":"JWT"})
def call(m,p,b=None,params=None):
    r=requests.request(m,API+p,json=b,params=params,headers={"Authorization":"Bearer "+tok(),"Content-Type":"application/json"})
    print(m,p,r.status_code); 
    if r.status_code>=300: print(r.text[:1500])
    return r.json() if r.text else {}
for iid,name in [("6846195600","pd_level5"),("6846196361","pd_bundle")]:
    d=call("GET",f"/v2/inAppPurchases/{iid}")["data"]["attributes"]; print(name,d.get("state"),d.get("name"))
    for l in call("GET",f"/v2/inAppPurchases/{iid}/inAppPurchaseLocalizations")["data"]:
        print("  loc",l["id"],l["attributes"])
    call("POST","/v1/inAppPurchaseSubmissions",{"data":{"type":"inAppPurchaseSubmissions","relationships":{"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":iid}}}}})
    for l in call("GET",f"/v2/inAppPurchases/{iid}/inAppPurchaseLocalizations")["data"]:
        print("  after",l["attributes"].get("name"),l["attributes"].get("state"))

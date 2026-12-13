"""Replace failed IAP review screenshots with 1290x2796 versions. Does NOT submit anything."""
import os, time, jwt, requests, hashlib
APP_ID="6841949359"; KEY_ID=os.environ["ASC_KEY_ID"]; ISS=os.environ["ASC_ISSUER_ID"]; PEM=open(os.environ["KEY_PATH"]).read()
API="https://api.appstoreconnect.apple.com"; OUT=[]; HERE=os.path.dirname(os.path.abspath(__file__))
def log(*a):
    s=" ".join(str(x) for x in a); print(s,flush=True); OUT.append(s)
def save(): open("status.txt","w").write("\n".join(OUT)+"\n")
def tok():
    n=int(time.time()); return jwt.encode({"iss":ISS,"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":KEY_ID,"typ":"JWT"})
def call(m,p,body=None,params=None):
    r=requests.request(m,p if p.startswith("http") else API+p,json=body,params=params,headers={"Authorization":"Bearer "+tok(),"Content-Type":"application/json"})
    try: j=r.json() if r.text else {}
    except Exception: j={}
    return r.status_code,j
_,d=call("GET",f"/v1/apps/{APP_ID}/inAppPurchasesV2",params={"limit":200})
iaps=[i for i in d["data"] if i["attributes"]["productId"].startswith("da_")]
for i in iaps:
    iid=i["id"]; pid=i["attributes"]["productId"]
    _,sc=call("GET",f"/v2/inAppPurchases/{iid}/appStoreReviewScreenshot")
    if sc.get("data"):
        st=(sc["data"]["attributes"].get("assetDeliveryState") or {}).get("state")
        if st=="COMPLETE": log(pid,"shot already OK"); continue
        s,_=call("DELETE",f"/v1/inAppPurchaseAppStoreReviewScreenshots/{sc['data']['id']}"); log(pid,"removed failed shot",s)
    shot=open(os.path.join(HERE,"shots2",pid+".png"),"rb").read()
    s,r=call("POST","/v1/inAppPurchaseAppStoreReviewScreenshots",{"data":{"type":"inAppPurchaseAppStoreReviewScreenshots",
        "attributes":{"fileName":pid+".png","fileSize":len(shot)},
        "relationships":{"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":iid}}}}})
    if s>=300: log(pid,"create failed",s,str(r)[:300]); continue
    sid=r["data"]["id"]
    for op in r["data"]["attributes"]["uploadOperations"]:
        requests.request(op["method"],op["url"],data=shot[op["offset"]:op["offset"]+op["length"]],
            headers={h["name"]:h["value"] for h in op["requestHeaders"]}).raise_for_status()
    s,_=call("PATCH",f"/v1/inAppPurchaseAppStoreReviewScreenshots/{sid}",{"data":{"type":"inAppPurchaseAppStoreReviewScreenshots",
        "id":sid,"attributes":{"uploaded":True,"sourceFileChecksum":hashlib.md5(shot).hexdigest()}}})
    log(pid,"uploaded new shot",s)
save()
for rnd in range(8):
    time.sleep(60); left=0; OUT.append(f"--- check {rnd}")
    for i in iaps:
        iid=i["id"]; pid=i["attributes"]["productId"]
        _,x=call("GET",f"/v2/inAppPurchases/{iid}"); state=x["data"]["attributes"].get("state")
        _,sc=call("GET",f"/v2/inAppPurchases/{iid}/appStoreReviewScreenshot")
        a=(sc.get("data") or {}).get("attributes",{}).get("assetDeliveryState") or {}
        log(pid,state,"| shot",a.get("state"),a.get("errors") or "")
        if state!="READY_TO_SUBMIT": left+=1
    save()
    if not left: break
log("DONE (nothing submitted)"); save()

import os,time,jwt,requests,json,hashlib
KEY_ID=os.environ["ASC_KEY_ID"];ISS=os.environ["ASC_ISSUER_ID"];PEM=open(os.environ["KEY_PATH"]).read()
API="https://api.appstoreconnect.apple.com";OUT=[];HERE=os.path.dirname(os.path.abspath(__file__))
def log(*a): s=" ".join(str(x) for x in a);print(s,flush=True);OUT.append(s)
def tok():
    n=int(time.time());return jwt.encode({"iss":ISS,"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":KEY_ID,"typ":"JWT"})
def c(m,p,body=None,**pa):
    r=requests.request(m,API+p,json=body,params=pa,headers={"Authorization":"Bearer "+tok(),"Content-Type":"application/json"});return r.status_code,(r.json() if r.text else {})
APP="6841949359"
_,d=c("GET",f"/v1/apps/{APP}/inAppPurchasesV2",limit=200)
iaps={i["attributes"]["productId"]:i["id"] for i in d["data"]}
for pid in ["da_ca","da_mx","da_oo5","da_co","da_ded"]:
    iid=iaps[pid]
    s,rs=c("GET",f"/v2/inAppPurchases/{iid}/appStoreReviewScreenshot")
    if rs.get("data"): log(pid,"delete old",c("DELETE",f"/v1/inAppPurchaseAppStoreReviewScreenshots/{rs['data']['id']}")[0])
    shot=open(os.path.join(HERE,"shots",pid+".png"),"rb").read()
    s,d=c("POST","/v1/inAppPurchaseAppStoreReviewScreenshots",{"data":{"type":"inAppPurchaseAppStoreReviewScreenshots","attributes":{"fileName":pid+".png","fileSize":len(shot)},"relationships":{"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":iid}}}}})
    if s!=201: log(pid,"create",s,json.dumps(d)[:400]);continue
    sid=d["data"]["id"]
    for op in d["data"]["attributes"]["uploadOperations"]:
        requests.request(op["method"],op["url"],data=shot[op["offset"]:op["offset"]+op["length"]],headers={h["name"]:h["value"] for h in op["requestHeaders"]}).raise_for_status()
    s,_=c("PATCH",f"/v1/inAppPurchaseAppStoreReviewScreenshots/{sid}",{"data":{"type":"inAppPurchaseAppStoreReviewScreenshots","id":sid,"attributes":{"uploaded":True,"sourceFileChecksum":hashlib.md5(shot).hexdigest()}}})
    for k in range(20):
        time.sleep(6);s,x=c("GET",f"/v1/inAppPurchaseAppStoreReviewScreenshots/{sid}")
        st=x["data"]["attributes"]["assetDeliveryState"]
        if st["state"] in("COMPLETE","FAILED"):break
    log(pid,"shot",st)
    s,r=c("POST","/v1/inAppPurchaseSubmissions",{"data":{"type":"inAppPurchaseSubmissions","relationships":{"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":iid}}}}})
    log(pid,"submit",s,json.dumps(r)[:300] if s>=300 else "")
    s,i2=c("GET",f"/v2/inAppPurchases/{iid}");log(pid,"state",i2["data"]["attributes"].get("state"))
open("meta.json","w").write("\n".join(OUT))

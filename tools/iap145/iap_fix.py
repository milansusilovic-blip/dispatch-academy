"""Check why the new DA in-app purchases are MISSING_METADATA, fix what can be fixed, submit the ready ones."""
import os, time, jwt, requests
APP_ID="6841949359"; KEY_ID=os.environ["ASC_KEY_ID"]; ISS=os.environ["ASC_ISSUER_ID"]; PEM=open(os.environ["KEY_PATH"]).read()
API="https://api.appstoreconnect.apple.com"; OUT=[]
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
st,d=call("GET",f"/v1/apps/{APP_ID}/inAppPurchasesV2",params={"limit":200})
iaps=[i for i in d["data"] if i["attributes"]["productId"].startswith("da_")]
for rnd in range(6):
    pending=0
    for i in iaps:
        iid=i["id"]; pid=i["attributes"]["productId"]
        _,x=call("GET",f"/v2/inAppPurchases/{iid}"); state=x["data"]["attributes"].get("state")
        if rnd==0 or state=="MISSING_METADATA":
            _,lo=call("GET",f"/v2/inAppPurchases/{iid}/inAppPurchaseLocalizations")
            locs=[(l["attributes"]["locale"],l["attributes"].get("state")) for l in lo.get("data",[])]
            _,sc=call("GET",f"/v2/inAppPurchases/{iid}/appStoreReviewScreenshot")
            shot=sc.get("data",{}).get("attributes",{}).get("assetDeliveryState") if sc.get("data") else None
            _,ps=call("GET",f"/v2/inAppPurchases/{iid}/iapPriceSchedule")
            price=None
            if ps.get("data"):
                _,mp=call("GET",f"/v1/inAppPurchasePriceSchedules/{ps['data']['id']}/manualPrices"); price=len(mp.get("data",[]))
            _,av=call("GET",f"/v2/inAppPurchases/{iid}/inAppPurchaseAvailability")
            avail=bool(av.get("data"))
            log(f"r{rnd} {pid}: {state} | loc {locs} | shot {shot and shot.get('state')} {shot and shot.get('errors')} | prices {price} | availability {avail}")
        if state=="READY_TO_SUBMIT":
            s,r=call("POST","/v1/inAppPurchaseSubmissions",{"data":{"type":"inAppPurchaseSubmissions","relationships":{"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":iid}}}}})
            log(f"  submit {pid}: {s} {str(r)[:300] if s>=300 else ''}")
        elif state=="MISSING_METADATA": pending+=1
    save()
    if not pending: break
    time.sleep(180)
for i in iaps:
    _,x=call("GET",f"/v2/inAppPurchases/{i['id']}"); log("final",i["attributes"]["productId"],x["data"]["attributes"].get("state"))
save()

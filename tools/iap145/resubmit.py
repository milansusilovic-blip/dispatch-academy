"""Cancel waiting 1.4.5 review, submit 17 IAPs, resubmit 1.4.5 (build 30)."""
import os, time, jwt, requests
APP_ID="6841949359"; KEY_ID=os.environ["ASC_KEY_ID"]; ISS=os.environ["ASC_ISSUER_ID"]; PEM=open(os.environ["KEY_PATH"]).read()
API="https://api.appstoreconnect.apple.com"; OUT=[]
def log(*a):
    s=" ".join(str(x) for x in a); print(s,flush=True); OUT.append(s); open("status.txt","w").write("\n".join(OUT)+"\n")
def tok():
    n=int(time.time()); return jwt.encode({"iss":ISS,"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":KEY_ID,"typ":"JWT"})
def call(m,p,body=None,params=None):
    r=requests.request(m,p if p.startswith("http") else API+p,json=body,params=params,headers={"Authorization":"Bearer "+tok(),"Content-Type":"application/json"})
    try: j=r.json() if r.text else {}
    except Exception: j={}
    return r.status_code,j
_,v=call("GET",f"/v1/apps/{APP_ID}/appStoreVersions",params={"filter[versionString]":"1.4.5","filter[platform]":"IOS"})
vid=v["data"][0]["id"]; vs=lambda: call("GET",f"/v1/appStoreVersions/{vid}")[1]["data"]["attributes"]["appStoreState"]
log("version 1.4.5 state:",vs())
if vs() in ("IN_REVIEW",): log("ALREADY IN REVIEW - stop, nothing changed"); raise SystemExit(0)
_,sub=call("GET","/v1/reviewSubmissions",params={"filter[app]":APP_ID,"filter[platform]":"IOS","limit":20})
for s in sub["data"]:
    if s["attributes"]["state"] in ("WAITING_FOR_REVIEW","READY_FOR_REVIEW"):
        c,r=call("PATCH",f"/v1/reviewSubmissions/{s['id']}",{"data":{"type":"reviewSubmissions","id":s["id"],"attributes":{"canceled":True}}})
        log("cancel submission",s["id"],c,str(r)[:200] if c>=300 else "")
for i in range(45):
    st=vs()
    if st in ("DEVELOPER_REJECTED","PREPARE_FOR_SUBMISSION"): break
    time.sleep(20)
log("after cancel:",st)
if st not in ("DEVELOPER_REJECTED","PREPARE_FOR_SUBMISSION"): log("version not editable - stop"); raise SystemExit(1)
_,d=call("GET",f"/v1/apps/{APP_ID}/inAppPurchasesV2",params={"limit":200})
for i in d["data"]:
    if not i["attributes"]["productId"].startswith("da_"): continue
    c,r=call("POST","/v1/inAppPurchaseSubmissions",{"data":{"type":"inAppPurchaseSubmissions","relationships":{"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":i["id"]}}}}})
    log("iap",i["attributes"]["productId"],c,str(r.get("errors",""))[:250] if c>=300 else "")
# reuse an open submission if Apple left one, else create
_,sub=call("GET","/v1/reviewSubmissions",params={"filter[app]":APP_ID,"filter[platform]":"IOS","filter[state]":"READY_FOR_REVIEW"})
if sub.get("data"): rid=sub["data"][0]["id"]
else:
    c,r=call("POST","/v1/reviewSubmissions",{"data":{"type":"reviewSubmissions","attributes":{"platform":"IOS"},"relationships":{"app":{"data":{"type":"apps","id":APP_ID}}}}}); rid=r["data"]["id"]
_,items=call("GET",f"/v1/reviewSubmissions/{rid}/items")
if not any(it.get("relationships",{}).get("appStoreVersion",{}).get("data") for it in items.get("data",[])):
    c,r=call("POST","/v1/reviewSubmissionItems",{"data":{"type":"reviewSubmissionItems","relationships":{"reviewSubmission":{"data":{"type":"reviewSubmissions","id":rid}},"appStoreVersion":{"data":{"type":"appStoreVersions","id":vid}}}}})
    log("add version",c,str(r.get("errors",""))[:300] if c>=300 else "")
c,r=call("PATCH",f"/v1/reviewSubmissions/{rid}",{"data":{"type":"reviewSubmissions","id":rid,"attributes":{"submitted":True}}})
log("submit",c,str(r.get("errors",""))[:400] if c>=300 else "")
time.sleep(60); log("final version state:",vs())
for i in d["data"]:
    if i["attributes"]["productId"].startswith("da_"):
        log("final",i["attributes"]["productId"],call("GET",f"/v2/inAppPurchases/{i['id']}")[1]["data"]["attributes"]["state"])

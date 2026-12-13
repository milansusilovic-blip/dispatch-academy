import os, time, jwt, requests, json
APP_ID="6841949359"; KEY_ID=os.environ["ASC_KEY_ID"]; ISS=os.environ["ASC_ISSUER_ID"]; PEM=open(os.environ["KEY_PATH"]).read()
API="https://api.appstoreconnect.apple.com"; OUT=[]; OLD="33b56f06-e7d0-4b13-b65e-dbaacb83a252"
def log(*a):
    s=" ".join(str(x) for x in a); print(s,flush=True); OUT.append(s); open("status.txt","w").write("\n".join(OUT)+"\n")
def tok():
    n=int(time.time()); return jwt.encode({"iss":ISS,"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":KEY_ID,"typ":"JWT"})
def call(m,p,body=None,params=None):
    r=requests.request(m,p if p.startswith("http") else API+p,json=body,params=params,headers={"Authorization":"Bearer "+tok(),"Content-Type":"application/json"})
    try: j=r.json() if r.text else {}
    except Exception: j={}
    return r.status_code,j
_,v=call("GET",f"/v1/apps/{APP_ID}/appStoreVersions",params={"filter[versionString]":"1.4.5","filter[platform]":"IOS"}); vid=v["data"][0]["id"]
for i in range(110):
    st=call("GET",f"/v1/reviewSubmissions/{OLD}")[1]["data"]["attributes"]["state"]
    if st!="CANCELING": break
    time.sleep(60)
log("old submission:",st,"after",i,"min")
_,sub=call("GET","/v1/reviewSubmissions",params={"filter[app]":APP_ID,"filter[platform]":"IOS","filter[state]":"READY_FOR_REVIEW"})
rid=sub["data"][0]["id"] if sub.get("data") else call("POST","/v1/reviewSubmissions",{"data":{"type":"reviewSubmissions","attributes":{"platform":"IOS"},"relationships":{"app":{"data":{"type":"apps","id":APP_ID}}}}})[1]["data"]["id"]
for k in range(10):
    c,r=call("POST","/v1/reviewSubmissionItems",{"data":{"type":"reviewSubmissionItems","relationships":{"reviewSubmission":{"data":{"type":"reviewSubmissions","id":rid}},"appStoreVersion":{"data":{"type":"appStoreVersions","id":vid}}}}})
    log("add version",c,json.dumps(r)[:600] if c>=300 else "")
    if c<300: break
    time.sleep(120)
if c>=300: log("STOP: version could not be added"); raise SystemExit(1)
_,d=call("GET",f"/v1/apps/{APP_ID}/inAppPurchasesV2",params={"limit":200})
for i in d["data"]:
    if i["attributes"]["productId"] in ("da_plus5","da_sc","da_sc5","da_dp"):
        c,r=call("POST","/v1/inAppPurchaseSubmissions",{"data":{"type":"inAppPurchaseSubmissions","relationships":{"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":i["id"]}}}}})
        log("consumable",i["attributes"]["productId"],c,json.dumps(r)[:400] if c>=300 else "")
c,r=call("PATCH",f"/v1/reviewSubmissions/{rid}",{"data":{"type":"reviewSubmissions","id":rid,"attributes":{"submitted":True}}})
log("SUBMIT",c,json.dumps(r)[:600] if c>=300 else "")
time.sleep(90)
log("version:",call("GET",f"/v1/appStoreVersions/{vid}")[1]["data"]["attributes"]["appStoreState"])
for i in d["data"]:
    if i["attributes"]["productId"].startswith("da_"):
        log("final",i["attributes"]["productId"],call("GET",f"/v2/inAppPurchases/{i['id']}")[1]["data"]["attributes"]["state"])

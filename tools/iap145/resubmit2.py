import os, time, jwt, requests, json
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
_,v=call("GET",f"/v1/apps/{APP_ID}/appStoreVersions",params={"filter[versionString]":"1.4.5","filter[platform]":"IOS","include":"build"})
vid=v["data"][0]["id"]; log("version",json.dumps(v["data"][0]["attributes"])[:400]); log("build rel",json.dumps(v["data"][0].get("relationships",{}).get("build",{}).get("data")))
_,d=call("GET",f"/v1/apps/{APP_ID}/inAppPurchasesV2",params={"limit":200})
for i in d["data"]:
    if i["attributes"]["productId"] in ("da_sc","da_plus5"):
        c,r=call("POST","/v1/inAppPurchaseSubmissions",{"data":{"type":"inAppPurchaseSubmissions","relationships":{"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":i["id"]}}}}})
        log("IAP",i["attributes"]["productId"],c,json.dumps(r)[:1500])
_,sub=call("GET","/v1/reviewSubmissions",params={"filter[app]":APP_ID,"filter[platform]":"IOS","limit":10})
for s in sub["data"]: log("sub",s["id"],s["attributes"])
rid=next((s["id"] for s in sub["data"] if s["attributes"]["state"]=="READY_FOR_REVIEW"),None)
if rid:
    c,r=call("POST","/v1/reviewSubmissionItems",{"data":{"type":"reviewSubmissionItems","relationships":{"reviewSubmission":{"data":{"type":"reviewSubmissions","id":rid}},"appStoreVersion":{"data":{"type":"appStoreVersions","id":vid}}}}})
    log("ADD VERSION",c,json.dumps(r)[:3000])

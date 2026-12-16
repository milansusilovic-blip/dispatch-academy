import os,time,jwt,requests,json
KEY_ID=os.environ["ASC_KEY_ID"];ISS=os.environ["ASC_ISSUER_ID"];PEM=open(os.environ["KEY_PATH"]).read()
API="https://api.appstoreconnect.apple.com";OUT=[]
def log(*a): s=" ".join(str(x) for x in a);print(s);OUT.append(s)
def tok():
    n=int(time.time());return jwt.encode({"iss":ISS,"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":KEY_ID,"typ":"JWT"})
def c(m,p,body=None,**pa):
    r=requests.request(m,API+p,json=body,params=pa,headers={"Authorization":"Bearer "+tok(),"Content-Type":"application/json"});return r.status_code,(r.json() if r.text else {})
APP="6841949359"
_,d=c("GET",f"/v1/apps/{APP}/inAppPurchasesV2",limit=200)
iaps={i["attributes"]["productId"]:i for i in d["data"]}
for pid in ["da_ca","da_mx","da_oo5","da_co","da_ded","da_agency"]:
    i=iaps.get(pid)
    if not i: log(pid,"NOT FOUND");continue
    iid=i["id"];log("==",pid,i["attributes"].get("state"))
    s,l=c("GET",f"/v2/inAppPurchases/{iid}/inAppPurchaseLocalizations");log(" loc",[(x["attributes"]["locale"],x["attributes"].get("state"),x["attributes"]["name"]) for x in l.get("data",[])])
    s,ps=c("GET",f"/v2/inAppPurchases/{iid}/iapPriceSchedule");log(" price sched",s)
    s,av=c("GET",f"/v2/inAppPurchases/{iid}/inAppPurchaseAvailability");log(" avail",s,str(av.get("data",{}).get("attributes"))[:100])
    s,rs=c("GET",f"/v2/inAppPurchases/{iid}/appStoreReviewScreenshot");log(" shot",s,str(rs.get("data",{}).get("attributes",{}).get("assetDeliveryState"))[:200])
    if i["attributes"].get("state")!="APPROVED" and pid!="da_agency":
        s,r=c("POST","/v1/inAppPurchaseSubmissions",{"data":{"type":"inAppPurchaseSubmissions","relationships":{"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":iid}}}}})
        log(" submit",s,json.dumps(r)[:700])
        s,i2=c("GET",f"/v2/inAppPurchases/{iid}");log(" now",i2["data"]["attributes"].get("state"))
open("meta.json","w").write("\n".join(OUT))

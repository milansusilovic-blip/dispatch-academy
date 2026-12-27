"""Read-only: app versions, review submissions, IAP states."""
import os,time,jwt,requests
APP_ID="6845047880";API="https://api.appstoreconnect.apple.com"
PEM=open(os.environ["KEY_PATH"]).read()
def tok():
    n=int(time.time());return jwt.encode({"iss":os.environ["ASC_ISSUER_ID"],"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":os.environ["ASC_KEY_ID"],"typ":"JWT"})
def g(p,params=None):
    r=requests.get(API+p,params=params,headers={"Authorization":"Bearer "+tok()});return r.json()
for v in g(f"/v1/apps/{APP_ID}/appStoreVersions",{"limit":4})["data"]:print("version",v["attributes"]["versionString"],v["attributes"]["appStoreState"])
for s in g("/v1/reviewSubmissions",{"filter[app]":APP_ID,"limit":5}).get("data",[]):print("submission",s["id"],s["attributes"].get("state"),s["attributes"].get("submittedDate"))
st={}
for x in g(f"/v1/apps/{APP_ID}/inAppPurchasesV2",{"limit":200})["data"]:st.setdefault(x["attributes"]["state"],[]).append(x["attributes"]["productId"])
for k,v in st.items():print("iap",k,len(v),v if k!="APPROVED" else "")
d=g("/v1/builds",{"filter[app]":APP_ID,"limit":3,"sort":"-uploadedDate"})
print("builds",[(b["attributes"]["version"],b["attributes"]["processingState"]) for b in d["data"]])

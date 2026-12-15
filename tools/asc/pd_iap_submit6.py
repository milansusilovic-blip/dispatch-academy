"""Try to submit the 6 new 1.4.0 country-pack IAPs for review (Apple limits pending IAP submissions)."""
import os, time, jwt, requests
KEY_ID=os.environ["ASC_KEY_ID"]; ISS=os.environ["ASC_ISSUER_ID"]; PEM=open(os.environ["KEY_PATH"]).read()
API="https://api.appstoreconnect.apple.com"; APP="6845047880"
PIDS=["pd_level_china","pd_cn_furniture","pd_level_uk","pd_level_au","pd_level_uae","pd_level_swiss"]
def tok():
    n=int(time.time()); return jwt.encode({"iss":ISS,"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":KEY_ID,"typ":"JWT"})
H=lambda:{"Authorization":"Bearer "+tok(),"Content-Type":"application/json"}
d=requests.get(f"{API}/v1/apps/{APP}/inAppPurchasesV2",params={"limit":200},headers=H()).json()["data"]
pending=sum(1 for i in d if i["attributes"]["state"]=="WAITING_FOR_REVIEW")
print("pending WAITING_FOR_REVIEW:",pending)
for i in d:
    a=i["attributes"]
    if a["productId"] not in PIDS: continue
    st=a["state"]
    if st=="READY_TO_SUBMIT":
        r=requests.post(f"{API}/v1/inAppPurchaseSubmissions",headers=H(),json={"data":{"type":"inAppPurchaseSubmissions","relationships":{"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":i["id"]}}}}})
        st=st+(" -> SUBMITTED" if r.ok else " -> "+(r.json().get("errors",[{}])[0].get("code","ERR")))
    print("RESULT",a["productId"],st)
v=requests.get(f"{API}/v1/apps/{APP}/appStoreVersions",params={"limit":2},headers=H()).json()["data"]
for x in v: print("VERSION",x["attributes"]["versionString"],x["attributes"]["appStoreState"])

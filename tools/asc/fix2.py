import os, time, hashlib, requests
from common import *
HERE=os.path.dirname(os.path.abspath(__file__));APP=app_id()
shot=open(os.path.join(HERE,"review.png"),"rb").read()
def redo(getp,base,typ,rel):
    r=call("GET",getp,ok=(200,404),soft=True)
    if r and r.get("data"):
        st=(r["data"]["attributes"].get("assetDeliveryState") or {}).get("state")
        if st=="COMPLETE": return "ok"
        call("DELETE",f"{base}/{r['data']['id']}",soft=True)
    d=call("POST",base,{"data":{"type":typ,"attributes":{"fileName":"review.png","fileSize":len(shot)},"relationships":rel}})
    sid=d["data"]["id"]
    for op in d["data"]["attributes"]["uploadOperations"]:
        requests.request(op["method"],op["url"],data=shot[op["offset"]:op["offset"]+op["length"]],headers={h["name"]:h["value"] for h in op["requestHeaders"]}).raise_for_status()
    call("PATCH",f"{base}/{sid}",{"data":{"type":typ,"id":sid,"attributes":{"uploaded":True,"sourceFileChecksum":hashlib.md5(shot).hexdigest()}}})
    return "new"
iaps=get_all(f"/v1/apps/{APP}/inAppPurchasesV2",{"limit":200})
for i in iaps:
    print("iap",i["attributes"]["productId"][30:],redo(f"/v2/inAppPurchases/{i['id']}/appStoreReviewScreenshot","/v1/inAppPurchaseAppStoreReviewScreenshots","inAppPurchaseAppStoreReviewScreenshots",{"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":i["id"]}}}),flush=True)
subs=[]
for g in call("GET",f"/v1/apps/{APP}/subscriptionGroups")["data"]:
    for s in call("GET",f"/v1/subscriptionGroups/{g['id']}/subscriptions")["data"]:
        subs.append(s);print("sub",s["attributes"]["productId"][30:],redo(f"/v1/subscriptions/{s['id']}/appStoreReviewScreenshot","/v1/subscriptionAppStoreReviewScreenshots","subscriptionAppStoreReviewScreenshots",{"subscription":{"data":{"type":"subscriptions","id":s["id"]}}}),flush=True)
# wait for processing and states
for k in range(20):
    time.sleep(30)
    st=[call("GET",f"/v2/inAppPurchases/{i['id']}")["data"]["attributes"]["state"] for i in iaps]+[call("GET",f"/v1/subscriptions/{s['id']}")["data"]["attributes"]["state"] for s in subs]
    from collections import Counter;print("states",Counter(st),flush=True)
    if "MISSING_METADATA" not in st: break
if "MISSING_METADATA" in st:
    i=iaps[0];print(call("GET",f"/v2/inAppPurchases/{i['id']}/appStoreReviewScreenshot")["data"]["attributes"].get("assetDeliveryState"));raise SystemExit(2)
rid=[x["id"] for x in call("GET","/v1/reviewSubmissions",params={"filter[app]":APP,"filter[state]":"READY_FOR_REVIEW"})["data"]][0]
for i in iaps:
    r=call("POST","/v1/inAppPurchaseSubmissions",{"data":{"type":"inAppPurchaseSubmissions","relationships":{"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":i["id"]}}}}},soft=True)
    print("iap submit",i["attributes"]["productId"][30:],"ok" if r is not None else "FAIL",flush=True)
for s in subs:
    r=call("POST","/v1/subscriptionSubmissions",{"data":{"type":"subscriptionSubmissions","relationships":{"subscription":{"data":{"type":"subscriptions","id":s["id"]}}}}},soft=True)
    print("sub submit",s["attributes"]["productId"][30:],"ok" if r is not None else "FAIL",flush=True)
items=call("GET",f"/v1/reviewSubmissions/{rid}/items",params={"limit":100},soft=True)
print("items",items and len(items["data"]))
r=call("PATCH",f"/v1/reviewSubmissions/{rid}",{"data":{"type":"reviewSubmissions","id":rid,"attributes":{"submitted":True}}},soft=True)
print("SUBMITTED:",r and r["data"]["attributes"].get("state"),flush=True)
time.sleep(15)
v=call("GET",f"/v1/apps/{APP}/appStoreVersions")["data"][0];print("version",v["attributes"]["appStoreState"])

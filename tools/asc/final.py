from common import *
import time
APP=app_id(); RID="ec779849-79ce-4f21-86e2-89316e837a6c"
terr=[t["id"] for t in get_all("/v1/territories",{"limit":200}) if t["id"]!="CHN"]
ex=call("GET",f"/v1/apps/{APP}/appAvailabilityV2",ok=(200,404),soft=True)
print("availability exists:",bool(ex and ex.get("data")),flush=True)
if not (ex and ex.get("data")):
    inc=[{"type":"territoryAvailabilities","id":"${t%d}"%i,"attributes":{"available":True},"relationships":{"territory":{"data":{"type":"territories","id":t}}}} for i,t in enumerate(terr)]
    r=call("POST","/v2/appAvailabilities",{"data":{"type":"appAvailabilities","attributes":{"availableInNewTerritories":False},"relationships":{"app":{"data":{"type":"apps","id":APP}},"territoryAvailabilities":{"data":[{"type":"territoryAvailabilities","id":x["id"]} for x in inc]}}},"included":inc},soft=True)
    print("availability set", len(terr) if r else "FAIL",flush=True)
v=call("GET",f"/v1/apps/{APP}/appStoreVersions")["data"][0];vid=v["id"];print("version",v["attributes"]["appStoreState"])
rr=requests.post(API+"/v1/reviewSubmissionItems",json={"data":{"type":"reviewSubmissionItems","relationships":{"reviewSubmission":{"data":{"type":"reviewSubmissions","id":RID}},"appStoreVersion":{"data":{"type":"appStoreVersions","id":vid}}}}},headers={"Authorization":"Bearer "+tok(),"Content-Type":"application/json"})
print("version item",rr.status_code,rr.text[:600],flush=True)
items=get_all(f"/v1/reviewSubmissions/{RID}/items",{"limit":200});print("items",len(items))
r=call("PATCH",f"/v1/reviewSubmissions/{RID}",{"data":{"type":"reviewSubmissions","id":RID,"attributes":{"submitted":True}}},soft=True)
print("SUBMITTED:",r and r["data"]["attributes"].get("state"),flush=True)
time.sleep(20)
print("version",call("GET",f"/v1/apps/{APP}/appStoreVersions")["data"][0]["attributes"]["appStoreState"])
from collections import Counter
print("iaps",Counter(i["attributes"]["state"] for i in get_all(f"/v1/apps/{APP}/inAppPurchasesV2",{"limit":200})))

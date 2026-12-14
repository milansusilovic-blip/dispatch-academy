from common import *
import time
APP=app_id()
for x in call("GET","/v1/reviewSubmissions",params={"filter[app]":APP})["data"]:
    print(x["id"],x["attributes"])
    if x["attributes"]["state"] in ("WAITING_FOR_REVIEW","READY_FOR_REVIEW"):
        r=call("PATCH",f"/v1/reviewSubmissions/{x['id']}",{"data":{"type":"reviewSubmissions","id":x["id"],"attributes":{"canceled":True}}},soft=True)
        print("cancel",r and r["data"]["attributes"])
time.sleep(40)
for x in call("GET","/v1/reviewSubmissions",params={"filter[app]":APP})["data"]: print(x["id"],x["attributes"])
print("version",call("GET",f"/v1/apps/{APP}/appStoreVersions")["data"][0]["attributes"]["appStoreState"])

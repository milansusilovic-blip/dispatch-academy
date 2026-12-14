from common import *
import json
APP=app_id()
iaps=get_all(f"/v1/apps/{APP}/inAppPurchasesV2",{"limit":200})
i=[x for x in iaps if x["attributes"]["productId"].endswith(".pro")][0];iid=i["id"]
print(json.dumps(i["attributes"]))
for rel in ["inAppPurchaseLocalizations","appStoreReviewScreenshot","iapPriceSchedule","inAppPurchaseAvailability","content"]:
    r=call("GET",f"/v2/inAppPurchases/{iid}/{rel}",soft=True,ok=(200,404));print(rel,json.dumps(r)[:600] if r else r)
for g in call("GET",f"/v1/apps/{APP}/subscriptionGroups")["data"]:
    print("group",json.dumps(g["attributes"]))
    print("glocs",json.dumps(call("GET",f"/v1/subscriptionGroups/{g['id']}/subscriptionGroupLocalizations")["data"])[:400])
    for s in call("GET",f"/v1/subscriptionGroups/{g['id']}/subscriptions")["data"]:
        sid=s["id"];print("SUB",json.dumps(s["attributes"]))
        for rel in ["subscriptionLocalizations","appStoreReviewScreenshot","subscriptionAvailability","prices"]:
            r=call("GET",f"/v1/subscriptions/{sid}/{rel}",params={"limit":2} if rel=="prices" else None,soft=True,ok=(200,404));print(rel,json.dumps(r)[:500] if r else r)
v=call("GET",f"/v1/apps/{APP}/appStoreVersions")["data"][0];print("VER",json.dumps(v["attributes"]))
ai=call("GET",f"/v1/apps/{APP}/appInfos")["data"][0];print("AI",json.dumps(ai["attributes"]))
print(json.dumps(call("GET",f"/v1/appInfos/{ai['id']}/ageRatingDeclaration")["data"]["attributes"]))

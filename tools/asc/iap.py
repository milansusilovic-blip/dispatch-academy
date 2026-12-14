import json, os, hashlib, requests
from common import *
APP=app_id(); print("app", APP, flush=True)
PREFIX="com.panoniagames.mistandmiles."
HERE=os.path.dirname(os.path.abspath(__file__))
NOTE=("Open the game > SHOP (bottom center) and tap the item (Routes, Packs, PRO or Extras tab). "
      "A 'Real-money purchase' screen with the price and a Cancel button appears before the App Store sheet. "
      "Items marked (PRO) are the same content at a lower price, offered only to users who own PRO Rider. "
      "Restore purchases is at the bottom of the Shop.")
shot=open(os.path.join(HERE,"review.png"),"rb").read()
territories=[t["id"] for t in get_all("/v1/territories",{"limit":200})]
existing={i["attributes"]["productId"]:i["id"] for i in get_all(f"/v1/apps/{APP}/inAppPurchasesV2",{"limit":200})}
print("existing", len(existing), flush=True)
def review_shot(kind, iid):
    path={"iap":(f"/v2/inAppPurchases/{iid}/appStoreReviewScreenshot","/v1/inAppPurchaseAppStoreReviewScreenshots","inAppPurchaseAppStoreReviewScreenshots",{"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":iid}}}),
          "sub":(f"/v1/subscriptions/{iid}/appStoreReviewScreenshot","/v1/subscriptionAppStoreReviewScreenshots","subscriptionAppStoreReviewScreenshots",{"subscription":{"data":{"type":"subscriptions","id":iid}}})}[kind]
    rs=call("GET",path[0],ok=(200,404),soft=True)
    if rs and rs.get("data"): return
    d=call("POST",path[1],{"data":{"type":path[2],"attributes":{"fileName":"review.png","fileSize":len(shot)},"relationships":path[3]}})
    sid=d["data"]["id"]
    for op in d["data"]["attributes"]["uploadOperations"]:
        requests.request(op["method"],op["url"],data=shot[op["offset"]:op["offset"]+op["length"]],headers={h["name"]:h["value"] for h in op["requestHeaders"]}).raise_for_status()
    call("PATCH",f"{path[1]}/{sid}",{"data":{"type":path[2],"id":sid,"attributes":{"uploaded":True,"sourceFileChecksum":hashlib.md5(shot).hexdigest()}}})
for pid,name,price,desc,kind in json.load(open(os.path.join(HERE,"products.json"))):
    full=PREFIX+pid
    if full in existing: iid=existing[full]; print("exists",pid,flush=True)
    else:
        iid=call("POST","/v2/inAppPurchases",{"data":{"type":"inAppPurchases","attributes":{"name":name,"productId":full,"inAppPurchaseType":kind,"reviewNote":NOTE,"familySharable":False},"relationships":{"app":{"data":{"type":"apps","id":APP}}}}})["data"]["id"]
        print("created",pid,flush=True)
    locs=call("GET",f"/v2/inAppPurchases/{iid}/inAppPurchaseLocalizations")["data"]
    if not any(l["attributes"]["locale"]=="en-US" for l in locs):
        call("POST","/v1/inAppPurchaseLocalizations",{"data":{"type":"inAppPurchaseLocalizations","attributes":{"locale":"en-US","name":name,"description":desc},"relationships":{"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":iid}}}}})
    sch=call("GET",f"/v2/inAppPurchases/{iid}/iapPriceSchedule",ok=(200,404),soft=True)
    pts=get_all(f"/v2/inAppPurchases/{iid}/pricePoints",{"filter[territory]":"USA","limit":200})
    pp=[p for p in pts if p["attributes"]["customerPrice"] in (price,price.rstrip("0").rstrip("."))]
    if not pp: print("  NO PRICE",price,flush=True); continue
    call("POST","/v1/inAppPurchasePriceSchedules",{"data":{"type":"inAppPurchasePriceSchedules","relationships":{"inAppPurchase":{"data":{"type":"inAppPurchases","id":iid}},"baseTerritory":{"data":{"type":"territories","id":"USA"}},"manualPrices":{"data":[{"type":"inAppPurchasePrices","id":"${p0}"}]}}},
         "included":[{"type":"inAppPurchasePrices","id":"${p0}","attributes":{"startDate":None},"relationships":{"inAppPurchasePricePoint":{"data":{"type":"inAppPurchasePricePoints","id":pp[0]["id"]}},"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":iid}}}}]},soft=True)
    call("POST","/v1/inAppPurchaseAvailabilities",{"data":{"type":"inAppPurchaseAvailabilities","attributes":{"availableInNewTerritories":True},"relationships":{"inAppPurchase":{"data":{"type":"inAppPurchases","id":iid}},"availableTerritories":{"data":[{"type":"territories","id":t} for t in territories]}}}},ok=(200,201,409),soft=True)
    try: review_shot("iap",iid)
    except Exception as e: print("  shot fail",e)
    print("  ok",pid,price,flush=True)
# ---- subscriptions ----
groups=call("GET",f"/v1/apps/{APP}/subscriptionGroups")["data"]
g=[x for x in groups if x["attributes"]["referenceName"]=="Explorer Club"]
gid=g[0]["id"] if g else call("POST","/v1/subscriptionGroups",{"data":{"type":"subscriptionGroups","attributes":{"referenceName":"Explorer Club"},"relationships":{"app":{"data":{"type":"apps","id":APP}}}}})["data"]["id"]
if not call("GET",f"/v1/subscriptionGroups/{gid}/subscriptionGroupLocalizations")["data"]:
    call("POST","/v1/subscriptionGroupLocalizations",{"data":{"type":"subscriptionGroupLocalizations","attributes":{"locale":"en-US","name":"Explorer Club"},"relationships":{"subscriptionGroup":{"data":{"type":"subscriptionGroups","id":gid}}}}},soft=True)
subs={s["attributes"]["productId"]:s["id"] for s in call("GET",f"/v1/subscriptionGroups/{gid}/subscriptions")["data"]}
for pid,name,per,price,level,desc in [("club_yearly","Explorer Club Yearly","ONE_YEAR","24.99",1,"All routes, tours and 2x coins, yearly."),("club_monthly","Explorer Club Monthly","ONE_MONTH","3.99",2,"All routes, tours and 2x coins, monthly.")]:
    full=PREFIX+pid
    sid=subs.get(full) or call("POST","/v1/subscriptions",{"data":{"type":"subscriptions","attributes":{"name":name,"productId":full,"subscriptionPeriod":per,"groupLevel":level,"familySharable":False,"reviewNote":NOTE},"relationships":{"group":{"data":{"type":"subscriptionGroups","id":gid}}}}})["data"]["id"]
    print("sub",pid,sid,flush=True)
    if not call("GET",f"/v1/subscriptions/{sid}/subscriptionLocalizations")["data"]:
        call("POST","/v1/subscriptionLocalizations",{"data":{"type":"subscriptionLocalizations","attributes":{"locale":"en-US","name":name,"description":desc},"relationships":{"subscription":{"data":{"type":"subscriptions","id":sid}}}}},soft=True)
    call("PATCH",f"/v1/subscriptions/{sid}",{"data":{"type":"subscriptions","id":sid,"attributes":{"availableInAllTerritories":True}}},soft=True)
    try: call("POST","/v1/subscriptionAvailabilities",{"data":{"type":"subscriptionAvailabilities","attributes":{"availableInNewTerritories":True},"relationships":{"subscription":{"data":{"type":"subscriptions","id":sid}},"availableTerritories":{"data":[{"type":"territories","id":t} for t in territories]}}}},ok=(200,201,409),soft=True)
    except SystemExit: pass
    pts=get_all(f"/v1/subscriptions/{sid}/pricePoints",{"filter[territory]":"USA","limit":200})
    pp=[p for p in pts if p["attributes"]["customerPrice"]==price]
    if not pp: print(" NO SUB PRICE"); continue
    have=call("GET",f"/v1/subscriptions/{sid}/prices",params={"limit":5},soft=True)
    if not (have and have.get("data")):
        eq=get_all(f"/v1/subscriptionPricePoints/{pp[0]['id']}/equalizations",{"limit":200})
        for p in [pp[0]]+eq:
            call("POST","/v1/subscriptionPrices",{"data":{"type":"subscriptionPrices","attributes":{"preserveCurrentPrice":False},"relationships":{"subscription":{"data":{"type":"subscriptions","id":sid}},"subscriptionPricePoint":{"data":{"type":"subscriptionPricePoints","id":p["id"]}}}}},soft=True)
        print("  prices set",len(eq)+1,flush=True)
    offs=call("GET",f"/v1/subscriptions/{sid}/introductoryOffers",params={"limit":5},soft=True)
    if not (offs and offs.get("data")):
        n=0
        for t in territories:
            r=call("POST","/v1/subscriptionIntroductoryOffers",{"data":{"type":"subscriptionIntroductoryOffers","attributes":{"duration":"ONE_WEEK","offerMode":"FREE_TRIAL","numberOfPeriods":1},"relationships":{"subscription":{"data":{"type":"subscriptions","id":sid}},"territory":{"data":{"type":"territories","id":t}}}}},soft=True)
            if r: n+=1
        print("  free trial territories",n,flush=True)
    try: review_shot("sub",sid)
    except Exception as e: print("  shot fail",e)
print("DONE")

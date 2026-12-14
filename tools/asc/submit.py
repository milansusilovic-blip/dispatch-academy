import os, time, hashlib, glob, requests
from common import *
APP=app_id(); V="1.0.0"; print("app",APP,flush=True)
PREFIX="com.panoniagames.mistandmiles."
HERE=os.path.dirname(os.path.abspath(__file__))
DESC=open(os.path.join(HERE,"description.txt")).read().strip()
# --- app info: categories, subtitle, privacy, age rating
ai=[a for a in call("GET",f"/v1/apps/{APP}/appInfos")["data"]][0]; aid=ai["id"]
call("PATCH",f"/v1/appInfos/{aid}",{"data":{"type":"appInfos","id":aid,"relationships":{
  "primaryCategory":{"data":{"type":"appCategories","id":"GAMES"}},
  "primarySubcategoryOne":{"data":{"type":"appCategories","id":"GAMES_SIMULATION"}},
  "primarySubcategoryTwo":{"data":{"type":"appCategories","id":"GAMES_EDUCATIONAL"}},
  "secondaryCategory":{"data":{"type":"appCategories","id":"TRAVEL"}}}}},soft=True)
for l in call("GET",f"/v1/appInfos/{aid}/appInfoLocalizations")["data"]:
    call("PATCH",f"/v1/appInfoLocalizations/{l['id']}",{"data":{"type":"appInfoLocalizations","id":l["id"],"attributes":{"subtitle":"Ride the world · Ride it safe","privacyPolicyUrl":"https://panonia-games.com/privacy"}}},soft=True)
ar=call("GET",f"/v1/appInfos/{aid}/ageRatingDeclaration",soft=True)
if ar:
    arid=ar["data"]["id"];attrs=ar["data"]["attributes"];new={}
    for k,v in attrs.items():
        if isinstance(v,bool) or v is None and k.startswith(("is","contains","has","unrestricted","gambling","lootBox","advertising","userGenerated","messaging","parentalControls","ageAssurance","healthOrWellness")): new[k]=False
        elif isinstance(v,str) or v is None: new[k]="NONE"
    new.pop("kidsAgeBand",None);new.pop("developerAgeRatingInfoUrl",None);new.pop("ageRatingOverride",None);new.pop("ageRatingOverrideV2",None);new.pop("koreaAgeRatingOverride",None)
    r=call("PATCH",f"/v1/ageRatingDeclarations/{arid}",{"data":{"type":"ageRatingDeclarations","id":arid,"attributes":new}},soft=True)
    print("age rating", "ok" if r else "FAILED", list(attrs.keys()),flush=True)
# --- content rights, price free
call("PATCH",f"/v1/apps/{APP}",{"data":{"type":"apps","id":APP,"attributes":{"contentRightsDeclaration":"USES_THIRD_PARTY_CONTENT"}}},soft=True)
pp=get_all(f"/v1/apps/{APP}/appPricePoints",{"filter[territory]":"USA","limit":200})
free=[p for p in pp if float(p["attributes"]["customerPrice"])==0]
if free:
    call("POST","/v1/appPriceSchedules",{"data":{"type":"appPriceSchedules","relationships":{"app":{"data":{"type":"apps","id":APP}},"baseTerritory":{"data":{"type":"territories","id":"USA"}},"manualPrices":{"data":[{"type":"appPrices","id":"${p0}"}]}}},
      "included":[{"type":"appPrices","id":"${p0}","attributes":{"startDate":None},"relationships":{"appPricePoint":{"data":{"type":"appPricePoints","id":free[0]["id"]}}}}]},soft=True)
    print("price free",flush=True)
terr=[t["id"] for t in get_all("/v1/territories",{"limit":200})]
call("POST","/v1/appAvailabilities",{"data":{"type":"appAvailabilities","attributes":{"availableInNewTerritories":True},"relationships":{"app":{"data":{"type":"apps","id":APP}},"availableTerritories":{"data":[{"type":"territories","id":t} for t in terr]}}}},soft=True)
# --- version + localization
vs=call("GET",f"/v1/apps/{APP}/appStoreVersions")["data"];vid=vs[0]["id"]
call("PATCH",f"/v1/appStoreVersions/{vid}",{"data":{"type":"appStoreVersions","id":vid,"attributes":{"versionString":V,"copyright":"2026 Milan Šušilović","releaseType":"AFTER_APPROVAL"}}},soft=True)
locs=call("GET",f"/v1/appStoreVersions/{vid}/appStoreVersionLocalizations")["data"]
lid=locs[0]["id"]
call("PATCH",f"/v1/appStoreVersionLocalizations/{lid}",{"data":{"type":"appStoreVersionLocalizations","id":lid,"attributes":{
  "description":DESC,"keywords":"motorcycle,moto,routes,road trip,travel,riding,safety,map,adventure,biker,tour,learn",
  "promotionalText":"Ride famous roads on a real world map and learn the rules of every country.",
  "supportUrl":"https://panonia-games.com","marketingUrl":"https://panonia-games.com"}}},soft=True)
print("metadata ok",flush=True)
# --- screenshots
sets=call("GET",f"/v1/appStoreVersionLocalizations/{lid}/appScreenshotSets")["data"]
s67=[s for s in sets if s["attributes"]["screenshotDisplayType"]=="APP_IPHONE_67"]
ssid=s67[0]["id"] if s67 else call("POST","/v1/appScreenshotSets",{"data":{"type":"appScreenshotSets","attributes":{"screenshotDisplayType":"APP_IPHONE_67"},"relationships":{"appStoreVersionLocalization":{"data":{"type":"appStoreVersionLocalizations","id":lid}}}}})["data"]["id"]
if not call("GET",f"/v1/appScreenshotSets/{ssid}/appScreenshots")["data"]:
    for f in sorted(glob.glob(os.path.join(HERE,"shots67","*.png"))):
        b=open(f,"rb").read()
        d=call("POST","/v1/appScreenshots",{"data":{"type":"appScreenshots","attributes":{"fileName":os.path.basename(f),"fileSize":len(b)},"relationships":{"appScreenshotSet":{"data":{"type":"appScreenshotSets","id":ssid}}}}})
        sid=d["data"]["id"]
        for op in d["data"]["attributes"]["uploadOperations"]:
            requests.request(op["method"],op["url"],data=b[op["offset"]:op["offset"]+op["length"]],headers={h["name"]:h["value"] for h in op["requestHeaders"]}).raise_for_status()
        call("PATCH",f"/v1/appScreenshots/{sid}",{"data":{"type":"appScreenshots","id":sid,"attributes":{"uploaded":True,"sourceFileChecksum":hashlib.md5(b).hexdigest()}}})
        print("shot",os.path.basename(f),flush=True)
# --- review details (copied from Dispatch Academy)
src=None
for v in call("GET","/v1/apps/6841949359/appStoreVersions",params={"limit":5})["data"]:
    d=call("GET",f"/v1/appStoreVersions/{v['id']}/appStoreReviewDetail",ok=(200,404),soft=True)
    if d and d.get("data"): src=d["data"]["attributes"];break
if src:
    at={k:src.get(k) for k in ("contactFirstName","contactLastName","contactPhone","contactEmail")}
    at.update({"demoAccountRequired":False,"notes":"Mist & Miles is a motorcycle travel and safety learning game. No account or login. All purchases are in SHOP (bottom center). Items marked (PRO) are the same content at a lower price, shown only to users who own PRO Rider. Restore purchases is at the bottom of the Shop. Short videos are free stock footage (Pexels license); photos are from Unsplash; maps from Natural Earth and OpenStreetMap contributors."})
    ex=call("GET",f"/v1/appStoreVersions/{vid}/appStoreReviewDetail",ok=(200,404),soft=True)
    if ex and ex.get("data"): call("PATCH",f"/v1/appStoreReviewDetails/{ex['data']['id']}",{"data":{"type":"appStoreReviewDetails","id":ex["data"]["id"],"attributes":at}},soft=True)
    else: call("POST","/v1/appStoreReviewDetails",{"data":{"type":"appStoreReviewDetails","attributes":at,"relationships":{"appStoreVersion":{"data":{"type":"appStoreVersions","id":vid}}}}},soft=True)
    print("review details ok",flush=True)
# --- build
build=None
for i in range(60):
    d=call("GET","/v1/builds",params={"filter[app]":APP,"sort":"-uploadedDate","limit":10})
    print("builds:",[(b["attributes"]["version"],b["attributes"]["processingState"]) for b in d["data"]],flush=True)
    MB=int(open(os.path.join(HERE,"MIN_BUILD")).read()) if os.path.exists(os.path.join(HERE,"MIN_BUILD")) else 0
    valid=[b for b in d["data"] if b["attributes"]["processingState"]=="VALID" and int(b["attributes"]["version"])>=MB]
    if valid: build=max(valid,key=lambda b:int(b["attributes"]["version"]));break
    time.sleep(60)
if not build: print("no build");raise SystemExit(1)
bid=build["id"]
if build["attributes"].get("usesNonExemptEncryption") is None:
    call("PATCH",f"/v1/builds/{bid}",{"data":{"type":"builds","id":bid,"attributes":{"usesNonExemptEncryption":False}}},soft=True)
call("PATCH",f"/v1/appStoreVersions/{vid}/relationships/build",{"data":{"type":"builds","id":bid}})
print("build attached",build["attributes"]["version"],flush=True)
if os.path.exists(os.path.join(HERE,"NOSUBMIT")): print("prepared, not submitted");raise SystemExit(0)
# --- submit with IAPs + subscriptions
rid=None
for rs in call("GET","/v1/reviewSubmissions",params={"filter[app]":APP,"filter[state]":"READY_FOR_REVIEW"})["data"]: rid=rs["id"]
if not rid: rid=call("POST","/v1/reviewSubmissions",{"data":{"type":"reviewSubmissions","attributes":{"platform":"IOS"},"relationships":{"app":{"data":{"type":"apps","id":APP}}}}})["data"]["id"]
call("POST","/v1/reviewSubmissionItems",{"data":{"type":"reviewSubmissionItems","relationships":{"reviewSubmission":{"data":{"type":"reviewSubmissions","id":rid}},"appStoreVersion":{"data":{"type":"appStoreVersions","id":vid}}}}},ok=(200,201,204,409),soft=True)
for i in get_all(f"/v1/apps/{APP}/inAppPurchasesV2",{"limit":200}):
    st=i["attributes"]["state"]
    if st=="READY_TO_SUBMIT":
        r=call("POST","/v1/inAppPurchaseSubmissions",{"data":{"type":"inAppPurchaseSubmissions","relationships":{"inAppPurchaseV2":{"data":{"type":"inAppPurchases","id":i["id"]}}}}},soft=True)
        print("iap",i["attributes"]["productId"].replace(PREFIX,""),"ok" if r is not None else "FAIL",flush=True)
    else: print("iap",i["attributes"]["productId"].replace(PREFIX,""),st,flush=True)
for g in call("GET",f"/v1/apps/{APP}/subscriptionGroups")["data"]:
    for s in call("GET",f"/v1/subscriptionGroups/{g['id']}/subscriptions")["data"]:
        st=s["attributes"]["state"];print("sub",s["attributes"]["productId"],st,flush=True)
        if st=="READY_TO_SUBMIT":
            r=call("POST","/v1/subscriptionSubmissions",{"data":{"type":"subscriptionSubmissions","relationships":{"subscription":{"data":{"type":"subscriptions","id":s["id"]}}}}},soft=True)
            print("  sub submit","ok" if r is not None else "FAIL",flush=True)
r=call("PATCH",f"/v1/reviewSubmissions/{rid}",{"data":{"type":"reviewSubmissions","id":rid,"attributes":{"submitted":True}}},soft=True)
print("SUBMITTED:", r and r["data"]["attributes"].get("state"),flush=True)

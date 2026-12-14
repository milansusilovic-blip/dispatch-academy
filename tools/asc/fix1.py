from common import *
import json, re
APP=app_id()
ai=call("GET",f"/v1/apps/{APP}/appInfos")["data"][0];aid=ai["id"]
r=call("PATCH",f"/v1/appInfos/{aid}",{"data":{"type":"appInfos","id":aid,"relationships":{
  "primaryCategory":{"data":{"type":"appCategories","id":"GAMES"}},
  "primarySubcategoryOne":{"data":{"type":"appCategories","id":"GAMES_SIMULATION"}},
  "secondaryCategory":{"data":{"type":"appCategories","id":"TRAVEL"}}}}},soft=True)
print("categories","ok" if r is not None else "FAIL",flush=True)
S=["alcoholTobaccoOrDrugUseOrReferences","contests","gamblingSimulated","gunsOrOtherWeapons","medicalOrTreatmentInformation","profanityOrCrudeHumor","sexualContentGraphicAndNudity","sexualContentOrNudity","horrorOrFearThemes","matureOrSuggestiveThemes","violenceCartoonOrFantasy","violenceRealisticProlongedGraphicOrSadistic","violenceRealistic"]
B=["advertising","gambling","healthOrWellnessTopics","lootBox","messagingAndChat","parentalControls","ageAssurance","sharedLocation","socialMedia","unrestrictedWebAccess","userGeneratedContent","datingAndRelationships"]
at={**{k:"NONE" for k in S},**{k:False for k in B}}
ar=call("GET",f"/v1/appInfos/{aid}/ageRatingDeclaration")["data"];arid=ar["id"]
for k,v in ar["attributes"].items():
    if v is None and k not in at and k not in ("kidsAgeBand","developerAgeRatingInfoUrl","socialMediaAgeRestricted","ageRatingOverride","ageRatingOverrideV2","koreaAgeRatingOverride"): print("unknown attr",k)
for attempt in range(4):
    rr=requests.patch(API+f"/v1/ageRatingDeclarations/{arid}",json={"data":{"type":"ageRatingDeclarations","id":arid,"attributes":at}},headers={"Authorization":"Bearer "+tok(),"Content-Type":"application/json"})
    if rr.status_code==200: print("age rating ok",flush=True);break
    print("age err",rr.text[:1500])
    for e in rr.json()["errors"]:
        m=re.search(r"attribute '(\w+)'. Expected a (\w+)",e.get("detail",""));
        if m: at[m.group(1)]=False if m.group(2)=="BOOLEAN" else "NONE"
        else:
            p=e.get("source",{}).get("pointer","").split("/")[-1]
            if p in at: at.pop(p)
print(json.dumps(call("GET",f"/v1/appInfos/{aid}/ageRatingDeclaration")["data"]["attributes"]))
# IAP diagnostics
iaps=get_all(f"/v1/apps/{APP}/inAppPurchasesV2",{"limit":200})
i=[x for x in iaps if x["attributes"]["productId"].endswith(".pro")][0];iid=i["id"]
s=call("GET",f"/v2/inAppPurchases/{iid}/appStoreReviewScreenshot")["data"]["attributes"]
print("shot state",s.get("assetDeliveryState"),s.get("sourceFileChecksum"))
mp=call("GET",f"/v1/inAppPurchasePriceSchedules/{iid}/manualPrices",params={"limit":3},soft=True)
print("manual prices",json.dumps(mp)[:400] if mp else mp)
at_=call("GET",f"/v1/inAppPurchaseAvailabilities/{iid}/availableTerritories",params={"limit":3},soft=True)
print("terr",at_ and at_["meta"])
v=call("GET",f"/v1/apps/{APP}/appStoreVersions")["data"][0]
rs=call("GET","/v1/reviewSubmissions",params={"filter[app]":APP})["data"]
for x in rs: print("RS",x["id"],x["attributes"])
if rs:
    rid=rs[0]["id"]
    rr=requests.post(API+"/v1/reviewSubmissionItems",json={"data":{"type":"reviewSubmissionItems","relationships":{"reviewSubmission":{"data":{"type":"reviewSubmissions","id":rid}},"appStoreVersion":{"data":{"type":"appStoreVersions","id":v["id"]}}}}},headers={"Authorization":"Bearer "+tok(),"Content-Type":"application/json"})
    print("item",rr.status_code,rr.text[:3000])

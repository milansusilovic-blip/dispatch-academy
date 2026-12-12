"""Print privacy policy URLs of all Panonia apps; fix GitHub links where App Store Connect allows editing."""
import os, time, jwt, requests
KEY_ID=os.environ["ASC_KEY_ID"];ISS=os.environ["ASC_ISSUER_ID"];PEM=open(os.environ["KEY_PATH"]).read();API="https://api.appstoreconnect.apple.com"
APPS={"6841949359":"https://panonia-games.com/privacy","6845047880":"https://panonia-games.com/privacy-dropshipping/","6845933174":"https://panonia-games.com/privacy-jetsetique/"}
def tok():
    n=int(time.time());return jwt.encode({"iss":ISS,"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":KEY_ID,"typ":"JWT"})
def call(m,p,body=None):
    r=requests.request(m,API+p,json=body,headers={"Authorization":"Bearer "+tok(),"Content-Type":"application/json"});return r.status_code,(r.json() if r.text else {})
for app,new in APPS.items():
    s,d=call("GET",f"/v1/apps/{app}/appInfos")
    for ai in d.get("data",[]):
        st=ai["attributes"].get("appStoreState") or ai["attributes"].get("state")
        s2,l=call("GET",f"/v1/appInfos/{ai['id']}/appInfoLocalizations")
        for loc in l.get("data",[]):
            u=loc["attributes"].get("privacyPolicyUrl");print(app,st,loc["attributes"]["locale"],u,flush=True)
            if u and "github.com" in u and st in ("PREPARE_FOR_SUBMISSION","DEVELOPER_REJECTED","REJECTED","METADATA_REJECTED","WAITING_FOR_REVIEW","READY_FOR_REVIEW"):
                s3,_=call("PATCH",f"/v1/appInfoLocalizations/{loc['id']}",{"data":{"type":"appInfoLocalizations","id":loc["id"],"attributes":{"privacyPolicyUrl":new}}})
                print("  -> patch",s3,flush=True)

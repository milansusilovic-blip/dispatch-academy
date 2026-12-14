import os, time, jwt, requests
KEY_ID=os.environ["ASC_KEY_ID"];ISS=os.environ["ASC_ISSUER_ID"];PEM=open(os.environ["KEY_PATH"]).read();API="https://api.appstoreconnect.apple.com"
BUNDLE="com.panoniagames.mistandmiles"
def tok():
    n=int(time.time());return jwt.encode({"iss":ISS,"iat":n,"exp":n+1100,"aud":"appstoreconnect-v1"},PEM,algorithm="ES256",headers={"kid":KEY_ID,"typ":"JWT"})
def call(m,p,body=None,params=None,ok=(200,201,204),soft=False):
    url=p if p.startswith("http") else API+p
    for a in range(5):
        r=requests.request(m,url,json=body,params=params,headers={"Authorization":"Bearer "+tok(),"Content-Type":"application/json"})
        if r.status_code==429 or r.status_code>=500: time.sleep(5*(a+1)); continue
        break
    if r.status_code not in ok:
        print("ERR",m,p,r.status_code,r.text[:1500],flush=True)
        if soft: return None
        raise SystemExit(1)
    return r.json() if r.text else {}
def get_all(p,params):
    out=[];d=call("GET",p,params=params);out+=d["data"]
    while d.get("links",{}).get("next"): d=call("GET",d["links"]["next"]);out+=d["data"]
    return out
def app_id():
    d=call("GET","/v1/apps",params={"filter[bundleId]":BUNDLE})["data"]
    return d[0]["id"] if d else None

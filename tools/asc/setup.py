from common import *
b=call("GET","/v1/bundleIds",params={"filter[identifier]":BUNDLE})["data"]
b=[x for x in b if x["attributes"]["identifier"]==BUNDLE]
if b: print("bundle id exists",b[0]["id"])
else:
    d=call("POST","/v1/bundleIds",{"data":{"type":"bundleIds","attributes":{"identifier":BUNDLE,"name":"Mist and Miles","platform":"IOS"}}})
    print("bundle id created",d["data"]["id"])
print("app id:",app_id())

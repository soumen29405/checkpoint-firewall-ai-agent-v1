"""Check Point read-only gateway inventory prototype."""
import argparse,json,os,ssl,urllib.request,urllib.parse,sys
MOCK=[{"name":"gw-demo","ipv4-address":"192.0.2.10","type":"simple-gateway"}]
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*args,**kwargs): return None
def origin(base):
 u=urllib.parse.urlsplit(base)
 if u.scheme!="https" or not u.hostname or u.username or u.password or u.query or u.fragment or u.path not in ("","/"):
  raise ValueError("HTTPS management origin required")
 return base.rstrip("/")
def request(base,command,body,sid=None):
 if command not in {"login","show-gateways-and-servers","logout"}: raise ValueError("command not allowed")
 headers={"Content-Type":"application/json","Accept":"application/json"}
 if sid: headers["X-chkp-sid"]=sid
 req=urllib.request.Request(origin(base)+"/web_api/"+command,data=json.dumps(body).encode(),headers=headers,method="POST")
 opener=urllib.request.build_opener(urllib.request.HTTPSHandler(context=ssl.create_default_context()),NoRedirect())
 with opener.open(req,timeout=15) as res:
  data=res.read(2000001)
 if len(data)>2000000: raise ValueError("response too large")
 return json.loads(data)
def inventory(base,user,password,domain=None):
 sid=None
 try:
  login={"user":user,"password":password}
  if domain: login["domain"]=domain
  sid=request(base,"login",login)["sid"]
  rows=[]; offset=0
  for _ in range(10):
   result=request(base,"show-gateways-and-servers",{"limit":100,"offset":offset},sid)
   batch=result["objects"]
   rows.extend(batch)
   offset+=len(batch)
   if not batch or offset>=result["total"]: break
  return sanitize(rows)
 finally:
  if sid:
   try: request(base,"logout",{},sid)
   except Exception: pass
def sanitize(rows):
 return [{k:x[k] for k in ("name","ipv4-address","type") if k in x} for x in rows if isinstance(x,dict)]
def main():
 p=argparse.ArgumentParser(); p.add_argument("--live",action="store_true"); p.add_argument("--domain"); a=p.parse_args()
 try:
  rows=inventory(os.environ["CHECKPOINT_URL"],os.environ["CHECKPOINT_USER"],os.environ["CHECKPOINT_PASSWORD"],a.domain) if a.live else sanitize(MOCK)
  print(json.dumps({"mode":"read-only","gateway_count":len(rows),"gateways":rows},indent=2))
 except Exception:
  print("Inventory unavailable; verify authorized management API access and credentials.",file=sys.stderr); raise SystemExit(1)
if __name__=="__main__": main()
